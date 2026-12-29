# Stage: English row and column labels (the "Labels" switch)

Book pages of a series in `build/labels/<series>/` have a switch **Labels: Original / English / Both** (user, 2026-12-25).
Only the display changes: the data, downloads and CSV keep the labels as printed. First series: `japan-tokei` (1903–1940).

- **How a label gets its English** (`build/labels/label_rules.py`): footnote marks, numbering and units are taken off;
  dates (明治三十五年 → 1902; 同三年 takes the era printed before it) and places are done by rule, the places from the
  place glossary (`build/names/glossary.json`) and the Population finder's gazetteer; numbers become `{}` (三年以上五年未満 →
  `{}年以上{}年未満`); the rest is looked up in `japan-tokei/dict.json` (keys in modern character forms, no spaces).
  `null` = looked at, no English (garbled, reading of a name unknown): the printed label is shown.
- **Exceptions:** `japan-tokei/over.json` = {topic, "topic:family label" or "book/table": {key: English}}. `unsure.json` =
  labels the translator marked as doubtful.
- **Correct a word:** change it in `dict.json` (or add an exception), then build. `build_site.py` runs `label_make.py`, which
  writes `data/labels/<slug>.json` for the volumes whose data, dictionary or rules are newer.
- **New translations always go into the dictionary** (user, 2026-12-29): merge them with `label_merge.py` and commit `dict.json` with
  the book, so that later volumes reuse them.
- **A new volume of the series:** build it once, then
  `python3 build/labels/label_collect.py japan-tokei --out <work>/missing.json`,
  `label_batches.py japan-tokei <work>/missing.json <work>/in` (1,350 labels a batch), one Sonnet agent per batch with
  `TASK.md` (copy it and `label_check.py` as `check.py` into the work folder), `label_merge.py japan-tokei <work> b01 …`.
- **A new series:** first the 2,000–2,500 commonest labels with `--core` (Opus), read them through, then the rest by topic.
- Charts are planned from the printed labels and only drawn with the English ones (`tr` in `charts.js`).
