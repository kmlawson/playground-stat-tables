# Later tasks

Tasks agreed with the user but not yet done. Remove an entry once it is done.

---

## DONE 2026-12-02: git database moved off Oma

The repository's `.git` was copied (rsync) from the old main clone on Oma to the bare repository
`~/shell/projects/yearbooks/stat-tables-site.git` (`core.bare = true`); `git worktree repair` pointed the three
worktrees (japanyearbooks, chinahandbook1950, fareast) at it; `fsck` clean. The Oma copy was renamed
`.git.moved-to-local-2026-12-02` (kept as a backup until the user says to delete it); the old Oma folder is no longer a
git checkout. Earlier the same day the history before 2026-11-17 was squashed (3.3 GB → 0.6 GB; full old history in
`/Volumes/Oma/stat-tables-site-git-backup-2026-12-02.bundle`).
