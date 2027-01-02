# kgm-project-state

The current state of each Claude project, one file per project, plus the glossary
of terms that cross projects.  This repository holds state.  It holds no rules.

Rules live in `kgm-agent-rules` and in each repository's own `AGENTS.md`.  That
separation is the reason this repository exists.  A rule file is read at session
start and treated as authoritative, so state placed in one continues to be obeyed
after it has gone stale.  A state file is read deliberately, when the work turns
on where a project stands.

## Ground rules

- **A project file is read by any project and written only by the project it
  describes.**  This is absolute.  A session working in one project does not write
  another project's file for any reason, including a correction it is certain of.
  Where another project's file is wrong, the finding is reported and the owning
  project makes the change.
- **`GLOSSARY.md` is written only by the AI Stuff project.**  It is not any
  project's own file, so the rule above would otherwise forbid every session from
  maintaining it, which is how ten cross-project terms came to sit outside it.  A
  project that meets a term used beyond its own scope records it in its own "Terms
  used only in this project" section, which it is already allowed to write, and
  flags it for promotion in its closing message, giving the term and a one-line
  definition in a block Garrett can paste into an AI Stuff chat, since nothing else
  crosses the project boundary.  The AI Stuff project moves it into
  `GLOSSARY.md` and removes it from the project file, so that the term has one home.
- **This repository's own governing files are written only by the AI Stuff
  project.**  `AGENTS.md`, `KICKOFF.md`, `CLAUDE.md`, and everything under
  `tools/` are the shared architecture of this repository rather than any
  project's own work, so the project-file rule above would otherwise leave them
  unowned.  `GLOSSARY.md` is covered by the rule directly above.  A project that
  finds one of these files wrong reports the finding in its closing message and
  leaves the file alone, exactly as it would for another project's state file.
  The AI Stuff project makes the change.
- A project file points at a repository rather than summarizing its `AGENTS.md`.
  A summary is a second copy of content that changes.
- Project files are updated at the milestones listed under "When a project file is
  updated", or whenever Garrett says so.  Not continuously, and not at the end of
  every session.
- Two hundred lines in a project file is a review trigger, not a cap.  Crossing it
  means reading the file for logged progress.  It does not mean deleting something
  that is still true.  The test applied to every line is whether another project
  would need to know it.
- Dated progress entries do not belong in a project file.  They belong in an
  activity file, or nowhere.
- `INDEX.md` is generated.  It is never edited by hand.
- **Every date written here is UTC.**  Section dates, activity file section dates,
  and the `updated:` front matter all use it, so that they compare directly against
  git commit dates and against `tools/check_freshness.py`, which reports UTC.  A
  session working in Mountain time therefore writes the next day's date after
  5 pm, which is accepted.  A date records which content is current, not what hour
  the work happened.

## How the writing rule is held

Text alone does not hold a rule that must hold absolutely.  Three things back the
rule above, and only the first is mechanical.

- A session that is not the owning project attaches this folder read only.  Folder
  access carries a read-only mode, so a reading session is made unable to write
  rather than merely instructed not to.  The mode is chosen when the folder is
  attached, and it is the strongest control available here.
- One commit touches one project's files.  Staging two projects together buries a
  cross-project write inside a mixed commit, where history no longer shows it
  plainly.
- Git history records every write with its author and date.  No script can do
  better: nothing in a shell identifies which Claude project a session belongs to,
  so a correct writer cannot be told from an incorrect one before the fact.  Two
  sessions writing one file overwrite rather than conflict, because both write the
  same folder on one disk.  History is what catches that afterward.

## What belongs here, and what belongs in project memory

| Content | Where |
|---|---|
| Purpose of a project | State file |
| Where the work stands, and what is open | State file |
| Decisions and their dates | State file |
| Repository paths, SharePoint paths, which artifact is the document of truth | State file |
| Terms, whether shared or local to one project | State file |
| How Garrett wants Claude to behave in a project | Project memory |
| Garrett's role, and the project roster | Project memory |
| Scope boundaries between projects | Project memory |

