# Working in kgm-project-state

Read this before writing anything in this repository.  `AGENTS.md` holds the rules
and the exact file format; this document explains what the repository is for, what
you are being asked to do, and how to finish.

**Which task is this?**  If you were asked to fill in this project's state file,
read down to "What you may read, and what you may write", then work through "What
your project is being asked to do".  If you were asked to work on a named effort,
read "Project files and activity files" here, then "Activity files" in `AGENTS.md`,
which carries the format and the reading rule, then "The two messages" at the end.
If you were told neither, ask which it is before writing anything.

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

## 3.  Project files and activity files

Two different artifacts with opposite properties.  Both live here, and confusing
them is the easiest mistake to make.

| | Project file | Activity file |
|---|---|---|
| Answers | Where this project stands | What is being worked on right now |
| Updated | At milestones, or when Garrett asks | At the end of a session |
| Writers | Few | Every chat in that effort |
| Lifetime | Long | Grows; nothing is deleted |
| Curation | Reviewed, with a review trigger at 200 lines | None |
| Path | `<project>.md` at the root | `activity/<project-slug>/<effort-slug>.md` |

A project file answers "what would another project need to know."  An activity file
answers "what happened in this chat."  A dated progress entry never belongs in a
project file, and a durable decision never belongs only in an activity file.

When to use which:

- **Starting a new effort.**  Name the effort, derive its slug by the rule in
  `AGENTS.md`, and create the activity file.  Where that slug already exists, open
  that file rather than creating a second one.
- **Picking up an effort in a fresh chat.**  This is the main use, because a fresh
  chat is started for each work session.  Read the effort's activity file by the rule
  in `AGENTS.md` under "Reading an activity file".  The newest section is the most
  recent writing, which is not always the most recent state, and rejected approaches
  are recorded per section rather than cumulatively, so that rule is what says when to
  read further and how far.
- **Ending a chat.**  Add a section to the activity file: what was done, what was
  tried and not kept, and where it stands.  Newest first.  Never edit another
  chat's section.
- **Reaching a milestone.**  That is when the project file changes, and not before.
  `AGENTS.md` lists the six milestones under "When a project file is updated"; the
  one most often missed is that finishing a work effort is itself a milestone.  A
  chat that moves a project without updating the project file ends by producing the
  delta in the project file's own section format, a few lines, ready to apply.

`activity/ai-stuff/escalation-protocol-cross-project-sharing.md` is the worked
example.

## 4.  What you may read, and what you may write

**Read:** every file in this repository.  That is the point of it.

**Write:** your own project's file, and activity files for your own efforts.
Nothing else, ever.  This rule is absolute.  Where another project's file is wrong,
report it and leave it alone; the owning project makes the change.

The one exception is `GLOSSARY.md`, which the AI Stuff project owns and writes.  Any
other project that meets a term used beyond its own scope records it in its own
"Terms used only in this project" section and flags it for promotion in its closing
message, rather than adding it to the glossary.  That message gives the term and a
one-line definition in a block Garrett can paste into an AI Stuff chat, because
nothing else crosses the project boundary.

The repository's own governing files work the same way.  `AGENTS.md`,
`KICKOFF.md`, `CLAUDE.md`, and everything under `tools/` are written only by the
AI Stuff project, because they are the shared architecture of this repository
rather than any project's own work.  A project that finds one of them wrong
reports the finding in its closing message and leaves the file alone.

Nothing enforces this mechanically, because nothing in a session identifies which
Claude project it belongs to.  Two things hold it instead:

- A session that is not the owning project attaches this folder **read only**.
  Folder access carries a read-only mode, which makes a reading session unable to
  write rather than merely instructed not to.
- Git history records every write.  A wrong write is visible and reversible, but
  only after the fact.

A Claude Code session belongs to no project, so it never writes here at all.

### Working with the whole of C:\github mounted

Some sessions attach `C:\github` rather than this folder alone, because the project
they belong to also works in repositories there.  That is open to a project that
owns repositories under `C:\github`, and it changes four things.

- **The read-only protection is unavailable.**  A read-only mount of the whole tree
  would block the session from its own repositories, so the mount is writable and
  every project file here is writable with it.  Discipline and git history are all
  that remain.  The writing rule above does not relax.
- **Deletion permission covers everything under `C:\github`**, not this repository
  alone.  Anything committed is recoverable; anything untracked is not.
- **More than one repository is in reach.**  Confirm which one you are in before
  staging or committing.
- **The freshness check reports on everything.**  It falls back to finding each
  repository by its own name beside this one, so a full mount resolves all of them.
  A session with only this folder mounted resolves none, which is correct rather
  than broken.

## 5.  What was built on 28 December 2026

