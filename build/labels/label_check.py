#!/usr/bin/env python3
"""Check one translation batch (run in the folder that holds in/ and out/): python3 check.py <NAME>"""
import json
import re
import sys


def read(name):
    keys = json.load(open("in/%s.json" % name, encoding="utf-8"))
    bad, got = [], {}
    for i, line in enumerate(open("out/%s.tsv" % name, encoding="utf-8").read().split("\n"), 1):
        if not line.strip():
            continue
        c = line.split("\t")
        if c[0].startswith("@") and len(c) == 3 and c[1].isdigit() and 1 <= int(c[1]) <= len(keys):
            got.setdefault("@", []).append((c[0][1:], int(c[1]), c[2].strip()))
            continue
        if len(c) < 2 or not c[0].isdigit() or not 1 <= int(c[0]) <= len(keys):
            bad.append("line %d: not number<TAB>English: %s" % (i, line[:80]))
            continue
        n, v = int(c[0]), c[1].strip()
        k = keys[n - 1]
        if n in got:
            bad.append("%d twice" % n)
        got[n] = (v, len(c) > 2 and c[2].strip() == "?")
        if v == "-":
            continue
        if not v or re.search(r"[\u3040-\u30ff\u3400-\u9fff\uff00-\uffef]", v):
            bad.append("%d %s: empty or Japanese characters: %s" % (n, k, v))
        if sorted(re.findall(r"\{\d*\}", v)) != sorted("{%d}" % j for j in range(1, k.count("{}") + 1)):
            bad.append("%d %s: the numbers {1}, {2} … do not fit: %s" % (n, k, v))
        if len(v) > 60 and len(v) > 9 * len(k):
            bad.append("%d %s: too long: %s" % (n, k, v))
    miss = [n for n in range(1, len(keys) + 1) if n not in got]
    if miss:
        bad.append("missing %d numbers: %s" % (len(miss), miss[:30]))
    return keys, got, bad


if __name__ == "__main__":
    keys, got, bad = read(sys.argv[1])
    print(len(got.pop('@', [])), 'overrides')
    print("\n".join(bad[:60]) or "OK")
    print(len(got), "of", len(keys), "lines;", sum(v[0] == "-" for v in got.values()), "without English;", sum(v[1] for v in got.values()), "marked ?")
