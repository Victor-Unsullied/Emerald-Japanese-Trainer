"""Create a patch-only release ZIP. Does not read or build game ROMs."""
from pathlib import Path
import hashlib
import json
import zipfile

ROOT = Path(__file__).resolve().parents[1]

def package():
    manifest = json.loads((ROOT / 'release.json').read_text(encoding='utf-8'))
    patch = ROOT / manifest['patch']['path']
    assert hashlib.sha256(patch.read_bytes()).hexdigest() == manifest['patch']['sha256']
    output_dir = ROOT / 'release-bundle'
    output_dir.mkdir(exist_ok=True)
    output = output_dir / f"Emerald-Japanese-Trainer-{manifest['version']}.zip"
    files = [ROOT / name for name in ('README.md', 'FEATURES.md', 'CREDITS.md', 'VERIFICATION.md', 'RELEASE_NOTES.md', 'release.json', 'SHA256SUMS.txt')]
    files.extend(sorted((ROOT / 'guides').glob('*.md')))
    files.extend(sorted((ROOT / 'licenses').glob('*.md')))
    files.extend(ROOT / 'docs/assets' / name for name in
                 ('box-art.jpg', 'study-notes.png', 'study-words.png', 'study-grammar.png'))
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.write(patch, patch.name)
        for path in files:
            archive.write(path, path.relative_to(ROOT).as_posix())
    checksum = hashlib.sha256(output.read_bytes()).hexdigest()
    (output_dir / 'BUNDLE-SHA256.txt').write_text(f'{checksum}  {output.name}\n', encoding='utf-8')
    print(f'{output.name}: {output.stat().st_size:,} bytes, SHA-256 {checksum}')
    return output

if __name__ == '__main__':
    package()
