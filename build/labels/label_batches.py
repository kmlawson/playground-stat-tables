#!/usr/bin/env python3
"""Cut the labels without English (label_collect.py --out) into translation batches: core.txt files (the commonest labels) or
files by family of similar tables, each headed by the already fixed terms that occur in it."""
import argparse
import collections
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "crosslinks")]
from label_rules import places  # noqa: E402


def titles(series):
    from chapters import SERIES
    out = {}
    for b in SERIES[series]["books"]:
        with open(os.path.join(HERE, "..", "translations", b + ".json"), encoding="utf-8") as f:
            for k, v in json.load(f).items():
                if isinstance(v, dict) and "t" in v:
                    out[b + "/" + k] = v["t"] + " — " + v.get("d", "")[:160]
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("series")
    ap.add_argument("missing")
    ap.add_argument("outdir")
    ap.add_argument("--core", type=int, default=0, help="only the N commonest labels, with the topics each is used in")
    ap.add_argument("--topic", help="only labels used mostly in this topic")
    ap.add_argument("--not-topic", default="", help="leave this topic out")
    ap.add_argument("--size", type=int, default=1200)
    ap.add_argument("--prefix", default="b")
    a = ap.parse_args()
    M = json.load(open(a.missing, encoding="utf-8"))
    p = os.path.join(HERE, a.series, "dict.json")
    D = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    if a.core:
        M = M[: a.core]
        groups = [("", M)]
    else:
        g = collections.OrderedDict()
        for x in M:
            g.setdefault(x[3][0][0], []).append(x)
        if a.topic:
            g = {k: v for k, v in g.items() if k.split(":")[0] == a.topic}
        g = {k: v for k, v in g.items() if not a.not_topic or k.split(":")[0] != a.not_topic}
        groups = sorted(g.items(), key=lambda kv: (":" not in kv[0], kv[0]))
    en = titles(a.series)
    batches, cur, n = [], [], 0
    for name, xs in groups:
        while xs:
            take = xs[: a.size - n]
            cur.append((name, take))
            n += len(take)
            xs = xs[len(take):]
            if n >= a.size:
                batches.append(cur)
                cur, n = [], 0
    if cur:
        batches.append(cur)
    terms = sorted((k for k in D if len(k) > 1 and D[k] and "{" not in k), key=len, reverse=True)
    P = places()
    PL = {k: v for r in ("China", "Manchuria", "Korea", "Taiwan", "Karafuto", "Kwantung", "Other", "Japan") for k, v in P.get(r, {}).items() if 1 < len(k) < 9 and (k[-1] not in "府県市区町村庁" or len(k) < 3)}
    for i, b in enumerate(batches, 1):
        nm = "%s%02d" % (a.prefix, i)
        keys, lines, no = [], [], 0
        for name, xs in b:
            if name:
                lines.append("\n## " + (name.split(":", 1)[1] + "  [" + name.split(":")[0] + "]" if ":" in name else en.get(name, name)))
            for k, _, _, ex, sm in xs:
                no += 1
                keys.append(k)
                e = "   e.g. " + sm if sm else ""
                if a.core:
                    c = collections.Counter()
                    for f, v in ex:
                        c[(f.split(":")[1] + " [" + f.split(":")[0] + "]" if ":" in f else en.get(f, f).split(" — ")[0])[:90]] += v
                    e += "   | " + "; ".join(f for f, _ in c.most_common(4))
                lines.append("%d\t%s%s" % (no, k, e))
        body = "\n".join(keys)
        use = [t for t in terms if t in body][:700]
        pl = [t for t in PL if t in body and t not in D][:500]
        head = ("# Place names from our glossary (use these forms, unless the table is about another place of that name)\n" + "; ".join("%s = %s" % (t, PL[t]) for t in pl) + "\n\n") if pl else ""
        head += "# Terms already fixed\n" + "; ".join("%s = %s" % (t, D[t]) for t in use) + "\n\n" if use else ""
        with open(os.path.join(a.outdir, nm + ".txt"), "w", encoding="utf-8") as f:
            f.write(head + "# Labels\n" + "\n".join(lines) + "\n")
        with open(os.path.join(a.outdir, nm + ".json"), "w", encoding="utf-8") as f:
            json.dump(keys, f, ensure_ascii=False)
    print(len(batches), "batches", sum(len(x) for b in batches for _, x in b), "labels")


if __name__ == "__main__":
    main()
