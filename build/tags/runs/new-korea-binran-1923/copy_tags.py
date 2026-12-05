"""korea-binran-1923 is the 統計便覽 booklet bound into korea-tokanfu-1922 第4編 (copied, not re-read: see
_pipeline/binran/carve.py). Its tags are copied from the bound-in copy's assignments: korea-tokanfu-1922:p4-NNNN_k
-> korea-binran-1923:pNNNN_k, for every table of the 1923 book. Run from the repo root."""
import json, os
P = "build/tags/published/assignments.json"
D = json.load(open(P, encoding="utf-8"))
A = D["assignments"]
ids = [t["id"] for t in json.load(open("data/korea-binran-1923.json", encoding="utf-8"))]
n = miss = 0
for i in ids:
    src = A.get("korea-tokanfu-1922:" + i.replace("p", "p4-", 1))
    if src is None:
        miss += 1
        print("no tags for", i)
        continue
    A["korea-binran-1923:" + i] = dict(src, stage="copied-from-korea-tokanfu-1922")
    n += 1
with open(P, "w", encoding="utf-8") as fh:
    json.dump(D, fh, ensure_ascii=False, separators=(",", ":"))
print(n, "copied,", miss, "missing")
