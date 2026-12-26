# CLAUDE.md — Old Tables of East Asia (stat-tables site)

Static site of statistical tables, directories and chronologies transcribed from yearbooks and handbooks on Japan,
Korea, Taiwan, Manchuria, China and the South Seas Mandate, in English, Japanese, Chinese or both. This file is the
authoritative process (rewritten 2026-11-10; previous versions in `docs/oldclaudemds/`). When a rule changes, change it
here and in the templates, not in memory notes.

Other files to read when the task needs them:
- **`LESSONS.md`** — what goes wrong with each kind of volume and layout (scan quality, kanji vs Arabic figures,
  sideways pages, split tables, sub-tables, giant tables, agent behaviour, checking, publishing traps). Read it before
  planning a new book.
- **`docs/ndl.md`** — rules for every NDL request: page-image downloads (`../_pipeline/ndl_dl.sh`) and catalogue
  searches (one request at a time, ≥ 5 s apart, back-off, non-identifying User-Agent). Read it before touching NDL.
- `docs/reference.md` — llm/Codex/agy pipelines, toolkits, kanji numerals, directories, charts, Search, map links.
- `docs/stages/` — one file per later stage (translations, tags, similar tables, topics and maps, finder pages, English labels):
  read the one for the stage you are at.
- `../queue.md` — the book log (what is done, where, which model, special instructions per book).
- `docs/later-tasks.md` — agreed tasks not yet done; check it when idle.

## Where things are

- **Live site:** https://froginawell.net/reference/old-tables/ (the user updates that copy; a push does not).
  **GitHub Pages** (https://kmlawson.github.io/playground-stat-tables/) deploys from `main` on every push (the draft).
- **Sources are outside the repo:** each book's transcriptions are JSON in `../<Name_Year>/_work/` (`tables/`,
  `directory/`, `chronology/`, `toc.json`, `STATUS.md`). The build reads them through `STAT_TABLES_ROOT`.
- **Built output (committed, never edited by hand):** `index.html`, `about.html`, `search.html`, `book/<slug>/`,
  `data/<slug>.json` (+ `-toc.json`), `downloads/`, `topics/`, `figures/`, `support/`. Change `build/` and rebuild.
