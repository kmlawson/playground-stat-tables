# LESSONS.md — what table extraction has taught us, by kind of volume

Short, case-specific lessons (2026-09 to 2026-11). The rules themselves are in `CLAUDE.md`; this file says what goes
wrong and what to do about it. Add a line when a book teaches something new.

## Choosing whether a scan is worth it
- Pilot first: one mission, then count `[?]`/blank cells. 朝鮮年鑑 1941 (NDL, 5068 px per spread, 2–3 kanji digits per
  cell) came out ~68% blank and was abandoned after 12 of 50 missions.
- Sharp 400 dpi bilevel (NLC/Commons 1935 統計提要) and 6,000 px NDL spreads read cleanly; 300 dpi bilevel with broken
  or doubled type (Commons SSID 1947) gives ~1.5% `[?]` after the first reading.
- Downloads: one request at a time, a few seconds apart, descriptive non-identifying User-Agent (NDL downloads and
  catalogue searches: `docs/ndl.md`). Commons: use the API
  (`prop=imageinfo`) for the file URL; `pdfimages -png` keeps bilevel pages lossless.

- DjVu (Commons/CADAL): `ddjvu -format=pbm -page=N` then `magick x.pbm full/pNNNN.png` (~0.6 s a page; writing a
  bilevel PNG straight from TIFF with `-type bilevel` took 5 s a page). Commons `&page=N` is the DjVu page.
- 民國叢書 photo-reprints (CADAL, 第一次中國教育年鑑 1934) can be badly broken type: 4 prints like 1, 3/5/8 and 0/6/9 lose
  strokes; contact-sheet quality ratings miss it (pages rated "good" gave 50% [?] to Sonnet). Sample full-res crops first.

## By kind of volume
- **Vertical Japanese with kanji (stacked-stroke) numerals** (NDL 統計書, 行政年報, 朝鮮年鑑): Opus. A Sonnet trial on a dense
  kanji page (1925) got 15 of 39 count cells right and modernised characters; Opus got 84/84. The 一/二/三 grouping
  rule exists for these tables. Tell agents to keep old forms (數, 縣, 淸).
  **Sonnet 5.6 (2026-12-25): as good as Opus on clean pages.** Two dense pages of 日本帝國統計年鑑 No. 23 (1904) read by both,
  independently: 1,025 of 1,025 figures the same. Sonnet 5.6 reads that series; worn or faint pages are not yet tested:
  re-read a sample with Opus and compare.
- **Why kanji figures are hard to read** (user, 2026-11-12: record the challenge). In a vertical column the digits of
  one number stack top to bottom, so 一, 二 and 三 become one ladder of horizontal strokes: 三一, 二二, 一三 and 一二一
  all show four strokes and differ only in where the gaps fall, and 一一 / 二 differ only by spacing. Broken or faint
  type drops a stroke (三→二, 二→一), and a lone 一 is easily taken for, or lost in, a rule line, a dash (—), a range
  dash or a ditto. Small tables squeeze two digits into one square (三〇, 二七, ligature forms like 卄/卅), 〇 merges
  with 口/O or a smudge, and 、 is both thousands separator and list separator. Place-value digits (一二〇) and
  十/百-forms (百二十) can be mixed in one book. What helps: Opus; one figure column per crop with its heading, single
  cells looked at enlarged; count strokes and compare each gap with the gap between known digits in the same column;
  write the candidate readings down; the printed total may settle only the 一/二/三 grouping (never other pairs);
  otherwise `[?]`. Expect most remaining errors and `[?]` in these books to be stroke-ladder cells.
- **Horizontal Japanese/Chinese with Arabic figures** (統計年鑑, 統計書, 統計提要): Sonnet is reliable (Opus checks
  99.7–100% agreement); Haiku for light single-page tables. Opus only for very dense small type (1935 county tables).
- **Vertical Chinese with compressed place-value numerals** (二〇、六五五, two digits to a cell; 第一次中國教育年鑑): Sonnet
  left ~50% [?] and misread unflagged figures (independent check 94%); Opus with 4× crops and row/column re-adding
  is usable. Broken Arabic type in the same book: Sonnet 98.7%, Haiku poor (wrong page, failed ratios) — use Opus.
