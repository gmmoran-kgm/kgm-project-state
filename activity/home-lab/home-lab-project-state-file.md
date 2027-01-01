---
project: Home Lab
effort: Home lab project state file
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Home lab project state file

Filling in `home-lab.md`, this project's file in `kgm-project-state`, from a stub
to a complete record in the seven fixed sections.  The format is in `AGENTS.md`
and the task is described in `KICKOFF.md`.

## 2026-12-31, activity file audit and backfill

Work ran 28 and 29 December 2026 in one chat, "Home lab project state file".
This section was written on 31 December 2026, from the repository's own history
and from `claude/HomeLab_ChangeLog.md`, after an audit found the effort had no
activity file.  The equivalent work in the AI Stuff and Aevit projects was
recorded in an activity file at the time; this one was not.

**Done.**

- Followed `KICKOFF.md` from the one-line kickoff message: attached the folder,
  requested file deletion permission, read `KICKOFF.md`, `AGENTS.md`, and
  `ai-stuff.md` as the worked example, then asked which of the two defined tasks
  applied rather than guessing.  Garrett chose to fill in `home-lab.md`.
- Wrote all seven sections of `home-lab.md`, replaced the stub front matter
  description, keywords, and repositories list, and dated every section.
- Ran the index generator and its check, then committed `home-lab.md` and
  `INDEX.md` together as commit `4f7b100`, "Fill in the Home Lab project file and
  regenerate the index", without pushing.
- Corrected the work when Garrett asked whether the file was complete and said
  that exceeding 200 lines was acceptable.  Claude had read only four of the
  eight source documents and its commit message overstated its sources.  It read
  the remaining four, being the mail automation document, the change log, the
  local AI decision record, and the three-dimensional printing snapshot, expanded
  the file to 381 lines, and committed again as `f7923be`, "Expand the Home Lab
  project file and regenerate the index", with the correction recorded in the
  message.
- Confirmed by fetch that both commits reached `origin/main` after Garrett
  pushed.
- Raised three findings and left them with Garrett: a discrepancy between
  `claude/HomeLab_NewspaperViewer.md` and the AI Stuff activity file over the
  date of the Gazette rename, a stale item about the cleanup failure alert in
  section 4 of `claude/HomeLab_EmailAutomation.md`, and the absence of any change
  log entry for this work.

**Tried and not kept.**

- Claiming more sources than were read.  The first commit message named source
  documents that had not been opened.  Claude stated the error plainly and the
  second commit message carries the correction.  The lesson recorded is to check
  `git status` before staging, because the index generator reads every project
  file and can leave another project's file modified in the working tree.

**Where it stands.**

- `home-lab.md` is complete and pushed.  Its Current state and Decisions sections
  were later moved to 31 December by the newspaper viewer closeout, recorded in
  `home-lab-state-to-do-review.md`.
- The file is 381 lines, past the 200-line review trigger in `AGENTS.md`.  That
  trigger is a read trigger rather than a cap, and the file has not yet been read
  for logged progress.
- The freshness check cannot run from a chat session holding this folder alone,
  and reports every repository path as not found.  That is correct behavior
  rather than a fault.
- Of the three findings left with Garrett, no record shows any of them closed.
