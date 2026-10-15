#!/usr/bin/env python3
"""Delete or move entries, then renumber everything and rebuild the side rail and contents list.

  renumber.py --journal f.html --delete 4
  renumber.py --journal f.html --reorder 7 --to 2     (entry 7 becomes entry 2, 2..6 shift down)
"""
import argparse, json, re, sys
from pathlib import Path

ART = re.compile(r'<article id="e(\d+)" class="col">\n.*?</article>', re.S)
CONTENTS = re.compile(r'(<nav class="col contents">.*?<ol>\n).*?(</ol>\s*</nav>)', re.S)
RAIL = re.compile(r'(<nav class="rail"[^>]*><ol>).*?(</ol></nav>)', re.S)


def apply(page, delete=None, reorder=None, to=None):
    ms = list(ART.finditer(page))
    if not ms:
        sys.exit('journal has no entries')
    old = [int(m.group(1)) for m in ms]
    blocks = [m.group(0) for m in ms]
    start, end = ms[0].start(), ms[-1].end()

    def idx(n):
        if n not in old:
            sys.exit(f'no entry {n}')
        return old.index(n)

    order = list(range(len(blocks)))
    if delete is not None:
        order.pop(idx(delete))
    else:
        if not 1 <= to <= len(blocks):
            sys.exit(f'--to must be between 1 and {len(blocks)}')
        order.insert(to - 1, order.pop(idx(reorder)))

    mapping = {old[i]: new for new, i in enumerate(order, 1)}
    out, rail, toc = [], [], []
    for new, i in enumerate(order, 1):
        b = blocks[i]
        b = re.sub(r'<article id="e\d+"', f'<article id="e{new:02d}"', b, count=1)
        b = re.sub(r'<b>Entry \d+</b>', f'<b>Entry {new:02d}</b>', b, count=1)
        # internal links between entries follow the renumbering
        b = re.sub(r'href="#e(\d+)"', lambda m: f'href="#e{mapping[int(m.group(1))]:02d}"' if int(m.group(1)) in mapping else m.group(0), b)
        title = re.search(r'<h2>(.*?)</h2>', b, re.S).group(1)
        cat = re.search(r'<p class="meta">.*? · (.*?) · ', b).group(1)
        out.append(b)
        rail.append(f'<li><a href="#e{new:02d}" title="{new:02d} · {title}"></a></li>')
        toc.append(f'<li><a href="#e{new:02d}">{new:02d} · {title}<span>{cat}</span></a></li>\n')

    page = page[:start] + '\n\n'.join(out) + page[end:]
    page = CONTENTS.sub(lambda m: m.group(1) + ''.join(toc) + m.group(2), page, count=1)
    page = RAIL.sub(lambda m: m.group(1) + ''.join(rail) + m.group(2), page, count=1)
    return page, len(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--journal', required=True)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--delete', type=int)
    g.add_argument('--reorder', type=int)
    ap.add_argument('--to', type=int)
    a = ap.parse_args()
    if a.reorder is not None and a.to is None:
        sys.exit('--reorder needs --to')
    path = Path(a.journal)
    page, n = apply(path.read_text(encoding='utf-8'), a.delete, a.reorder, a.to)
    path.write_text(page, encoding='utf-8')
    print(json.dumps({'entries': n}))


if __name__ == '__main__':
    main()
