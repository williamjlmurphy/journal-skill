#!/usr/bin/env python3
"""Switch a journal page between light, dark and auto (follows the viewer's system)."""
import argparse, re, sys
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument('--journal', required=True)
ap.add_argument('--theme', required=True, choices=['light', 'dark', 'auto'])
a = ap.parse_args()
path = Path(a.journal)
page = path.read_text(encoding='utf-8')
page, n = re.subn(r'(<html[^>]*data-theme=")\w+(")', lambda m: m.group(1) + a.theme + m.group(2), page, count=1)
if not n:
    sys.exit('this page has no theme support (it predates themes); copy the CSS and data-theme attribute from assets/journal-template.html')
path.write_text(page, encoding='utf-8')
print(a.theme)
