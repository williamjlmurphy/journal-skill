#!/usr/bin/env python3
"""Insert one entry into a journal page and update the side rail and contents list."""
import argparse, html, json, re, sys
from pathlib import Path

FOOTER_OPEN = '<footer class="col">'
RAIL_END = '</ol></nav>'
CONTENTS_RE = re.compile(r'(<nav class="col contents">.*?)(</ol>\s*</nav>)', re.S)


def esc_amp(s):
    # escape bare ampersands but keep existing entities
    return re.sub(r'&(?!#?\w+;)', '&amp;', s)


def para(s):
    s = s.strip()
    return s if s.startswith('<') else '<p>' + esc_amp(s) + '</p>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--journal', required=True)
    ap.add_argument('--spec', required=True)
    ap.add_argument('--footer')
    ap.add_argument('--at', type=int, help='insert as this entry number; later entries shift up')
    a = ap.parse_args()

    path = Path(a.journal)
    page = path.read_text(encoding='utf-8')
    spec = json.loads(Path(a.spec).read_text(encoding='utf-8'))
    for k in ('category', 'date', 'title', 'body', 'lesson'):
        if not spec.get(k):
            sys.exit(f'spec is missing "{k}"')

    nums = [int(n) for n in re.findall(r'<article id="e(\d+)"', page)]
    n = max(nums, default=0) + 1
    eid = f'e{n:02d}'
    num = f'{n:02d}'

    title = html.escape(spec['title'], quote=False)
    cat = html.escape(spec['category'], quote=False)
    date = html.escape(spec['date'], quote=False)
    body = '\n'.join(para(p) for p in spec['body'])
    article = (
        f'<article id="{eid}" class="col">\n'
        f'<p class="meta"><b>Entry {num}</b> · {cat} · {date}</p>\n'
        f'<h2>{title}</h2>\n{body}\n'
        f'<p class="lesson"><span>Lesson</span>{esc_amp(spec["lesson"])}</p>\n'
        f'</article>\n\n'
    )

    if FOOTER_OPEN not in page:
        sys.exit('journal has no <footer class="col">')
    page = page.replace(FOOTER_OPEN, article + FOOTER_OPEN, 1)

    if RAIL_END not in page:
        sys.exit('journal has no side rail ("</ol></nav>")')
    page = page.replace(RAIL_END, f'<li><a href="#{eid}" title="{num} · {title}"></a></li>' + RAIL_END, 1)

    m = CONTENTS_RE.search(page)
    if not m:
        sys.exit('journal has no contents list')
    line = f'<li><a href="#{eid}">{num} · {title}<span>{cat}</span></a></li>\n'
    page = page[:m.start(2)] + line + page[m.start(2):]

    if a.footer:
        page, c = re.subn(r'(<footer class="col">.*?<p>).*?(</p>)',
                          lambda mm: mm.group(1) + esc_amp(a.footer) + mm.group(2), page, count=1, flags=re.S)
        if not c:
            print('warning: footer paragraph not found, left unchanged', file=sys.stderr)

    for src in re.findall(r'<img[^>]+src="([^"]+)"', body):
        if not re.match(r'(https?:|data:)', src) and not (path.parent / src).exists():
            print(f'warning: image not found: {path.parent / src}', file=sys.stderr)

    if a.at is not None:
        if not 1 <= a.at <= n:
            sys.exit(f'--at must be between 1 and {n}')
        if a.at != n:
            import renumber
            page, _ = renumber.apply(page, reorder=n, to=a.at)
            n, eid = a.at, f'e{a.at:02d}'

    path.write_text(page, encoding='utf-8')
    print(json.dumps({'id': eid, 'number': n}))


if __name__ == '__main__':
    main()
