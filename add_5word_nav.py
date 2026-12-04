"""Idempotently add the 5-Word nav link to every page.

Inserts `<a href="/5-word-memory-test.html">5-Word</a>` immediately before the
existing `For Seniors` link, matching the surrounding indentation. Safe to
re-run: pages that already link to it are skipped.
"""
import glob
import re
import sys

TARGET = '<a href="/5-word-memory-test.html">5-Word</a>'
ANCHOR = re.compile(r'^([ \t]*)<a href="/memory-test-for-seniors\.html">For Seniors</a>[ \t]*$',
                    re.M)

changed, skipped = [], []

for path in sorted(glob.glob("*.html")):
    src = open(path, encoding="utf-8").read()
    if 'href="/5-word-memory-test.html"' in src:
        skipped.append(path)
        continue
    m = ANCHOR.search(src)
    if not m:
        print(f"  NO ANCHOR  {path}")
        continue
    indent = m.group(1)
    out = src[:m.start()] + f"{indent}{TARGET}\n" + src[m.start():]
    open(path, "w", encoding="utf-8").write(out)
    changed.append(path)

print(f"changed: {len(changed)}")
for p in changed:
    print("  +", p)
print(f"already had it: {len(skipped)}")
for p in skipped:
    print("  =", p)