- **Hand-written site scripts at the root:** `charts.js`, `daychart.js` (time-use survey charts, `docs/reference.md`), `tags.js`, `tags.css`, `fold.js`, `annotate.js`.
  `simp.js` (the header's "简 Simplified" option: Chinese books in 简体字, all others in Japanese 新字体, display only)
  is built, not hand-written: `build/simplify/` (`tables.json` from OpenCC + Unihan via `make_simp_table.py`;
  `inject.py` writes `simp.js` trimmed to the characters the site uses and adds it to every page at the end of the build).
- **`build/`:** `build_site.py` (the `BOOKS` list, loaders, English layer, topic pages, templates); `build_downloads.py`;
  `build_search.py`; `build_tags.py`; `bump_version.py` + `VERSION.json`; `cost/` (cost page and its ledger); `about_text.py` (the author's own text:
  change only when asked); `added_dates.json`; `leafmaps/`; `translations/<slug>.json`; `tags/`; `topics/`;
  `crosslinks/`; `finders/`; `example/` (templates `BRIEF.md`, `MISSION.md`).
- **Next to the repo:** `../_pipeline/` (`toc_leaves.py`, `kits/`), `../_codex/`, `../_haiku/`, `../_review/`, `../_toc/`.
- **Where the project lives** (user, 2026-12-05): `~/shell/projects/old-tables/` on the local disk is the project
  root. This repo is `stat-tables-site/` in it, a plain clone of GitHub `playground-stat-tables` with its own `.git`
  (history before 2026-11-17 squashed; the old history is in `/Volumes/Oma/stat-tables-site-git-backup-2026-12-02.bundle`).
  Beside it: `_pipeline/`, `_codex/`, `_haiku/`, `_review/`, `_toc/`, `_research/`, `queue.md` and the book folders
  (transcriptions; page images of finished books are not kept). No external drive is needed to work. The old copies
  on T7 (`/Volumes/T7/shell/yearbooks/japanyearbooks`) and Oma are archives, not to be worked in.

## Hard rules (every book, every sub-agent prompt)

- **No OCR, ever.** Every figure is read from the page image by a vision model: no tesseract, Apple Vision, PDF text
  layers, OCR files, or pixel/stroke-counting scripts. Cropping, zooming and contrast are fine. Say this in every prompt.
- **Never guess.** Transcribe as printed, misprints included; re-add every printed total and note whether it
  reconciles; never correct the source. A wrong digit is worse than a blank.
- **Romanised text stays as printed** (user, 2026-11-28). Never convert, modernise or standardise romanised names or
  words in a transcription (Tokio, Kiangsu, Taihoku stay as printed). A converted form may be added later as a separate
  display option, but not yet. Our own English titles and descriptions follow `docs/stages/translations.md`.
- **Two kinds of empty cell.** Empty in the original = `""`; unreadable = `"[?]"` (the whole cell, never `"12[?]"`)
  plus a note naming row and column. New books get `"blank_marking": true`.
- **A printed total never decides a digit**, with two exceptions: the 一/二/三 stroke grouping (kanji numerals) and
  3-vs-8 (Western figures) — only when exactly one reading reconciles a printed sum, sub-total, balance or %-to-100,
  every other cell in that sum is certain, never chained, and the cell is listed in `transcriber_notes`.
- **No deleting by agents** (user, 2026-11-10): mission agents never run `rm`; crops stay in `crops/` until the book is
  finished. The orchestrator never chains `rm` into other commands.
- **Privacy.** Nothing identifying the user in commits, request headers (User-Agent/From), file metadata or pages.

## Models and agents

- **Claude sub-agents** by default; Codex/agy/the `llm` CLI only for books the user names for them (`../queue.md`).
- **Haiku**: light tables, at most one dense page, no spreads; tell it to keep figures exactly as printed and not to
  mark clearly read figures `[?]`. **Sonnet**: the default — multi-page tables, split/spread tables, directories,
  chronologies, contents, surveys, translations, tags. **Opus**: kanji (stacked-stroke) numerals, very dense small type.
- **At most 10 agents at a time** (the user may set a lower limit for a book). Pass the model on every Agent call and
  set `"model"` in the BOOKS entry to the models that did the reading.
- **Checking is light** (user, 2026-10-28 / 11-03): after the missions only mechanical assembly and publishing. No
  random checks, no Opus spot-checks, no second transcriptions of Arabic-numeral tables. A non-reconciling total stays
  as printed with a note. **No routine blind re-reads** (user, 2026-11-17 — Taiwan 家計調査 1937: 8 Opus re-readers,
  $36 = 22% of the book's agent cost, filled 271 cells of ~189k). Unreadable cells stay `[?]` and are published.
  **Exception:** when a reader seems to have gone AWOL or its output looks highly suspicious (wrong rows, figures that
  contradict the rest of the book wholesale, a block of `[?]` on a clean page), a blind re-read of that reader's work
  is allowed. Never when the `[?]` or doubts come from the quality of the scan itself.

## Workflow for a book

1. **Scan.** Book folder `<Name_Year>/` next to this repo, work in `<Name_Year>/_work/`. Page images in
   `full/pNNNN.{jpg,png}` (`pNNNN` = PDF page / scan leaf, 1-based; `build/leafmaps/<slug>.json` if the online viewer
   counts differently); 1600–1800 px copies in `plan/`. Check `df -h` first; download gently. Pilot one mission on a
   doubtful scan before committing to the book (see LESSONS.md).
2. **Contact sheets and survey.** `contactsheet` skill: 8 frames per sheet (4×2) in `sheets/`. Sonnet survey agents
   (~16–18 sheets each, brief `plan/SHEET_SURVEY.md`) write one line per frame:
   `pNNNN | p. | START/CONT | kind | tables starting | ENDS/RUNS-ON | density | ROT | note (Q:good/fair/poor …)`.
   **Rotate every sideways page upright in `full/` and `plan/` before any mission** and tell agents it has been done.
3. **Printed contents first.** An agent reads the contents pages by eye into `_work/toc.json`
   (`{"entries": [{"level", "title", "page", "src"}]}`, every chapter and listed section); re-read uncertain page
   numbers from tight crops. Unpaged entries get a `found_leaf` from survey/mission headings — never from a dedicated
   re-read of the book. `python3 ../_pipeline/toc_leaves.py <book>/_work` maps pages to leaves via `plan/survey.json`
   (no survey.json, e.g. books run with other tooling: `python3 ../_pipeline/toc_leaf_from_tables.py <book>` after
   assembly). **This step is required whatever tool reads the tables** (Gemini/agy, Codex and other ad-hoc pipelines
   too — user, 2026-12-06: four Neon books were published without contents). A book with no printed contents gets a
   toc.json built from its printed section headings, with a "note" saying so.
4. **Brief and missions.** Copy `build/example/BRIEF_arabic.md` (Arabic figures / English text: 3-vs-8 rule) or `BRIEF_kanji.md` (kanji numerals: 一/二/三 rule) as `BRIEF.md` (rules, JSON format, a "This book" section: language,
   numerals, chapter naming, page numbering, layout quirks, units) and `MISSION.md`. `plan/make_plan.py` builds
   `missions.json` from the survey: frames grouped into table runs, a multi-frame table kept in one mission, very long
   runs cut into fragment missions (`tables/frag/`); model per mission from density and layout. `plan/prompt.py`,
   `plan/next.py` and a `launch.sh` drive them; `validate.py` checks files. Directories and chronologies get their own
   missions. Each mission writes `reports/<MID>.md` (one line per frame, every heading seen). Run on a rolling basis;
   reply to the user per mission only "N done, M left" — taken from `python3 ../_pipeline/progress.py <Book>` (disk:
   reports + agy replies vs missions + launched; also printed at the end of `plan/nx.sh`), never from counting
   completion notices (user, 2026-12-01). When it says "ALL DONE", start assembly at once.
   **Prep-only requests** ("prepare X for extraction", no launch): once the survey and missions are ready, report
   to the user how many tables (estimated from the survey), how many missions, and which model(s) they will use
   (with counts per model), then wait for the go-ahead.
5. **Assembly** (mechanical): `join_frags.py`; merge sub-table files of the same `table_no`; duplicates to
   `tables_dup/`; check `table_no` coverage against the contents and send a small fix mission for orphans; normalise
   chapters from the divider frames (by a table's first printed page), titles and odd cells; `validate.py`.
   **`chapter` is the top-level chapter of the printed contents** (e.g. `第二章 家屋狀況`, `二 卸賣物價の傾向`), not
   every 節 or sub-heading: the book page groups tables by it (user, 2026-12-06: "too many sections … divide it by
   chapters"). Log
   follow-ups in `FIXES.md`. Huge single-part books get bracketed virtual chapters in printed order.
6. **Errata slips** (正誤表) on front frames: transcribe into `_work/errata.json` and attach each correction as a note.
7. **English layer** (title translations) — required for every Japanese, Chinese and Korean book, before the first
   build: `docs/stages/translations.md`.
8. **BOOKS entry, build, downloads** (below; also `python3 build/types/make_types.py` — the home page's Type view, `build/book_types.json`: a new book that matches no rule lands in Books on particular subjects → Other and is printed; add a rule; a book with kanji-numeral figures needs `"kanji_full"` and a clean `node build/check_kanji_mode.js <slug>`, see BOOKS entry), then the post-build stages, each with its own instructions:
   - **Tags** (every book): `docs/stages/tags.md`.
   - **Similar tables / Compare** (every book in a series — including a second edition, which starts a new series;
     user, 2026-11-10): `docs/stages/similar-tables.md`.
   - **Chart topic tags and map links** (when tables fit): `docs/stages/topics-and-maps.md`.
9. **Finder pages** (Population etc.): for every book with tables that belong on a finder page, as part of publishing
   (user, 2026-11-10: not batched) — `python3 build/finders/status.py --batches` after the first build, specs, rebuild:
   `docs/stages/finder-pages.md`.
10. **Gate: `python3 build/check_book.py <slug>`** after the build — it must print OK (no contents list, contents
    without scan links, or chapters missing on some tables fail it; read any WARNING about over-fine chapter groups).
    `cleanup_book.sh` refuses to delete the page images while `_work/toc.json` is missing, since the contents are read
    from them.
    **Publish** (below), record the state in `_work/STATUS.md` and `../queue.md`, push each volume as soon as it is
    complete.
11. **Clean up — always, right after the book is pushed and the deploy has succeeded** (user, 2026-11-10; part of
    publishing, not optional, not left to the user): `bash ../_pipeline/cleanup_book.sh <Name_Year> "<title> <edition>
    <year> (<source id>)" [<Oma subfolder>]`. It backs the downloaded frames (`full/`, or `full_orig/` if pages were
    rotated) up as a lossless img2pdf PDF to `/Volumes/Oma/Book Scans/` if Oma is mounted, else to
    `/Volumes/T7/Book Scans/` if T7 is mounted, and checks the page count; if neither drive is mounted it makes no backup
    (user, 2026-12-05: the images can always be downloaded again). Then it deletes `full/`, `full_orig/`, `rot/`,
    `crops/`, `sheets/` and the `plan/` image copies with `find -delete` (no `rm` prompts). It stops without deleting
    only if a backup's page count differs. Never deletes `tables/`, `directory/`,
    `chronology/`, `toc.json`, `reports/` or plan scripts. **First save the cost ledger (see "Cost records" below) —
    never delete a transcript before that. Then, by hand, delete only your own session's finished
    sub-agent transcripts** (`find ~/.claude/projects/<project>/<your session id>/subagents -type f -delete`, literal
    path, once none of your agents is running) — never another session's (user, 2026-11-10). Record "scan on Oma" (or T7, or "no backup"),
    "images deleted" in `STATUS.md` and `../queue.md`.

## Cost records (user, 2026-11-17)

How many agents were used, of what kind, and how many tokens they took is kept for good in **`build/cost/ledger.json`**
(committed), so that `support/cost.html` stays accurate after transcripts are gone. Claude Code's transcripts do not
last: sub-agent transcripts are deleted after each book and old session logs are pruned, and an agent whose transcript
is gone can only be estimated from its completion notice.

- **Save the ledger before any transcript is deleted** — at the end of each book (before the clean-up step), and at the
  end of any long session that launched agents, even if no book was finished:
  `nice -n 15 python3 build/cost/parse_logs.py && python3 build/cost/save_ledger.py && python3 build/cost/make_page.py`
  (about a minute). Commit `build/cost/ledger.json` and `support/cost.html` with the book.
- **What the ledger holds.** Per sub-agent launch: book, model (Opus / Sonnet / Haiku), date, task description, final
  context tokens, tool calls and duration from its completion notice, and — while its transcript still exists — its
  exact usage (input, cache writes, cache reads, output; Haiku split at the 100K-prompt price step). Per session:
  the orchestrator's usage by book and model. Merging never loses a saved figure. Session ids are hashed; nothing in
  it identifies the user.
- **So that every agent is counted for the right book:** name the book folder (e.g. `Kakei_Chosa_1935`) in every Agent
  prompt and pass `model` on every Agent call; give survey, contents, translation and tagging agents a description
  that says what they are ("Survey Kakei 1935 sheets"). Work done through Codex, agy or the `llm` CLI is NOT in the
  ledger: note the model, number of runs and any token/cost figures the tool prints in the book's `_work/STATUS.md`.
- In each book's `_work/STATUS.md` and in `../queue.md`, record the number of missions and agents by model when the
  book is finished (as before).
- Prices are in `build/cost/make_page.py` (`PRICE`); a model with no entry there is priced as Opus — add its list
  price when a new model starts doing the orchestration or the reading.

## BOOKS entry

`slug`, `dir`, `title` (simple title + edition year, e.g. "朝鮮年鑑 1940"; notes such as "(incomplete scan)" go in
`note`), optional `subtitle` (romanisation/edition, English title), `publisher`, `blurb` (English overview), `source`,
`gaps` (what is and isn't transcribed, how it was read and checked, `[?]` count), `scan` (`…/page/n{leaf}/…` for IA,
`https://dl.ndl.go.jp/pid/<pid>/1/{leaf}` for NDL, Commons `…index.php?title=File:<name>&page={leaf}`; `None` if not
online), `item`, `model`, `blank_marking: True`; optional `group`. Home-page sections come from the slug prefix
(`japan-`, `china-`, `korea-`, `taiwan-`, `manch…`) or `group`. Name books by edition year. Slugs: 朝鮮年鑑 =
`korea-nenkan-YYYY`, 朝鮮事情 = `korea-YYYY`, 中華民國統計提要 = `china-tongji-YYYY`.

**Kanji numerals kept as printed need `kanji_full`** (user, 2026-12-05). The page shows kanji figures as Arabic
(`build/kanji_nums.js`, display only), but by default it leaves a lone digit alone (九, 三 may be a word or a name), so a
column of counts reads 九 | 29 | 三, left-aligned and half in kanji. Every book whose tables hold figures in kanji
numerals gets `"kanji_full": "digits"` (a cell that is one digit converts; dates and lists such as 大正六、六、一七 or
一、二、三 stay as printed); listings with yen and sen printed 二、五〇 get `"cells"` (、 then two digits is a decimal
point — wrong anywhere else). Before committing a kanji book run `node build/check_kanji_mode.js <slug>`: it must
print nothing (run it without a slug to check the whole site).

## Building and publishing (this session runs the repo — user, 2026-10-06)

- `git status` and the recent log first; if another session is working in this checkout, use your own worktree.
- Branch from `origin/main` with `--no-track`.
- `python3 build/bump_version.py` before building for anything more than a minor fix; give the new number in the reply.
- Build (`nice`): `python3 build/build_site.py
  --changed` after adding or editing a book or two (~30–45 s): only books whose inputs changed are recomputed and only
  their pages rewritten; everything shared is rebuilt from the cached per-book data. Without `--changed` (or with
  `--full`) everything is recomputed (~2 min); do that after changing build code, templates or shared configuration —
  the per-book keys already include the build code, so a code change also triggers a recompute in `--changed` mode.
  Caches (not committed): `build/cache/books.json` (per-book data/page keys), `population_claims.pkl` (finder claims
  per spec), `simp_chars.pkl` (characters per file). The version line is no longer baked into book pages
  (`version.js`), so a bump touches a handful of files. For a new book then `uv run --with openpyxl
  build/build_downloads.py` and build again.
- Commit only what the change made (plus pages a shared-code change touched); revert other books' rebuilt downloads.
  Commit trailer as given by the session; never the user's identity.
- `git merge-base --is-ancestor origin/main HEAD`, then `git push origin refs/heads/<branch>:refs/heads/main` (never a
  bare `git push`); watch the Pages deploy with `gh run watch`.
- Full Search (Pagefind, not in git): `bash build/search_gently.sh` once after a batch of books — never the bare
  `build_search.py` on the user's machine (a full-speed run made it unusable, 2026-11-13). It runs at background QoS,
  2 threads, Spotlight-free folder, memory watchdog, and packs `../search-index-upload.tar.gz` for the user.
- Heavy local jobs: `nice -n 15`, thread limits = cores − 3, one at a time.
- Shell: `cp`/`mv` are interactive aliases (`\cp -f`, `\mv -f`), `noclobber` is on (`>|`, `>>|`), unmatched globs abort.