The test: if Claude Code would get the work wrong without it, it belongs in a
state file.  If only a chat in one project needs it, and it describes how to work
rather than what the work is, it belongs in project memory.

One home per fact.  Where project memory holds work state, the fact moves here and
memory keeps at most a line saying where it went.

## The project file format

Front matter carries five fields and no date:

    ---
    project: Hover Energy
    aliases: [Hover, HE4.5 program]
    keywords: [VAWT, MMS, microgrid, BESS, AEP]
    description: One sentence, used verbatim as the INDEX.md line.
    repositories:
      - C:\github\hover-vawt-aero
    ---

`repositories` is the only machine-readable list of paths, and the only one
`tools/check_freshness.py` reads.  A project with no repository carries an empty
list.

Seven sections follow, byte-identical in every project file, in this order:

    ## Purpose
    ## Current state
    ## Decisions made and their dates
    ## Open questions
    ## Where the work lives
    ## What other projects need to know about this one
    ## Terms used only in this project

The first line of every section is its own date, written exactly:

    Updated: 2026-12-28

A whole-file date hides which parts are current, which is why the front matter
carries none.  `tools/make_index.py` computes the newest section date from the
sections themselves.

"Where the work lives" carries what a path list cannot: SharePoint folders, which
artifact is the document of truth, where results go, and the explicit statement
that a project has no repository.

One fact per line.  Explicit beats implied: "no decision has been made on X" is
information, and silence is not.

### When a project file is updated

Any of these is a milestone.  The first five arise from the work itself.  The sixth
needs no other reason.

1. A decision is made that another project would need to know.
2. An open question closes, or a new one opens.
3. The `repositories` list changes: a repository is created, retired, or moves from
   one project to another.
4. The project's purpose or scope changes.
5. A work effort finishes.  Whatever is durable in that effort's activity file is
   lifted into the project file, and the activity file stays as the record of how
   it happened.
6. Garrett says so, at any point and for any reason.

An update is almost never a rewrite.  Change the lines that changed, move that
section's `Updated:` line, and regenerate the index.  That is why the date sits on
each section rather than on the file.

## Activity files

An activity file records what is being worked on now.  It is a different artifact
from a project file and has the opposite properties: many writers, no curation,
and a record that grows rather than being revised.

One file per work effort, never one per chat, because a fresh chat is started for
each work session and one effort spans many chats.

    activity/<project-slug>/<effort-slug>.md

    ---
    project: AI Stuff
    effort: <Effort name>
    chats: [<what this chat contributed>]
    updated: 2026-12-28
    ---

The slug rule, which every session derives the same way: lower case, hyphens for
spaces, letters digits and hyphens only, no date, no version, no chat title, three
to five words.  A conjunction or article may be dropped or kept,
whichever reads better, so that "Consulting board and sweep ownership" may give
either `consulting-board-sweep-ownership` or `consulting-board-and-sweep-ownership`.
Nothing else may be dropped, abbreviated, or expanded: an effort name and its slug
carry the same substantive words.  Otherwise a session deriving one from the other
lands on a name that does not exist and creates a second file for an effort that
already has one.  Garrett names the effort at the start of a session, or the session
reads `INDEX.md`, proposes a slug, and waits for confirmation.  Where the slug
already exists, that file is opened rather than a second one created.

### What goes in the body

One section per chat, newest first, directly under the front matter.  A chat adds
its own section and never edits another chat's.  Each section is headed with its
date and a label naming what that chat contributed, and answers three things:

    ## 2026-12-28, <what this chat contributed>

    **Done.**

    - What this chat actually completed.

    **Tried and not kept.**

    - What was attempted and set aside, and why.  This is the part that stops a
      later chat from repeating an approach already rejected.

    **Where it stands.**

    - The state of the effort at the end of this chat.

