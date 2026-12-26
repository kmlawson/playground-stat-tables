#!/usr/bin/env python3
"""List the labels of a series that have no English yet: build/labels/<series>/missing.json is written by --out."""
import argparse
import collections
import json
import multiprocessing
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..")
sys.path[:0] = [HERE, os.path.join(HERE, "..", "crosslinks")]
from label_rules import CJK, ERAS, Labeller, eras, region_of  # noqa: E402

# figures, also with a footnote letter before them (ロ1,036), are not labels
NUM = re.compile(r"^[イロハニホヘトチリヌルヲワ]?[△*]?[\s\d,.\-—–%()*※×△〃″…・?\[\]:/'°△]*$")


def cells(t):
    """(kind, label, era) for every label of a table: headings level by level, part names, text cells."""
    e0 = next(iter(ERAS.findall(str(t.get("title")) + str(t.get("caption_extra")))), None)
    for p in t.get("parts", []):
        if p.get("label"):
            yield "p", p["label"], e0
        cs = p.get("columns", [])
        for c, e in zip(cs, eras(cs)):
            for x in str(c).split(" — "):
                yield "c", x, e or e0
        rows = p.get("rows", [])
        for j in range(len(cs)):
            col = [r[j] for r in rows if j < len(r) and isinstance(r[j], str) and CJK.search(r[j])]
            for c, e in zip(col, eras(col)):
                yield ("r" if j == 0 else "x"), c, e or e0


def series_tables(series):
    from chapters import SERIES
    for b in SERIES[series]["books"]:
        with open(os.path.join(ROOT, "data", b + ".json"), encoding="utf-8") as f:
            for t in json.load(f):
                yield b, t


def load_dict(series):
    d = os.path.join(HERE, series)
    j = lambda n: json.load(open(os.path.join(d, n), encoding="utf-8")) if os.path.exists(os.path.join(d, n)) else {}  # noqa: E731
    return j("dict.json"), j("over.json")


def families(series):
    """{book/table: "topic:family label"} and the topic of every table that has one."""
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, "..", "crosslinks", "families", series + "--*.json"))):
        top = os.path.basename(f)[len(series) + 2:-5]
        with open(f, encoding="utf-8") as fh:
            for i, x in enumerate(json.load(fh)["families"]):
                for m in x["members"]:
                    out[m] = top + ":" + x["label"]
    return out


def one_book(args):
    series, b, fam = args
    D, over = load_dict(series)
    L = Labeller(D, over)
    L.seen = {}
    n, use, kind, ex = collections.Counter(), collections.Counter(), {}, {}
    memo = {}
    with open(os.path.join(ROOT, "data", b + ".json"), encoding="utf-8") as fh:
        T = json.load(fh)
    for t in T:
        reg, m = region_of(t), b + "/" + t["id"]
        f = fam.get(m, "")
        keys = tuple(x for x in (f.split(":")[0], f, m) if x in over)
        for k, s, e in cells(t):
            if NUM.match(s) or not CJK.search(s):
                continue
            n["all"] += 1
            c = (s, reg, keys, e)
            if c not in memo:
                L.miss = set()
                v = L.en(s, reg, keys, e)
                memo[c] = (v is not None, L.miss)
            ok, miss = memo[c]
            n["done"] += ok
            for x in miss:
                use[x] += 1
                kind.setdefault(x, collections.Counter())[k] += 1
                ex.setdefault(x, collections.Counter())[f or m] += 1
    return n, use, kind, ex, L.seen, L.ex


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("series")
    ap.add_argument("--out", help="write the labels without English, with their uses, to this file")
    ap.add_argument("--places", help="write the labels read as dates or place names to this file")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()
    from chapters import SERIES
    fam = families(a.series)
    n, use, kind, ex, seen, sample = (collections.Counter(), collections.Counter(), {}, {}, collections.Counter(), {})
    with multiprocessing.Pool(a.jobs) as pool:
        for n1, u1, k1, e1, s1, x1 in pool.imap_unordered(one_book, [(a.series, b, {m: f for m, f in fam.items() if m.startswith(b + "/")}) for b in SERIES[a.series]["books"]]):
            n.update(n1)
            use.update(u1)
            seen.update(s1)
            sample.update(x1)
            for d, d1 in ((kind, k1), (ex, e1)):
                for k, v in d1.items():
                    d.setdefault(k, collections.Counter()).update(v)
    print(dict(n), "%.1f%% done" % (100 * n["done"] / n["all"]), "missing keys", len(use), "characters", sum(map(len, use)))
    if a.out:
        with open(a.out, "w", encoding="utf-8") as fh:
            json.dump([[k, v, dict(kind[k]), ex[k].most_common(8), sample.get(k)] for k, v in sorted(use.items(), key=lambda x: (-x[1], x[0]))], fh, ensure_ascii=False)
    if a.places:
        with open(a.places, "w", encoding="utf-8") as fh:
            json.dump([[k, v, c] for (k, v), c in seen.most_common()], fh, ensure_ascii=False)


if __name__ == "__main__":
    main()
