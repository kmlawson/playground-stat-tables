# _pipeline/toc_leaf_from_tables.py

`python3 _pipeline/toc_leaf_from_tables.py <BookFolder> [--dry-run]`: gives each entry in `<BookFolder>/_work/toc.json` a scan `"leaf"`, so the contents list on the book page links to the scan.

Use it for books that have no contact-sheet survey (`plan/survey.json`), where `toc_leaves.py` cannot be used, e.g. books read with Gemini/agy.

- **Known pairs:** each table's first image and first printed page give one known (page, frame) pair.
- **Placing an entry:** its frame is counted from the nearest known pair at or before its page, at 2 printed pages per frame for spreads or 1 for single pages, whichever fits the known pairs better.
- **Left alone:** entries that already have a leaf, and entries with no printed page.

Run it after the tables are assembled. Rebuild afterwards.
