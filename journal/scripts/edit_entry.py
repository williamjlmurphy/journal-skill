#!/usr/bin/env python3
"""Change fields of an existing entry. The spec holds only the fields to change."""
import argparse, html, json, re, sys
from pathlib import Path


def esc_amp(s):
    return re.sub(r'&(?!#?\w+;)', '&amp;', s)


def para(s):
    s = s.strip()
    return s if s.startswith('<') else '<p>' + esc_amp(s) + '</p>'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--journal', required=True)
    ap.add_argument('--number', type=int, required=True)
    ap.add_argument('--spec', required=True)
    a = ap.parse_args()

    path = Path(a.journal)
    page = path.read_text(encoding='utf-8')
    spec = json.loads(Path(a.spec).read_text(encoding='utf-8'))
    eid, num = f'e{a.number:02d}', f'{a.number:02d}'

    m = re.search(r'<article id="%s" class="col">\n(.*?)</article>' % eid, page, re.S)
    if not m:
        sys.exit(f'no entry {eid}')
    inner = m.group(1)
    p = re.match(r'<p class="meta"><b>Entry \d+</b> · (.*?) · (.*?)</p>\n<h2>(.*?)</h2>\n(.*?)\n?<p class="lesson"><span>Lesson</span>(.*?)</p>\n?$', inner, re.S)
    if not p:
        sys.exit(f'{eid} does not match the expected markup')
    cat, date, title, body, lesson = p.groups()

    e = lambda s: html.escape(s, quote=False)
    cat = e(spec['category']) if 'category' in spec else cat
    date = e(spec['date']) if 'date' in spec else date
    title = e(spec['title']) if 'title' in spec else title
    body = '\n'.join(para(x) for x in spec['body']) if 'body' in spec else body
    lesson = esc_amp(spec['lesson']) if 'lesson' in spec else lesson

    new = (f'<p class="meta"><b>Entry {num}</b> · {cat} · {date}</p>\n<h2>{title}</h2>\n{body}\n'
           f'<p class="lesson"><span>Lesson</span>{lesson}</p>\n')
    page = page[:m.start(1)] + new + page[m.end(1):]
    page = re.sub(r'<li><a href="#%s" title="[^"]*"></a></li>' % eid,
                  lambda _: f'<li><a href="#{eid}" title="{num} · {title}"></a></li>', page, count=1)
    page = re.sub(r'<li><a href="#%s">.*?</a></li>' % eid,
                  lambda _: f'<li><a href="#{eid}">{num} · {title}<span>{cat}</span></a></li>', page, count=1)

    for src in re.findall(r'<img[^>]+src="([^"]+)"', body):
        if not re.match(r'(https?:|data:)', src) and not (path.parent / src).exists():
            print(f'warning: image not found: {path.parent / src}', file=sys.stderr)
    path.write_text(page, encoding='utf-8')
    print(json.dumps({'id': eid, 'number': a.number}))


if __name__ == '__main__':
    main()
