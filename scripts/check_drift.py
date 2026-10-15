#!/usr/bin/env python3
"""Compare a journal's CSS and script with the template's, and optionally sync one to the other.

  check_drift.py --journal f.html                  show differences (exit 1 if any)
  check_drift.py --journal f.html --apply template copy the template's CSS/script into the journal
  check_drift.py --journal f.html --apply journal  copy the journal's CSS/script into the template
"""
import argparse, difflib, re, sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / 'assets' / 'journal-template.html'
STYLE = re.compile(r'<style>.*?</style>', re.S)
SCRIPT = re.compile(r'<script>.*?</script>', re.S)


def parts(page):
    st, sc = STYLE.search(page), SCRIPT.search(page)
    if not st or not sc:
        sys.exit('page has no <style> or <script> block')
    return st.group(0), sc.group(0)


def swap(page, style, script):
    page = STYLE.sub(lambda _: style, page, count=1)
    return SCRIPT.sub(lambda _: script, page, count=1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--journal', required=True)
    ap.add_argument('--apply', choices=['template', 'journal'], help='which side wins')
    a = ap.parse_args()
    jp = Path(a.journal)
    jpage, tpage = jp.read_text(encoding='utf-8'), TEMPLATE.read_text(encoding='utf-8')
    (js, jc), (ts, tc) = parts(jpage), parts(tpage)

    diff = list(difflib.unified_diff((ts + '\n' + tc).splitlines(), (js + '\n' + jc).splitlines(),
                                     'template', 'journal', lineterm='', n=1))
    if not diff:
        print('in sync')
        return
    print('\n'.join(diff))
    if a.apply == 'template':
        jp.write_text(swap(jpage, ts, tc), encoding='utf-8')
        print('\njournal updated from template')
    elif a.apply == 'journal':
        TEMPLATE.write_text(swap(tpage, js, jc), encoding='utf-8')
        print('\ntemplate updated from journal')
    else:
        sys.exit(1)


if __name__ == '__main__':
    main()