A section's date is the date the section was written, not the date of the work.
Where a section describes work that ran earlier, its first line says so and gives
the period the work covered.  A writing date is always knowable and never becomes
wrong, while a work date in a heading cannot carry a range and cannot be recovered
once the session that did the work is old.  The distinction is not cosmetic: the
Garrett Gazette rename of 25 December 2026 was recorded under a 28 December
heading, and another project read the heading as the date of the rename.  Where a
section records only a correction, a verification, or an administrative update
rather than work on the effort, its first line says so in the same place, as
"Corrections only" and "Verification only" already do.  That line is what a later
chat reads to tell a note on the record from the record itself.

Where an open item recorded in an earlier section is still open and this section
does not restate it, name the section that holds it.  A reference, not a copy:
restating history in every later section is what makes a file stop being read.

### Reading an activity file

The newest section records the most recent writing, which is not always the most
recent state of the effort.  A chat that only corrects or verifies the record still
writes a full dated section at the top, because no chat edits another chat's
section.  The top of the file can therefore be a footnote to something further down.

Read the newest section first.  Then apply two tests, in order.  Both are answered by
text already on the screen, which is what keeps them cheap.

1.  Count the dated sections.  One section is the whole record.  Read it and stop.
2.  Read the newest section's first line.  Where it declares the section
    non-substantive, that section is a note on the record rather than the record.
    Read down to the newest substantive section, treat that as the state of the
    effort, and apply the corrections standing above it.

Where neither test sends the reader further, the newest section is the state of the
effort and reading stops there.

Read further, and only as far as the work requires, where the task in hand turns on
something the newest section names without carrying:  the reason behind a decision,
an approach already rejected, which artifact is the document of truth, a verification
result and its date, a dependency on another project, or an open item referred to
without being restated.  "Where it stands" is the line to follow, because an open
item survives there across sections until it closes.  "Tried and not kept" is written
per section and is never cumulative, so the rejected approaches of an effort are
found only by reading every section that records any.

A section is history, not standing instruction.  A decision, a revision, or a figure
recorded in one was current when it was written, and is not current merely because it
is written down.  Where two sections disagree, the later governs.  Where a section
disagrees with the artifact it describes, the artifact governs, and the disagreement
is reported.

### How a chat is labeled

The label is a short description of what that chat contributed to the effort,
lower case, no ordinal.  `Chat 1`, `Chat 2`, `Session 3`, and every other sequence
number are barred from a section heading and from the `chats:` list.  The reason
is that the same words are used outside this repository to number a planned
sequence of chats, so an ordinal here carries two meanings and states neither.  A
description also stays readable where one file holds several sections written on
the same date, which an ordinal does not.

Where a chat's title in the Claude chat list carries such a number, take the
description out of that title and leave the number behind.  A numbered sequence of
chats may still be named in the body of a section, where that sequence is itself
the subject being recorded, provided each mention says which sequence it means.

One entry in `chats:` per chat, not per section, in the order the chats joined the
effort, oldest first.  A chat returning to an effort is already listed and is not
added again;  its new section carries its own label describing the later work.

Add the chat to the `chats:` list in the front matter, unless it is already
listed, and move `updated:` to the date of the new section.

Activity files do not roll off.  Nothing deletes them and the directory grows.
That is deliberate as of 28 December 2026, to be revisited once the repository has
enough history to judge it.

Renaming a chat requires nothing here, because no filename depends on a chat name.
Renaming an effort is one `git mv`.

## Structure

- `ai-stuff.md`, `hover-energy.md`, `aevit.md`, `northern-lights.md`,
  `3d-printing.md`, `home-lab.md` - the six project files.
- `KICKOFF.md` - what a project reads before filling in its own file.
- `GLOSSARY.md` - terms that cross projects, defined once.  A term used in only
  one project stays in that project's file.
- `INDEX.md` - generated.  One line per project file: name, description, keywords,
  and the newest section date.
- `activity/` - one subdirectory per project, one file per work effort.
- `tools/make_index.py` - regenerates `INDEX.md`.
- `tools/check_freshness.py` - reports where a project file is behind the
  repositories it names.
- `tools/check_terms.py` - reports terms that more than one project file uses and
  `GLOSSARY.md` does not define.
- `tools/check_activity.py` - reports activity files that do not meet the format
  under "Activity files".

