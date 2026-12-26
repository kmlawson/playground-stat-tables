#!/usr/bin/env python3
"""Write data/labels/<slug>.json, the English of a volume's row and column labels, for the "Labels" switch of the book
pages: {"l": {label as printed: English}, "t": {table id: {label: English}}} ("t" only where a table differs from "l").
Run by build_site.py; a volume is made again only when its data, the dictionary or the rules are newer than its file."""
import argparse
import collections
import glob
import json
import multiprocessing
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
OUT = os.path.join(ROOT, "data", "labels")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "crosslinks")]
from label_collect import NUM, cells, families, load_dict  # noqa: E402
from label_rules import CJK, Labeller, region_of  # noqa: E402


def series_with_labels():
    return sorted(os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(HERE, "*", "dict.json")))


def one(args):
    series, b, fam = args
    D, over = load_dict(series)
    L = Labeller(D, over)
    with open(os.path.join(ROOT, "data", b + ".json"), encoding="utf-8") as f:
        T = json.load(f)
    per, votes, n, ok = {}, {}, 0, 0
    for t in T:
        reg, m = region_of(t), b + "/" + t["id"]
        fm = fam.get(m, "")
        keys = tuple(x for x in (fm.split(":")[0], fm, m) if x in over)
        for _, s, e in cells(t):
            if NUM.match(s) or not CJK.search(s):
                continue
            s = s.strip()
            v = L.en(s, reg, keys, e)
            n += 1
            if v:
                ok += 1
                # a table that prints one label in two eras keeps the first reading only if both agree
                q = per.setdefault(t["id"], {})
                q[s] = v if q.get(s, v) == v else None
    for q in per.values():
        for s, v in q.items():
            if v:
                votes.setdefault(s, collections.Counter())[v] += 1
    lab = {s: c.most_common(1)[0][0] for s, c in votes.items()}
    tab = {}
    for i, q in per.items():
        d = {s: v or "" for s, v in q.items() if v != lab.get(s)}
        if d:
            tab[i] = d
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, b + ".json"), "w", encoding="utf-8") as f:
        json.dump({"l": lab, "t": tab}, f, ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    return b, n, ok


def make(force=False, jobs=4):
    """Bring every label file up to date; returns the slugs that have one."""
    from chapters import SERIES
    have = set()
    for series in series_with_labels():
        src = [os.path.join(HERE, x) for x in ("label_rules.py", "label_collect.py", "label_make.py")] + glob.glob(os.path.join(HERE, series, "*.json"))
        t0 = max(os.path.getmtime(x) for x in src)
        fam, todo = None, []
        for b in SERIES[series]["books"]:
            d, o = os.path.join(ROOT, "data", b + ".json"), os.path.join(OUT, b + ".json")
            if not os.path.exists(d):
                continue
            have.add(b)
            if force or not os.path.exists(o) or os.path.getmtime(o) < max(t0, os.path.getmtime(d)):
                fam = fam if fam is not None else families(series)
                todo.append((series, b, {m: f for m, f in fam.items() if m.startswith(b + "/")}))
        if todo:
            with multiprocessing.get_context("spawn").Pool(jobs) as pool:
                r = pool.map(one, todo, chunksize=1)
            n, ok = sum(x[1] for x in r), sum(x[2] for x in r)
            print("labels %s: %d volumes, %.1f%% of %d labels in English" % (series, len(r), 100 * ok / max(n, 1), n))
    return have


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="make every file again")
    make(ap.parse_args().force)
