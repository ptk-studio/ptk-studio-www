#!/usr/bin/env python3
"""Fail if any page lacks the shared footer block or a required link (X, Reddit, Blog, Privacy, email).
Exit 1 with a list. Redirect stubs, the Google verification file and the hand-made home footer (links only) are handled in footer_lib.py."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from footer_lib import *
bad = []
for rel in pages():
    h = open(os.path.join(ROOT, rel), encoding="utf-8").read()
    if is_stub(h): continue
    if not own_footer(rel) and not BLOCK_RE.search(h): bad.append(f"{rel}: no FOOTER block"); continue
    m = missing(h)
    if m: bad.append(f"{rel}: missing {', '.join(m)}")
    elif not own_footer(rel) and BLOCK_RE.search(h).group(0).rstrip("\n") != block(rel, h).rstrip("\n"): bad.append(f"{rel}: FOOTER block out of date (run _tools/apply-footer.py)")
print("\n".join(bad) if bad else "footer OK")
sys.exit(1 if bad else 0)
