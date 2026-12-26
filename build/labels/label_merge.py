#!/usr/bin/env python3
"""Merge checked translation batches (folder with in/ and out/) into build/labels/<series>/: dict.json (label: English,
null = looked at, no English), over.json (topic, family or table: {label: English}), unsure.json (marked ? by the agent)."""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from label_check import read  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("series")
    ap.add_argument("folder")
    ap.add_argument("names", nargs="+")
    a = ap.parse_args()
    d = os.path.join(HERE, a.series)
    os.makedirs(d, exist_ok=True)
    files = {n: os.path.join(d, n + ".json") for n in ("dict", "over", "unsure")}
    X = {n: json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {} for n, p in files.items()}
    os.chdir(a.folder)
    for nm in a.names:
        keys, got, bad = read(nm)
        if bad:
            print(nm, "NOT merged:", bad[:3])
            continue
        for top, n, v in got.pop("@", []):
            X["over"].setdefault(top, {})[keys[n - 1]] = v
        for n, (v, q) in got.items():
            k = keys[n - 1]
            X["dict"][k] = None if v == "-" else v
            if q:
                X["unsure"][k] = v
    for n, p in files.items():
        with open(p, "w", encoding="utf-8") as f:
            json.dump(X[n], f, ensure_ascii=False, indent=0, sort_keys=True)
        print(n, len(X[n]))


if __name__ == "__main__":
    main()
