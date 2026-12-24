# Your mission

You have ONE small mission: the page(s) named in your prompt, nothing else. Read `BRIEF.md` (rules, JSON
format, report and the checklist before you stop) first; this file only narrows your scope.

1. **You own** every table / chronology / directory list whose first line is printed on one of your pages.
   Write each one completely, reading ahead into later pages as far as needed.
2. **You do not own** a continuation at the top of your first page (a table begun earlier). Leave it and
   say so in your report. **Exception 1: your prompt tells you to write those rows as a FRAGMENT file
   (`tables/frag/…`) — then they are yours and nobody else reads them; the prompt takes precedence over this rule.**
   Exception 2: a file your prompt tells you to "finish" — load it, append the
   missing rows/parts, keep everything already there, update `images` and `printed_pages`.
3. If a file for one of your pages already exists and you were not told to finish it, check it against
   the image and only add what is missing; say so in its notes.
4. Your report is `reports/<your mission id>.md`; name crops `crops/<mission id>_*` and keep helper scripts in
   `crops/<mission id>/`.
5. **Read the result of every command.** A hook on this machine blocks a WHOLE command that contains bare `sed`, `grep`, `cp`
   or `mv` ("PreToolUse:Bash hook error"): nothing in it has run, not even the part that writes your table. Use `gsed`,
   `ggrep`, `/bin/cp -f`, and send the blocked command again in full. A correction you mention in a note must be in the cell too.
6. **Last step before you hand back:** `python3 validate.py; ls -l tables/pNNNN_*` for each of your pages. Every table in your
   report must be in that list; `validate.py` also names files that a report mentions but that do not exist.