- **English yearbooks** (IA, Google scans): Haiku for most pages; bold faces make 3/8 look alike (hence the 3-vs-8 rule).
  Google scans repeat and omit pages — check printed page sequences on the contact sheets. IA leaf = file no. − 1:
  keep `build/leafmaps/<slug>.json` when the viewer counts differently.
- **Bilingual tables** (Taiwan 1905, 統計提要 1947): keep both languages in titles, headings and row labels
  ("江蘇 Kiangsu"); the English layer still needs `t`/`d` per table.
- **Directories / Who's Who** need their own DIRECTORY missions (Sonnet); mixed into table missions they are skipped or
  half-done.
- **Chronologies**: transcribe everywhere except the Japan Year Books; the llm pipeline once skipped them silently.
- **llm CLI with Sonnet 5.5 on dense spreads** (日本帝國統計年鑑 1930, 2026-11-25): send ONE spread per call with
  `max_tokens` 128000. With 2–3 dense spreads and 64k, 41 of 102 replies failed or were cut mid-JSON (thinking, which
  cannot be disabled, used the budget); `thinking_effort` low made the model shorten tables ("partial transcription",
  "first rows only"). `common.load` silently patches a truncated reply — check replies with a strict `json.loads` and
  grep for "partial"/"first rows" before writing tables.

## Layout traps
- **Sideways pages**: rotate them upright in `full/` and `plan/` before any mission (the 1947 abstract had 98 of 145);
  record rotations in `plan/rot.txt`. Agents told "already rotated" read them without trouble.
- **Landscape ≠ sideways**: most landscape frames are wide tables printed upright. Survey with a ROT column (0/cw/ccw).
- **Wide tables split over two frames** (row labels on the left frame only): one reader for both frames; match rows by
  order and count them. Figures printed half a line below their labels are also matched by order — say so in the notes.
- **Sub-tables** (❶ ❷ …, (甲)(乙)) that each start a frame: surveys mark them as STARTs, so planners cut missions there.
  The owner of the first part must stop at the next sub-table heading; a mission whose first frame begins a sub-table
  writes it as its own file with the same `table_no`, merged at assembly. (表32 in 1935 was edited by two agents at once.)
- **Very long tables** (表230 in 1935, ~290 pages of monthly accounts): one file per printed sub-table (province), each
  month a part — never one giant file. Tables over ~15k cells crash mobile Safari (Radio 1934 table 4): split them.
- **Tables continued elsewhere** ("NNN頁へ續く") must be joined in reading order; column-wise continuations (Nanyō
  統計年鑑) need a column join, not `join_frags.py`.
- **Check the files, not the report**: a mission report said 1935 表68 had places in rows while its neighbour had them
  in columns; the files were in fact consistent. Inspect the JSON before transposing or re-planning anything.
- **Repeated sheets** (one month per page, e.g. 表230): readers split a month differently — one part, or 收入/支出 halves.
  Fix the part scheme in the brief. Fragment missions also write a NEW sub-table (next province) as a fragment:
  regroup all pieces by the heading in each caption, inheriting it on frames without one (`plan/assemble.py`, 1935).
- **家計調査報告 (內閣統計局, 1931–1940; Taiwan 1937)** — household-budget surveys, Arabic figures, 實數/比例 parts: the
  national 第三・四・六表 run over many spreads as column halves and row blocks → fragment missions + one join agent
  (`../_pipeline/kakei_join/`, conservation check); from 1934 第五–第七表 also per city — tell readers that a city block
  whose heading is on their frames is theirs even when the 第N表 title was earlier (1934 廣島市 was orphaned), and that a
  file is named after a frame INSIDE their range (1935: two missions wrote the same p0028_1). Check the plan covers the
  appendix lists (隣接町村, 收入分類 starting on the frame before the last mission). Readers "settle" damaged digits from
  prose or sums and write "moderate confidence" — set those [?] at assembly. The 正誤表 slip explains many non-reconciling
  totals; attach it. The 第六表 heading after 乾物類 is printed 豆腐佃/煮煮物/漬物類 (豆腐佃煮煮物漬物類, checked 1935).