## Verification

    python tools/make_index.py --check

Exits non-zero when `INDEX.md` differs from what the project files would generate.
A pass proves the index matches the files.  It proves nothing about whether the
files are current.

    python tools/check_freshness.py

Reports, for each project file, the newest commit in each repository it names and
the number of commits made since that file's newest section date.  It always exits
zero and never blocks anything.  Each repository is looked for at the path recorded
in the project file, and where that does not resolve, by its own name beside this
repository.  So it reports on every repository from Claude Code or PowerShell, and
from a chat session on whichever repositories are mounted.  Where the path used is
not the recorded one it is printed, so a wrong match is visible.

    python tools/check_terms.py

Reports acronym-shaped terms that appear in two or more project files and are not
defined in `GLOSSARY.md`, with a line of context from each file.  It always exits
zero and never blocks anything.  A candidate is not necessarily a glossary term,
because two files can use one token for different things, which is why the context
lines are printed.  Lower-case terms are never reported.

    python tools/check_activity.py

Reports activity files that breach the format under "Activity files": a missing
front matter field, a file name and effort name that do not carry the same
substantive words, sections out of newest-first order, an `updated:` field that
does not match the newest section, a section missing one of its three headings, or a
chat or session ordinal in a section heading or the `chats:` list.
It always exits zero and never blocks anything.  It cannot tell whether a section
is true, whether a label describes what that chat contributed, or whether the
`chats:` list holds one entry per chat, because nothing in a file identifies which
chat wrote a section.

None of these checks can tell whether a project file is true.  Only reading it can.

## Things that are easy to get wrong

- 28 December 2026.  Committing from a chat session requires file deletion
  permission on the connected folder, because git deletes its own `index.lock` on
  every commit.  Without it, `git commit`, `pull`, and `stash` leave a stale lock
  under `.git` and every later git command fails with "File exists."  Request
  deletion permission at the start of any session that will commit from the chat
  side.  Permission covers a whole connected folder, so this folder is connected
  on its own rather than as part of `C:\github`.
- 28 December 2026.  An unfilled template in a connected repository is loaded as
  instructions.  The placeholder `CLAUDE.md` copied here on creation appeared in
  the session's instruction set before it was filled in.  Fill both files before
  working in a new repository, and do not commit a template.
- 31 December 2026.  `check_freshness.py` cannot run from a chat session, and
  mounting more folders does not help.  It resolves the literal `C:\github\...`
  paths from the front matter, which a chat session reaches at a different
  spelling, so every repository reports "path not found from here," including this
  one.  The first reading of that output blamed reachability, which was wrong and
  put a false statement into `KICKOFF.md` for two days.  The script now falls back
  to the repository's own name beside this one, so a chat session does report on
  whatever is mounted.
- 1 January 2027.  The newest section of an activity file is not always the state of
  the effort.  The worked example's newest section read "Corrections only.  This chat
  did no new work on the effort", and its "Tried and not kept" read "Nothing", above
  thirteen rejected approaches and four open items recorded in the sections below it.
  The rule then in force said a chat could read the top and stop there.

## Committing

1. Edit the project file, and move the `Updated:` line of every section that
   changed.
2. `python tools/make_index.py`
3. Commit the project file and `INDEX.md` in the same commit.

A project file committed without its regenerated index leaves `INDEX.md` stating a
date that no section carries.

## Push policy

Never push.  Garrett pushes.  Commit and stop.

A project file is what other projects read.  A wrong one, pushed, propagates a
wrong statement before Garrett has seen it.

## Do not

- Edit `INDEX.md` by hand.  It is overwritten by the next generator run, and a
  hand-maintained index drifts from the files and then misleads quietly.
- Write a project file for a project other than the one the session belongs to.
- Record a decision in a project file until Garrett has stated it.  A suggestion
  is recorded as a suggestion.
- Put project state in `kgm-agent-rules`, or rules here.
- Import a state file into a rule file with `@`.  That loads it at session start as
  authoritative instruction, which is what this repository exists to prevent.
