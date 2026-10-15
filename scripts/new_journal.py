#!/usr/bin/env python3
"""Create a journal page from the template and write .journal.json at the project root."""
import argparse, html, json, sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / 'assets' / 'journal-template.html'


def paras(text):
    chunks = [c.strip() for c in text.split('\n\n') if c.strip()]
    return '\n'.join('<p>' + html.escape(' '.join(c.split()), quote=False) + '</p>' for c in chunks)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file', required=True, help='journal page path, relative to the project root')
    ap.add_argument('--title', required=True)
    ap.add_argument('--kicker', default='Design journal')
    ap.add_argument('--headline', required=True)
    ap.add_argument('--standfirst', default='')
    ap.add_argument('--prologue-title', default='Why this exists')
    ap.add_argument('--prologue', required=True, help='text file, blank line between paragraphs')
    ap.add_argument('--footer', default='Nothing recorded yet.')
    ap.add_argument('--theme', choices=['light', 'dark', 'auto'], default='light', help='auto follows the viewer\'s system')
    ap.add_argument('--root', default='.', help='project root (where .journal.json goes)')
    a = ap.parse_args()

    root = Path(a.root)
    out = root / a.file
    if out.exists():
        sys.exit(f'refusing to overwrite {out}')
    cfg = root / '.journal.json'
    if cfg.exists():
        sys.exit(f'{cfg} already exists')

    e = lambda s: html.escape(s, quote=False)
    page = TEMPLATE.read_text(encoding='utf-8')
    subs = {
        '{{TITLE}}': e(a.title), '{{KICKER}}': e(a.kicker), '{{HEADLINE}}': e(a.headline),
        '{{STANDFIRST}}': e(a.standfirst), '{{PROLOGUE_TITLE}}': e(a.prologue_title),
        '{{PROLOGUE}}': paras(Path(a.prologue).read_text(encoding='utf-8')), '{{FOOTER}}': e(a.footer), '{{THEME}}': a.theme,
    }
    for k, v in subs.items():
        page = page.replace(k, v)
    for marker in ('<!-- RAIL -->', '<!-- CONTENTS -->', '<!-- ENTRIES -->'):
        page = page.replace(marker, '')

    out.parent.mkdir(parents=True, exist_ok=True)
    (out.parent / 'img').mkdir(exist_ok=True)
    out.write_text(page, encoding='utf-8')
    cfg.write_text(json.dumps({'file': a.file, 'title': a.title}, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({'file': str(out), 'config': str(cfg)}))


if __name__ == '__main__':
    main()
