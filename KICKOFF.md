# Filling in your project's state file

Read this before writing anything in this repository.  `AGENTS.md` holds the rules
and the exact file format; this document explains what the repository is for, what
your project is being asked to do, and how to finish.

## 1.  What this repository is

Claude projects are isolated.  A chat in one project cannot message a chat in
another, and nothing is shared between projects.  Until now, information moved only
by Garrett copying a summary out of one chat and pasting it into another.

This repository is the shared record that removes that copying.  It holds one
curated file per Claude project, saying what that project is, where it stands, what
has been decided, and what is open.  Any project can read any other project's file.
Claude Code can read all of them by path.

It holds state.  It holds no rules.  Rules live in `kgm-agent-rules`, whose own
ground rules forbid it from holding state, because a rule file is read at session
start and treated as authoritative while state goes stale.  That separation is
deliberate and is not to be collapsed.

## 2.  How it works

- **One file per project**, named for the project: `hover-energy.md`,
  `home-lab.md`, `aevit.md`, `northern-lights.md`, `3d-printing.md`,
  `ai-stuff.md`.
- **Seven fixed sections**, byte-identical in every file, each carrying its own
  date.  A whole-file date hides which parts are current.
- **`INDEX.md` is generated** from the project files by `tools/make_index.py`.  It
  is never edited by hand.
- **`GLOSSARY.md`** defines the terms that cross projects.  A term used in only one
  project stays in that project's file.
- **`activity/`** holds one file per work effort, which is a different thing from a
  project file: short-lived, many writers, no curation.
- **Updated at milestones**, or when Garrett asks.  Not continuously, and not at
  the end of every session.

## 3.  What you may read, and what you may write

**Read:** every file in this repository.  That is the point of it.

**Write:** your own project's file, and activity files for your own efforts.
Nothing else, ever.  This rule is absolute.  Where another project's file is wrong,
report it and leave it alone; the owning project makes the change.

Nothing enforces this mechanically, because nothing in a session identifies which
Claude project it belongs to.  Two things hold it instead:

- A session that is not the owning project attaches this folder **read only**.
  Folder access carries a read-only mode, which makes a reading session unable to
  write rather than merely instructed not to.
- Git history records every write.  A wrong write is visible and reversible, but
  only after the fact.

A Claude Code session belongs to no project, so it never writes here at all.

## 4.  What was built on 28 December 2026

In one chat in the AI Stuff project:

- This repository was created, with its ground rules, the shared glossary, the
  index generator, and the freshness check.
- `ai-stuff.md` was written in full from that project's own documents and memory.
- The five other project files were created as stubs, under a one-time exception,
  because the rule in section 3 cannot be satisfied before the repository exists.
- `standing-instructions.md` in `kgm-agent-rules` gained a Project state section
  pointing here, so a Claude Code session in any repository knows this exists.  No
  rule file imports a state file with `@`; that would put state into the
  instruction set read at session start.

`ai-stuff.md` is the worked example.  Read it before writing yours.

## 5.  What your project is being asked to do

Your project's file is a stub: correct front matter, the seven headings, and a line
in each section saying nothing is recorded.  Fill it in.

Work from your project's own documents, its memory, and its repositories.  Do not
invent content, and do not guess at a decision Garrett has not stated.  Ask him.

1. Attach `C:\github\kgm-project-state` in the Claude desktop app, writable.
   Attach nothing else: connecting `C:\github` would give this session every
   repository on the machine, several of which are covered by non-disclosure
   agreements.
2. Request file deletion permission for that folder.  Git deletes its own
   `index.lock` on every commit, and without deletion permission a commit leaves a
   stale lock that makes every later git command fail with "File exists."
3. Read `AGENTS.md`.  It carries the exact format, which is not repeated here.
4. Read `ai-stuff.md` as the worked example.
5. Fill in the seven sections of your project's file.
6. Replace the front matter `description`, which currently says "Stub, awaiting the
   X project."  It is used verbatim in `INDEX.md`.  Correct the `keywords` and the
   `repositories` list at the same time.
7. Set every section's `Updated:` line to the date you wrote it.
8. Run the checks in section 6 below.
9. Commit your project file and `INDEX.md` together, naming both files.  Never
   `git add -A`.
10. Tell Garrett it is ready.  He pushes; this repository never pushes from a
    session.

## 6.  Before you commit

Two checks.  The first is mandatory and always possible.

    python tools/make_index.py

That regenerates `INDEX.md` from the project files.  Committing a project file
without its regenerated index leaves `INDEX.md` stating a date no section carries.
To confirm without writing:

    python tools/make_index.py --check

## 7.  The freshness check

    python tools/check_freshness.py

For each project file it reads the `repositories` list in the front matter and the
newest `Updated:` date in the sections, then reports each repository's most recent
commit and how many commits were made after that date.  It is a report, never a
gate: it always exits zero, and it never blocks a commit.

What it is for: a project file that says one thing while its repositories have
moved on twenty commits is probably behind.  The check cannot tell you whether a
file is true, only whether the work has moved since the file was written.

**It will not run from your session.**  Your session has only
`C:\github\kgm-project-state` attached, by the rule in section 5, so the
repositories it needs to read are out of reach.  Every path will report as "path
not found from here."  That is correct behavior, not a fault.

So run it anyway, as the last step, and report the result:

- If it reports commit counts, read them and say whether anything looks stale.
- If it reports every path as not found, say so plainly in your closing message to
  Garrett, and give him this to run himself:

      cd C:\github\kgm-project-state

      python tools\check_freshness.py

A project with no repositories has nothing to check, and the section dates are the
only signal.  The check says so rather than staying silent.

## 8.  When you are unsure

Explicit beats implied.  "No decision has been made on X" is information; silence
is not.  A section with nothing in it says "Nothing recorded," and that is a
perfectly good answer.

Never record a suggestion of yours as Garrett's decision.  Leave a decision entry
open until he states the choice.
