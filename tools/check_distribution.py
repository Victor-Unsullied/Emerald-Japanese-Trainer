"""Check release integrity and public payload without requiring a game ROM."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib
import json
import re
import struct
import zlib

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_SUFFIXES = {'.md', '.txt', '.json', '.html', '.css', '.js', '.py', '.yml', '.yaml', '.bps', '.svg', '.png', '.jpg', '.jpeg'}
SKIP = {'.git', '__pycache__', 'release-bundle'}

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.ids = set()
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if 'id' in values:
            assert values['id'] not in self.ids, f'Duplicate HTML ID: {values["id"]}'
            self.ids.add(values['id'])
        for attr in ('href', 'src'):
            if values.get(attr): self.links.append(values[attr])
        if tag == 'img': assert values.get('alt'), 'Image without alternative text'

def bps_number(data, pos):
    result, shift = 0, 1
    while True:
        value = data[pos]; pos += 1
        result += (value & 127) * shift
        if value & 128: return result, pos
        shift *= 128; result += shift

def main():
    manifest = json.loads((ROOT / 'release.json').read_text(encoding='utf-8'))
    assert re.fullmatch(r'v\d+\.\d+\.\d+(?:-beta\.\d+)?', manifest['version'])
    assert json.loads((ROOT/'docs/release.json').read_text(encoding='utf-8')) == manifest
    assert manifest['distribution'] == {'game_roms_included':False, 'game_source_included':False, 'player_supplies_base':True}
    patch_path = ROOT / manifest['patch']['path']
    patch = patch_path.read_bytes()
    assert patch[:4] == b'BPS1'
    assert len(patch) == manifest['patch']['bytes']
    assert hashlib.sha256(patch).hexdigest() == manifest['patch']['sha256']
    assert f'{zlib.crc32(patch):08x}' == manifest['patch']['crc32']
    source_crc, output_crc, patch_crc = struct.unpack('<III', patch[-12:])
    assert zlib.crc32(patch[:-4]) == patch_crc
    assert f'{source_crc:08x}' == manifest['base']['crc32']
    assert f'{output_crc:08x}' == manifest['output']['crc32']
    source_bytes, pos = bps_number(patch, 4)
    output_bytes, pos = bps_number(patch, pos)
    assert source_bytes == manifest['base']['bytes'] == 16777216
    assert output_bytes == manifest['output']['bytes'] == 33554432
    assert manifest['patch']['sha256'] in (ROOT / 'SHA256SUMS.txt').read_text()
    assert len(manifest['verification']['suite_names']) == 43
    assert manifest['verification']['all_43_recorded_suites_passed']

    files = [path for path in ROOT.rglob('*') if path.is_file() and not any(part in SKIP for part in path.relative_to(ROOT).parts)]
    pages = {}
    for path in files:
        rel = path.relative_to(ROOT).as_posix()
        assert path.name in {'.gitignore', '.nojekyll'} or path.suffix in ALLOWED_SUFFIXES, f'Unexpected public file: {rel}'
        assert not path.is_symlink(), f'Unexpected symlink: {rel}'
        data = path.read_bytes()
        # A whole cartridge image is forbidden, even with a disguised extension.
        assert not (len(data) > 192 and data[0xAC:0xB0] == b'BPEJ'), f'Possible cartridge image: {rel}'
        if path.suffix not in {'.png', '.jpg', '.jpeg', '.bps'}:
            text = data.decode('utf-8')
            assert not re.search(r'[A-Za-z]:[\\/]+Users[\\/]', text), f'Private local path: {rel}'
            assert not re.search(r'https://drive[.]google[.]com/file/d/[A-Za-z0-9_-]+', text), f'Private Drive link: {rel}'
        if path.suffix == '.html':
            page = Page(); page.feed(data.decode('utf-8')); pages[path.resolve()] = page
    for path, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc: continue
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            assert target.is_relative_to((ROOT/'docs').resolve()), f'Website path outside docs: {link}'
            if target.is_dir(): target = target / 'index.html'
            assert target.is_file(), f'Broken website link: {path.name}: {link}'
            if url.fragment and target in pages:
                assert unquote(url.fragment) in pages[target].ids, f'Unknown HTML fragment: {link}'
    for path in [ROOT/'README.md', ROOT/'FEATURES.md', *sorted((ROOT/'guides').glob('*.md'))]:
        text = path.read_text(encoding='utf-8')
        for link in re.findall(r'\[[^\]]*\]\(([^)]+)\)', text):
            url = urlsplit(link)
            if url.scheme or url.netloc or not url.path: continue
            assert (path.parent / unquote(url.path)).is_file(), f'Broken Markdown link in {path.name}: {link}'
    solo = (ROOT/'guides/SOLO.md').read_text(encoding='utf-8')
    numbers = re.findall(r'^\| (\d{3}) \|', solo, re.M)
    assert numbers == [f'{i:03}' for i in range(1, 387)], 'Acquisition guide must contain each of the 386 species in order'
    solo_html = (ROOT/'docs/guides/solo.html').read_text(encoding='utf-8')
    assert solo_html.count('<tr>') == 387 and solo_html.count('<table') == 1, 'All 386 records must render inside one searchable table'
    assert 'EDRDG' in (ROOT/'CREDITS.md').read_text(encoding='utf-8')
    assert (ROOT/'licenses/JMDICT.md').is_file()
    print(f'PASS: {len(files)} permitted distribution files; {len(pages)} linked HTML pages; 386 species; BPS checksums and manifest agree; no cartridge images or game-source files.')

if __name__ == '__main__':
    main()
