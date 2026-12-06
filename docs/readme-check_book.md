# check_book.py

`python3 build/check_book.py <slug> [<slug> ...]`: pre-publish gate on a book's structure. Run it after `build_site.py` and before committing (CLAUDE.md, workflow step 10). Exits 1 on failure.

- **Fails** when the book page has no printed contents (`data/<slug>-toc.json` empty or missing). Fix it by writing `<book>/_work/toc.json` (step 3) and rebuilding.
- **Fails** when some tables have a `chapter` and others don't. A book with no chapters at all counts as a flat list and passes.
- **Warns** when contents entries that have a page number lack a scan link (add `"leaf"`; see `_pipeline/toc_leaf_from_tables.py`). Many older books have such entries, so this is only a warning.
- **Warns** when tables are grouped too finely: more than 8 groups and more than one group per 3 tables, or more than half the groups holding a single table. In that case use the top-level chapter of the printed contents. Books whose own top-level sections are that small (e.g. reading surveys) can ignore the warning.

Added 2026-12-06, after four books were published without contents and one was grouped by every 節.