In one chat in the AI Stuff project:

- This repository was created, with its ground rules, the shared glossary, the
  index generator, and the freshness check.
- `ai-stuff.md` was written in full from that project's own documents and memory.
- The five other project files were created as stubs, under a one-time exception,
  because the read-and-write rule cannot be satisfied before the repository exists.
- `standing-instructions.md` in `kgm-agent-rules` gained a Project state section
  pointing here, so a Claude Code session in any repository knows this exists.  No
  rule file imports a state file with `@`; that would put state into the
  instruction set read at session start.

`ai-stuff.md` is the worked example.  Read it before writing yours.

## 6.  What your project is being asked to do

Your project's file is a stub: correct front matter, the seven headings, and a line
in each section saying nothing is recorded.  Fill it in.

Work from your project's own documents, its memory, and its repositories.  Do not
invent content, and do not guess at a decision Garrett has not stated.  Ask him.

1. Attach the folder this session needs, in the Claude desktop app, writable.
   The default is `C:\github\kgm-project-state` alone.  Attach the whole of
   `C:\github` only when this session also works in repositories that this project
   owns, and never from a project that owns no repository there: a full mount
   gives the session every repository on the machine, several of which are covered
   by non-disclosure agreements.  Where the whole tree is mounted, read "Working
   with the whole of C:\github mounted" before committing.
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
8. Run the checks under "Before you commit".
9. Commit your project file and `INDEX.md` together, naming both files.  Never
   `git add -A`.
10. Tell Garrett it is ready.  He pushes; this repository never pushes from a
    session.

## 7.  Before you commit

Two checks.  The first is mandatory and always possible.

    python tools/make_index.py

That regenerates `INDEX.md` from the project files.  Committing a project file
without its regenerated index leaves `INDEX.md` stating a date no section carries.
To confirm without writing:

    python tools/make_index.py --check

## 8.  The freshness check

    python tools/check_freshness.py

For each project file it reads the `repositories` list in the front matter and the
newest `Updated:` date in the sections, then reports each repository's most recent
commit and how many commits were made after that date.  It is a report, never a
gate: it always exits zero, and it never blocks a commit.

What it is for: a project file that says one thing while its repositories have
moved on twenty commits is probably behind.  The check cannot tell you whether a
file is true, only whether the work has moved since the file was written.

**What it can see depends on what is mounted.**  Each repository is looked for at
the recorded `C:\github\...` path first.  A chat session reaches those folders at a
different spelling, so the recorded path never resolves there, and the check then
looks for the repository by its own name beside this one.  A repository that is
mounted is found that way, and the path actually used is printed.  One that is not
mounted reports "path not found from here."  From Claude Code or PowerShell the
recorded path resolves directly and every repository is reported.

Run it as the last step regardless, and report the result:

- If it reports commit counts, read them and say whether anything looks stale.
- If it reports every path as not found, say so plainly in your closing message to
  Garrett, and give him this to run himself:

      cd C:\github\kgm-project-state

      python tools\check_freshness.py

A project with no repositories has nothing to check, and the section dates are the
only signal.  The check says so rather than staying silent.

## 9.  When you are unsure

Explicit beats implied.  "No decision has been made on X" is information; silence
is not.  A section with nothing in it says "Nothing recorded," and that is a
perfectly good answer.

Never record a suggestion of yours as Garrett's decision.  Leave a decision entry
open until he states the choice.

## 10.  The two messages

Copy whichever one applies into the chat that will do the work.  They live here so
that they cannot drift from the file they point at.

**To fill in a project's state file:**

    Attach C:\github\kgm-project-state to this chat, writable, and request file
    deletion permission for that folder.  Then read KICKOFF.md in it, and follow
    it to fill in this project's state file.

**To create or continue an activity file:**

    Attach C:\github\kgm-project-state to this chat, writable, and request file
    deletion permission for that folder.  Read KICKOFF.md in it.

    This chat's work effort is "<effort name>".  Look in activity/<project-slug>/
    for a file matching that effort.  If one exists, read it by the rule in
    AGENTS.md under "Reading an activity file", and continue from there.  If none
    exists, create one by the rule in AGENTS.md.

    At the end of this chat, add this chat's own section to that file.

**One sentence that covers both**, for when neither of the above is to hand:

    Attach C:\github\kgm-project-state, request file deletion permission for it,
    read KICKOFF.md, and follow it.

That is sufficient, because this file says what to do in either case.  Name the
effort if you have one in mind; otherwise the chat asks.

Where the session also needs repositories this project owns, substitute "Attach
C:\github" for "Attach C:\github\kgm-project-state" in any of the above, and read
"Working with the whole of C:\github mounted" first.
