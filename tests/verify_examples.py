#!/usr/bin/env python3
"""Verify every count in examples/before-after.md with len(). Local, stdlib only.
Run: python3 tests/verify_examples.py  (exit 1 if any count is wrong)"""
import pathlib, re, sys

path = pathlib.Path(__file__).resolve().parent.parent / "examples" / "before-after.md"
text = path.read_text(encoding="utf-8")
pat = re.compile(
    r"## (\d+)\..*?Before \((\d+) characters\):\n\n(.*?)\n\n"
    r"After \((\d+) characters\):\n\n(.*?)\n\n"
    r"Difference: (\d+) characters \(([\d.]+)%", re.S)
bad = 0
for m in pat.finditer(text):
    n, b, bt, a, at, d, pct = m.groups()
    bt, at = bt.strip(), at.strip()
    ok = (len(bt) == int(b) and len(at) == int(a)
          and len(bt) - len(at) == int(d)
          and f"{(len(bt)-len(at))*100/len(bt):.1f}" == pct)
    print(f"example {n}: {'OK' if ok else 'WRONG'} {len(bt)} -> {len(at)}")
    bad += 0 if ok else 1
print("all counts verified" if not bad else f"{bad} wrong")
sys.exit(1 if bad else 0)
