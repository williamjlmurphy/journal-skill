#!/usr/bin/env python3
"""Apply format choices. Look settings edit the journal page; content settings go in .journal.json.

Look:    --theme light|dark|auto   --accent #RRGGBB   --fonts editorial|clean|classic
         --width narrow|standard|wide   --text small|medium|large
Content: --length short|medium|long   --pictures often|when-real|never   --notes "free text"
"""
import argparse, json, re, sys
from pathlib import Path

FONTS = {
    'editorial': ('"Newsreader",Georgia,serif',
                  'family=JetBrains+Mono:wght@400;500&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400'),
    'clean': ('"Inter",system-ui,-apple-system,sans-serif',
              'family=Inter:wght@400;600&family=JetBrains+Mono:wght@400;500'),
    'classic': ('Georgia,"Times New Roman",serif', 'family=JetBrains+Mono:wght@400;500'),
}
WIDTH = {'narrow': '620px', 'standard': '720px', 'wide': '860px'}
TEXT = {'small': '17px', 'medium': '19px', 'large': '21px'}


def lighten(hexcolor, amt=0.35):
    h = hexcolor.lstrip('#')
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return '#%02X%02X%02X' % tuple(round(c + (255 - c) * amt) for c in (r, g, b))


def setvar(page, name, value, first_only=False):
    pat = re.compile(r'(%s:)[^;]+(;)' % re.escape(name))
    return pat.sub(lambda m: m.group(1) + value + m.group(2), page, count=1 if first_only else 0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--journal', required=True)
    ap.add_argument('--config', default='.journal.json')
    ap.add_argument('--theme', choices=['light', 'dark', 'auto'])
    ap.add_argument('--accent')
    ap.add_argument('--fonts', choices=list(FONTS))
    ap.add_argument('--width', choices=list(WIDTH))
    ap.add_argument('--text', choices=list(TEXT))
    ap.add_argument('--length', choices=['short', 'medium', 'long'])
    ap.add_argument('--pictures', choices=['often', 'when-real', 'never'])
    ap.add_argument('--notes')
    a = ap.parse_args()

    jp = Path(a.journal)
    page = jp.read_text(encoding='utf-8')
    done = []

    if a.theme:
        page, n = re.subn(r'(<html[^>]*data-theme=")\w+(")', lambda m: m.group(1) + a.theme + m.group(2), page, count=1)
        if not n:
            sys.exit('page has no theme support; see assets/journal-template.html')
        done.append('theme')
    if a.accent:
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', a.accent):
            sys.exit('--accent must look like #5856D6')
        page = setvar(page, '--accent', a.accent, first_only=True)          # light (:root)
        # dark blocks come after :root; they get a lightened version
        head, sep, tail = page.partition('html[data-theme="dark"]')
        if sep:
            tail = setvar(tail, '--accent', lighten(a.accent))
            page = head + sep + tail
        done.append('accent')
    if a.fonts:
        stack, fam = FONTS[a.fonts]
        page = setvar(page, '--serif', stack, first_only=True)
        page, n = re.subn(r'https://fonts\.googleapis\.com/css2\?[^"]*', 'https://fonts.googleapis.com/css2?' + fam + '&display=swap', page, count=1)
        done.append('fonts')
    if a.width:
        page = setvar(page, '--measure', WIDTH[a.width], first_only=True); done.append('width')
    if a.text:
        page = setvar(page, '--size', TEXT[a.text], first_only=True); done.append('text')
    if done:
        jp.write_text(page, encoding='utf-8')

    content = {k: v for k, v in (('length', a.length), ('pictures', a.pictures), ('notes', a.notes)) if v}
    if content:
        cp = Path(a.config)
        cfg = json.loads(cp.read_text(encoding='utf-8')) if cp.exists() else {}
        cfg.setdefault('format', {}).update(content)
        cp.write_text(json.dumps(cfg, indent=2) + '\n', encoding='utf-8')
        done += list(content)
    print(json.dumps({'changed': done}))


if __name__ == '__main__':
    main()
