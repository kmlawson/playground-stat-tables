# hit_dl.py

`python3 _pipeline/hit_dl.py <BookFolder> <year> [--pause SECONDS]` (run from the old-tables folder)

Downloads the Hitotsubashi University IER copy of a 大日本帝國統計年鑑 volume
(https://d-infra.ier.hit-u.ac.jp/Japanese/govstat-database/statistical-yb/<year>/): every spread image the year's page
lists (`tab_jpeg/<year>_NNN.jpg`) and the front-matter PDF if there is one, into `<BookFolder>/_work/alt_hit/`.

- One request at a time, `--pause` seconds apart (default 5); retries with back-off (30 s, 2 min, 10 min).
- Resumable: complete files are skipped, so it can be stopped and run again.
- Log: `<BookFolder>/_work/alt_hit/hit_dl.log`, one timestamped INFO/WARNING/ERROR line per file.

Why: the user asked (2026-12-07) for a second, independent scan of each imperial yearbook taken from NDL. The clearer
scan is read by default; a table that comes back with more than a few `[?]` cells is checked against the other copy.
The Hitotsubashi spreads are about 2,000 px wide (two pages per image); NDL scans are usually larger.
