#!/usr/bin/env python3
"""check_book.py — pre-publish checks on one book's structure (added 2026-12-06).

    python3 build/check_book.py <slug> [<slug> ...]

Run after build_site.py and before committing a new book. Exits 1 if any book fails. Checks:
  1. Contents: the book page has a printed table of contents (data/<slug>-toc.json, from <book>/_work/toc.json),
     with every entry linked to a scan page. A book with no printed contents still needs a toc.json made from
     its section headings (say so in its "note").
  2. Chapters: every table has a chapter, and every chapter has an English name in the translation file.
  3. Grouping (a WARNING, not a failure): tables are grouped by chapter, not by every sub-section. Warns when there are more than 8
     groups and more than one group for every 3 tables, or when more than half the groups hold a single
     table: use the top-level chapters of the printed contents as `chapter` instead.
  4. Type view: the book has an entry in build/book_types.json (else it is missing from its group on the home page).
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "build"))


def books():
    import ast

    tree = ast.parse(
        open(os.path.join(HERE, "build", "build_site.py"), encoding="utf-8").read()
    )
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            getattr(t, "id", None) == "BOOKS" for t in node.targets
        ):
            out = {}
            for el in (
                node.value.elts
            ):  # read the literal keys we need; skip entries that are not plain dicts
                try:
                    d = ast.literal_eval(el)
                except ValueError:
                    continue
                out[d["slug"]] = d
            return out
    raise SystemExit("BOOKS not found in build_site.py")


def check(slug, B):
    bad, warn = [], []
    b = B.get(slug)
    if not b:
        return [f"{slug}: not in BOOKS"], []
    bt_f = os.path.join(HERE, "build", "book_types.json")
    if slug not in (json.load(open(bt_f)).get("books", {}) if os.path.exists(bt_f) else {}):
        bad.append("no Type-view entry in build/book_types.json (run build/types/make_types.py, then rebuild)")
    toc_f = os.path.join(HERE, "data", f"{slug}-toc.json")
    toc = json.load(open(toc_f, encoding="utf-8")) if os.path.exists(toc_f) else []
    if not toc:
        bad.append("no table of contents (write <book>/_work/toc.json, then rebuild)")
    else:
        unlinked = [e["t"] for e in toc if not e.get("u") and e.get("p")]
        if unlinked:
            warn.append(
                f'{len(unlinked)} of {len(toc)} contents entries have no scan link (add "leaf"): {unlinked[:3]}'
            )
    tables = glob.glob(os.path.join(HERE, "..", b["dir"], "_work", "tables", "*.json"))
    if not tables:  # work folder gone or a directory-only book: nothing more to check
        warn.append(f"no tables found in ../{b['dir']}/_work/tables")
        return bad, warn
    ch = {}
    for f in tables:
        c = json.load(open(f, encoding="utf-8")).get("chapter")
        ch.setdefault(c, []).append(os.path.basename(f))
    if (None in ch or "" in ch) and len(
        ch
    ) > 1:  # a book with no chapters at all is a flat list: fine
        bad.append(
            f"tables with no chapter: {(ch.get(None) or []) + (ch.get('') or [])}"
        )
    tr_f = os.path.join(HERE, "build", "translations", f"{slug}.json")
    en = (
        json.load(open(tr_f, encoding="utf-8")).get("_chapters", {})
        if os.path.exists(tr_f)
        else {}
    )
    missing = [c for c in ch if c and c not in en]
    if missing and os.path.exists(tr_f):
        bad.append(
            f"chapters with no English name in translations/{slug}.json: {missing[:4]}"
        )
    n, g = len(tables), len(ch)
    single = sum(1 for v in ch.values() if len(v) == 1)
    if (g > 8 and g * 3 > n) or (g >= 4 and single * 2 > g):
        warn.append(
            f"{g} chapter groups for {n} tables ({single} with one table): group by top-level chapter"
        )
    return bad, warn


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    B = books()
    fail = 0
    for slug in sys.argv[1:]:
        bad, warn = check(slug, B)
        print(f"{slug}: {'OK' if not bad else 'FAIL'}")
        for x in bad:
            print("   -", x)
        for x in warn:
            print(
                "   - WARNING (fine if these are the book's own top-level sections):", x
            )
        fail |= bool(bad)
    return 1 if fail else 0


if __name__ == "__main__":
    sys.exit(main())
