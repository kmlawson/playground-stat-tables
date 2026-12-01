#!/bin/bash
# run1.sh <key>: one research note via Codex (gpt-6.2-sol, high, live web search; user 2026-12-01)
cd "$(dirname "$0")/.." || exit 1
k=$1; [ -s $k.md ] && exit 0
taskpolicy -b codex --search exec -m gpt-6.2-sol -c model_reasoning_effort="high" -s read-only --skip-git-repo-check -o $k.md.tmp - < jobs/$k.prompt >| jobs/$k.log 2>&1
rc=$?
if [ -s $k.md.tmp ]; then \mv -f $k.md.tmp $k.md; echo "$k ok $(date +%H:%M)" >> jobs/done.txt
elif grep -qiE 'usage limit|rate limit reached|quota' jobs/$k.log; then echo "$k quota-out $(date +%H:%M)" >> jobs/done.txt
else echo "$k fail rc=$rc $(date +%H:%M)" >> jobs/done.txt; fi
