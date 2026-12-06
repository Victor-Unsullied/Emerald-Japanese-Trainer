"""Render checked-in player Markdown as static Pages HTML. No ROM access."""
from pathlib import Path
import html
import re
import markdown

ROOT = Path(__file__).resolve().parents[1]
GUIDES = ('STUDY', 'SOLO', 'OFFLINE', 'LEGENDARIES', 'TOWNS', 'GUESTS', 'ENCOUNTERS')

def render(source, destination, depth):
    prefix = '../' * depth
    text = source.read_text(encoding='utf-8')
    title = text.splitlines()[0].lstrip('# ')
    body = markdown.markdown(text, extensions=['tables', 'fenced_code'])
    # Links between player guides retain their meaning in the static website.
    for name in GUIDES:
        body = body.replace(f'href="{name}.md', f'href="{name.lower()}.html')
    repository = 'https://github.com/Victor-Unsullied/Emerald-Japanese-Trainer/blob/main/'
    body = re.sub(r'href="(?!https?:|#)([^"]+\.md(?:#[^"]*)?)"',
                  lambda m: 'href="' + repository + m.group(1).replace('../', '') + '"', body)
    if source.stem == 'SOLO':
        # The first and only table in this guide has the complete 386 records.
        body = body.replace('<table>', '<label for="species-search">Find a species, location, or method</label>'
            '<input id="species-search" class="table-search" type="search" placeholder="Try Jirachi, Route104, or Breed">'
            '<p id="search-count" class="search-count" role="status" aria-live="polite">386 of 386 species shown</p>'
            '<table id="acquisition-table">', 1)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} — Emerald Japanese Trainer</title><link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{prefix}style.css"><script src="{prefix}site.js" defer></script></head>
<body><a class="skip" href="#main">Skip to content</a><main class="wrap doc-main" id="main"><nav class="doc-nav" aria-label="Guide navigation"><a href="{prefix}index.html">Home</a><a href="{prefix}index.html#guides">All guides</a><a href="{prefix}index.html#play">Get the patch</a></nav>
{body}
</main><footer class="wrap site-footer"><p>Emerald Japanese Trainer · Initial public beta · Patch-only distribution</p><div><a href="{prefix}credits.html">Credits & licensing</a><a href="{prefix}verification.html">Verification</a></div></footer></body></html>
''', encoding='utf-8', newline='\n')

if __name__ == '__main__':
    for name in GUIDES:
        render(ROOT / 'guides' / f'{name}.md', ROOT / 'docs/guides' / f'{name.lower()}.html', 1)
    for name in ('FEATURES', 'CREDITS', 'VERIFICATION'):
        render(ROOT / f'{name}.md', ROOT / 'docs' / f'{name.lower()}.html', 0)
    print('Rendered ten static documentation pages.')