- **Keep join scripts** (user, 2026-11-17): column/row join and cell-conservation scripts go in `../_pipeline/kakei_join/` (generic, taking the book folder as an argument) with any book-specific mapping in `<book>/_work/join/` — never in `crops/`, which `cleanup_book.sh` deletes (the 1931–1939 家計調査 join scripts were lost that way).
- **Joining fragments**: identical row labels do not mean the same part — a new month or sub-table with the same rows
  stays a new part; append columns only when the fragment's label is empty or names the same sub-table. Run
  `validate.py` after every join (a fragment lacking its row-label column heading broke 表209's widths).

- Pages transposed in printing, not binding (建築年鑑 1942: p. 122 carries school rows of p. 140 and vice versa, page
  numbers in sequence): the survey spots it from content; give both owning missions the reading order explicitly.
- Successive editions drop parts (建築年鑑 1942 has no completed-buildings register): check the contents against what
  the user asked for from the earlier editions and say at once what is missing.

- **Numbered sheets across spreads** (民生年鑑 1940: 第一表ノ一 … ノ十一, row labels on the left page only, ~1,300
  figures a spread): one file per printed sheet, each mission 1–4 frames (~4.7 pages); at assembly merge sheets into one
  table per sub-table named from toc.json, one part per sheet (`plan/assemble.py`) — no column unification needed. Match
  the sub-table against the title with the table name stripped (古蹟古物名勝天然紀念物 contains 天然紀念物). Fill the 省 of
  continuation rows from the neighbouring sheet (`plan/fill_sho.py`). Worn 1940s type gave 1.5% [?] with Sonnet.

- **Regular spread books without a survey (國民生活時間調査 1943, 2026-11-19):** before trusting frame = p(k + N//2),
  montage the page-number strip of every frame (crop ~86–93 % of the height of the `plan/` copies, label with the frame
  name, 3 per row) and read the printed numbers: NDL scans can hold a second shot of a spread (俸給・工場編: p0115/p0116
  and p0137/p0138), which shifts every later frame. Tell the mission that owns a duplicate to read the clearer shot once.
  A crop too close to the bottom edge missed the numbers on one volume — check one strip first.

## Missions and agents
- Plan missions from the survey, never fixed leaf counts: group frames into table runs, keep a multi-frame table in one
  mission, cut only very long runs into fragment missions (`tables/frag/<leaf>_0.json`, joined by `join_frags.py`).
- Boundaries still produce duplicates (both neighbours write a piece) and orphans (each leaves it to the other). After
  the missions: check `table_no` coverage against the contents, move duplicates to `tables_dup/`, send one small fix
  mission for orphans.
- Haiku gives up on long multi-frame missions and over-marks clear figures `[?]` when totals do not reconcile; keep it
  to light single-page tables and tell it to write what it reads. Exception: repetitive one-sheet-per-frame accounts
  (~200 figures a frame) went well in 7-frame Haiku missions (1935 表230; spot check 179/180).
- Some readers copy row labels from the previous frame with the same layout instead of re-reading them (1935 表315):
  tell them to read labels on every frame.
- Scale: a 1,312-page abstract (1,035 table pages) planned at ~4–5 frames a mission gave 228 missions, about 10 hours
  of wall time at 5–10 agents, plus a quota pause.
- Opus readers extend the total rule to other digit pairs (1/4, 0/6/9) when type is broken; say "only 一/二/三 and
  3-vs-8" in the prompt itself. Cells settled otherwise were turned back to [?] at assembly (`plan/unsettle.py`, 1934).
- Agents mislabel chapters (e.g. 第七類 for 第十類): normalise every chapter at assembly from the divider frames.
- Agents sometimes write partial readings (`243,8[?]0`), stray characters (`€31號`) or missing decimal points as read —
  normalise at assembly (whole-cell `[?]` plus a note with the partial reading).
- **No `rm` in agents** (user, 2026-11-10): deletes trigger permission prompts. Crops stay in `crops/`; the book's work
  files are cleaned up once when it is finished. Never put `rm` in a chained command.
- Agents may stall for hours after finishing (and a quota pause can stretch a mission to 7 h): if the report and output
  are complete, stop it. Check that fragment files still have `parts` after a final rewrite.
- Give each agent its own script names; one translation agent once ran another session's scratch script.
- Survey agents can each take ~18 contact sheets (144 frames) in 1–3 minutes.

- Fragment missions that stop at "the other mission's half" can strand rows: give the frag the whole run to the end
  of the list, including a continuation at the top of the next table's page (建築年鑑 1942, XIII 2 → p. 137).

- **Codex readers (拓務統計 1931/1938, 2026-12-01).** (1) A Codex mission can stop half-way to wait for an
  authorisation it never gets (e.g. `nice` refused by the sandbox), write "transcription pending" in its report and
  still exit 0: check every Codex report for pending/unfinished wording, and check that every table frame of the
  survey and every sub-part in the contents (toc level 3) has a file — counting table numbers alone missed four
  sub-tables of 1938 table 70. (2) Codex wrote thousands separators as periods in ~5% of figures (1.225.570, 339.357)
  where the scan prints commas: run `_pipeline/takumu/fix_dots.py` (column-wise, leaves real decimals) and check a crop.

## Checking
- Second readings of Arabic-numeral tables almost always confirm the first (League report 1925: ~3,000 cells, one
  difference); non-reconciling totals are usually source misprints. Keep them as printed with a note.
- When a rough scan leaves many `[?]`, one blind Opus re-read of just those cells (values hidden; `plan/make_blind.py`)
  settles about half (1947: 122 of 266). **Abandoned as routine 2026-11-17 (user): too costly for what it fills; only for an AWOL or highly suspicious reader, never for scan quality.**
- Opus review of Haiku/Sonnet samples (2026-11-04): 99.92% of figures right (統計提要 1935 spot check 2026-11-10: 1648/1649); the errors are labels (modernised or
  truncated kanji, a vertical range dash read as 一) and over-cautious `[?]`.

## English layer
- Translation agents tend to script generic descriptions from the titles alone (done in three tool calls). Tell them
  to read each table's column headings and row labels, and sample a few entries per batch before building.

## Contents (toc.json)
- Transcribe the printed contents FIRST, with every listed section, before the missions; place unpaged entries from
  survey/mission headings, never a separate re-read of the book (one such pass cost a week's quota).
- Sonnet guesses smudged page numbers and calls its own misreads "misprints": re-read every uncertain or out-of-sequence
  entry from a tight crop. Contents pages can carry their own page numbers (-1-, -2-): exclude them from the page→leaf
  map or they collide with body pages.

## Publishing
- Branch with `--no-track` and push `refs/heads/<branch>:refs/heads/main` explicitly: a tracking branch once pushed
  straight to `main`.
- Population finder: new places need aliases; check new aliases against the gazetteer (an agent made a duplicate
  "British North Borneo"); a spec fix can make an older `place_moves.json` entry redundant ("matched nothing").
- County-level population tables bring hundreds of unknown places (the gazetteer has no Chinese counties: ~530 from
  1935). Run several alias agents on slices, each writing a proposal file (never `aliases.json` itself); merge them
  and check for duplicate ids and missing parents. A city is not the county of the same name.
- `cp`/`mv` are interactive aliases and unmatched globs abort commands: use `\cp -f`, `\mv -f`, `>|`, `>>|` (noclobber).
- **Regular spread books with a full contents** (朝鮮防疫統計 1939: frame = 8 + page/2 throughout): the contact-sheet
  survey can be skipped — plan missions from toc.json page numbers, confirm the mapping on a few frames (first table,
  colophon) and write a synthetic `plan/survey.json` for toc_leaves.py. Sonnet still normalises '1.376'→'1,376' and
  modernises 齡/查/清 even when told not to: restore from notes and normalise at assembly.
- **Misbound scans (乱丁 in the NDL record)**: survey every frame for printed page numbers before trusting a
  frame = k + page/2 rule (建築年鑑 1938: one missing leaf shifted the offset at p. 76, pp. 274–291 bound among the ads).
  Give out-of-order missions the reading order explicitly; keep a page→frame function (`plan/leafmap.py`) for toc.json.
- **Long registers** (建築年鑑 1938 竣功建築物, ~740 rows, 11 columns): split by frames into fragment missions with a fixed
  group column (府縣) inherited across frames; readers name columns differently (起工 / 起工 — 年月), so join with one
  column list and record the printed variants in the notes. Bullet marks (・ vs •) need normalising.
- **Two missions on one frame** (建築年鑑 1940): when a frame holds the end of one mission's run and the start of
  another's (left/right halves), both write `tables/<frame>_1.json` — two clashes and one overwrite in one book. Give
  the second mission an explicit file number in its prompt, and MISSION.md now says to check before writing.
- **A second edition with the same layout** (朝鮮防疫統計 1938 after 1939: same 76 tables, same page numbers): copy the
  first edition's tooling, survey.json and brief; read only the new contents to confirm; launch missions as frames
  download (`plan/ready.py`, `plan/slots.py`); derive the English layer and Similar-tables families by table number and
  shift the years — no translation or matching agents needed. Publication data is in the colophon at the very back.
- **Two missions sharing a frame** (住宅問題 1942: a left half and a right half of p0009 given to different missions): both wrote `tables/p0009_1.json` and one table was lost. When a frame is split between missions, give each an explicit file number in its prompt.
- **Matrices over several spreads** (大東亞交易基本統計表 1943 第二部/第三部: partner-country matrices printed as row blocks × column groups over 1–8 spreads): one file per spread from 2-frame missions (`PART2.md`), merged at assembly into one table per commodity with one part per spread (`plan/assemble.py`) — no fragments, no column joins. Check the contents' page numbers against the printed ones per part (第四部 ran 2 pages off).
- **Municipal reports with accounts and budgets** (Shanghai Municipal Council 1934/1936): the financial statements and budget
  run as one statement over 30–40 pages. Split them into 3-frame `fin` missions that write ONE TABLE PER SUB-HEAD
  (`plan/prompt.py` kind `fin`); fix the column names in the brief (Estimated/Actual — items/total; budget items/sub-total/total)
  or every mission names them differently. Orphans happen at frame boundaries — a lower sub-head under a parent begun earlier,
  or fee lines continuing at the top of a frame — so say "a lower sub-head printed on your frame is yours" and check each
  report's "left for the previous mission" line against the previous mission's files. Tell missions that one-item-per-line
  lists without figures (committees, recipients, vehicles, dated calls) are tables, or Haiku files them as prose.
  Fold-outs are often shot twice (two frames of one page) and some frames are show-through ghosts of the facing page.
- **Table file names must end `_<digits>.json`** (build_site.py sorts by it): explicit names like `p0005_R1.json` or
  `p0009_T.json` in page-range missions broke the build (高等女學校諸調査 1937) — renumber at assembly or name them `_1`, `_2` ….
- **Missing decimal points** (worn type prints a gap): readers wrote `33 6`, `336` or `33.6`. Tell them to keep the gap
  (`33 6`) and normalise at assembly when every figure in the table has the same number of decimals (身體檢査統計 1934,
  `plan/normdec.py`).
- **Blind re-reads of compressed kanji** (京都市 朝鮮出身者調査 1937: school-district table, 2–3 digits squeezed into a
  ~30 px square, 314 of ~1,600 cells [?] after the first Opus reading): a blind Opus re-read gave readings for ~95%, but
  the readers listed ~90 of them as "less than sure" with an alternative digit in their notes. Merge only the readings not
  named in the notes (`plan/merge_blind.py` reads the keys from `blind/notes_*.md`); the rest stay [?] with the candidates.
  Let the FINISH reader flag doubtful cells already filled, and send those to the blind readers too (both disagreed).
  (Blind re-reads were abandoned entirely on 2026-11-17 by the user; kept here as history.)
- **Shared scratchpads are dangerous** (2026-11-12): a survey agent's helper `mk.py` left in the session scratchpad was
  run later by contents agents of OTHER books; it writes `plan/survey/a.md` relative to the working dir and overwrote
  慶州郡's survey with 日本勞働年鑑's. Every brief must say: write and run helper scripts only in the book's own
  `crops/<mission>/` folder, never in a scratchpad or /tmp, and never run a script you did not write.
- **Fold-outs photographed as a grid of overlapping tiles** (活動寫眞フイルム檢閱年報 1938, 第二表: 3 bands × 4 strips, 110 rows × 70 cols): one Sonnet mission per COLUMN strip (all bands), each writing tables/frag/M_sK.json with the full row label + a row_no column; join by row_no and merge columns seen in two strips cell by cell (1,207/1,210 agreed). Check the joined header against the scan: a column pair at a strip boundary (教化 — 教育) was skipped by both neighbours and needed a fix strip; lower bands may be shifted so a strip's right-edge columns are cut off there — the fix strip reads them from the next tile.
- **Official prose overviews with in-text kanji tables** (臺灣社會敎育概要 1935/1937): sweep every body frame (plan/make_plan.py
  in the book folders: table frames ≤ 3 per mission, prose ≤ 6). Say up front that the 役員 lists inside association rules
  (會則, 規約) and numbered lists of measures are not tables — readers transcribed both until told. The contents' page numbers
  are stacked kanji in tiny type (三/四/五 and 六/八 confused): correct them from the headings in the mission reports, not by
  a re-read. Small-type tables in these NDL scans can be too blurred to read (1935: 543 of 550 [?] in six tables) — publish
  with [?]; the finder skips figures printed as "N餘" (approximate).
- **Police-station row labels** (警視廳統計書 1937/1938, ~80 署 rows per table in heavy, blurred type): readers misread or
  filled names from the "usual order" (富岡 for 言問, 湯島 for 象潟). Normalise at assembly against the book's own station
  list by position (`plan/fix_stations.py`), but only replace labels that are NOT another valid station name: the
  printed order really differs between tables (1938 第一三〇表 砂町 before 龜戶; 1937 第一四五表 王子·赤羽·練馬), and a
  forced order there mislabels whole rows. Check any reorder on the scan before applying it.
- **Finder spec files collide within a day** (2026-11-19): `status.py --batches` always writes its batch as
  `work/batches/pending-<date>/b01.txt`, but `specs/pending-<date>/` may already hold `b01.json` … from an earlier run
  that day. A spec agent told to write `b01.json` overwrote 16 specs of another book. Always give the spec agent the next
  FREE `bNN.json` (list the folder first).
- **Blocked commands reported as done** (2026-12-24): the shell hook blocks a whole command that contains bare `sed`/`grep`/`cp`/`mv`.
  Two mission agents of 日本帝國統計年鑑 1932 put `grep` behind the script that writes the table, re-ran only the rest, and reported
  tables 11 and 222 as written. Found by counting table numbers against the contents. `build/example/MISSION.md` (points 5, 6)
  and `_pipeline/tokei/validate.py` (files a report names but that are missing) now guard against it; always compare the table
  numbers with the contents before anything else, and add up joined tables: nine rows at a page foot were left out of table 140.
- **Place names that never match** (2026-12-24): `finderlib.resolve` looks a label up after NFKC, so a key in `aliases.json` with
  full-width brackets (`品川町（東京府）`) is dead: write `品川町(東京府)`. 130 such keys of the 1931/1932 yearbooks were converted. After
  adding names, call `finderlib.resolve(label, "town", "Japan")` on a few, and check that same-named towns land in their own
  prefecture (長崎町, 高田町, 平塚町 near Tokyo had gone to Nagasaki, Takada and Hiratsuka cities).
