---
project: AI Stuff
effort: Activity file reading rule
chats: [activity file reading rule review and implementation]
updated: 2027-01-01
---

# Activity file reading rule

## 2027-01-01, independent review of the reading instruction, and the rule implemented

**Done.**

- Reviewed the instruction at `AGENTS.md` lines 205 and 206, and at `KICKOFF.md`
  lines 68 to 71, against the committed state of both repositories.  The review was
  requested from outside this project, as part of a portability assessment run with
  ChatGPT, which identified the instruction permitting a session to stop after
  reading the newest section.
- Confirmed the reported defect, and established that it is structural rather than
  accidental.  `AGENTS.md` line 178 forbids a chat from editing another chat's
  section and line 197 defines a section's date as the writing date, so a chat that
  only corrects the record must still write a full dated section at the top.  The
  correction convention arrived in commits `8db8ff9` and `8f2ad29` on 1 January 2027,
  after line 205 was written, and line 205 was not revisited.
- Found a second defect in the same instruction, not in the external assessment.
  `KICKOFF.md` lines 70 and 71 claimed the top section gives the current state
  "including what has already been tried and rejected", which the format cannot
  support because "Tried and not kept" is written per section.  In the worked example
  the newest section records "Nothing" under that heading, above thirteen rejected
  approaches in the three sections below it.
- Found a third location the external assessment did not list:  the copy-and-paste
  kickoff message at `KICKOFF.md` lines 247 to 249, which is the copy delivered
  verbatim to the working chat.
- Found a routing defect at `KICKOFF.md` lines 9 and 10, which send an effort
  continuation chat to sections 3 and 10 and never to `AGENTS.md`, so the
  authoritative rule was not reachable by the session it governs.
- Surveyed all 48 activity files.  Nine carry more than one section, and three of
  those nine have a newest section recording a correction or a verification rather
  than work on the effort.  One of the three,
  `consulting-board-sweep-ownership.md`, carries no declaring first line.
- Replaced lines 205 and 206 with a "Reading an activity file" subsection:  read the
  newest section, then two mechanical tests, a count of the dated sections and the
  newest section's first line, then an open-ended clause for what the task in hand
  requires.
- Extended the writing-date paragraph so that a section recording only a correction,
  a verification, or an administrative update says so in its first line, which is
  what the second test reads.
- Added the carry-forward line:  where an open item from an earlier section is still
  open and is not restated, name the section that holds it.  A reference, not a copy.
- Added the 1 January 2027 entry to "Things that are easy to get wrong", recording
  the superseded rule and what it hid in the worked example.
- Reduced all three `KICKOFF.md` copies to pointers at the named subsection, and
  added `AGENTS.md` to the effort continuation routing.
- Committed as `a0f1208`, two files, `AGENTS.md` and `KICKOFF.md`.  Not pushed.
- Recorded the review, its findings, and six decisions as
  `claude/activity-file-reading-review.md` in the AI Stuff project.

**Tried and not kept.**

- The nine-condition list proposed by the external assessment.  Two conditions were
  circular, because deciding that a section covers "only a limited portion of the
  overall effort" requires knowing the overall effort, which requires the reading the
  condition is meant to gate.  Two more fired on nearly every continuation, which
  reduces the list to "read everything" and defeats the stated objective of not
  requiring every session to read every file in full.  This is the same failure the
  escalation protocol already corrected when it cut seventeen conditions to twelve.
  Replaced by two mechanical tests.
- Four paragraphs of the proposal that restated general reading duties and added a
  second conflict-resolution rule.  Dropped, because those duties live in
  `kgm-agent-rules/standing-instructions.md` and a second rule here would compete
  with the escalation protocol's required format.
- Adding a check to `tools/check_activity.py`.  A thin substantive section and an
  undeclared correction are textually indistinguishable, so any such check reports
  legitimate brief sections as breaches, and a report tool with false positives stops
  being read.  Deferred until the declaration convention has been used enough times
  for the real failure mode to be observable.
- Fixed phrases for the declaring first line.  Free text was taken instead, with
  "Corrections only" and "Verification only" named as examples, accepting that the
  declaration stays semantic rather than mechanically checkable.
- Retrofitting the existing activity files.  `consulting-board-sweep-ownership.md`
  carries no declaration and is therefore read in full under the new rule, which is
  the correct outcome rather than a defect.

**Where it stands.**

- `AGENTS.md` and `KICKOFF.md` are committed at `a0f1208` and not pushed.  Garrett
  pushes.
- Both checks are unchanged from before the edits:  `check_activity.py` reports 48
  activity files with 0 problems, and `make_index.py --check` reports `INDEX.md`
  matching 6 project files.  No project file was touched.
- Acceptance criterion 1 of the review is met in `KICKOFF.md`, which retains no
  statement of reading depth, and is not met in `AGENTS.md`, where "read the top and
  stop there" survives inside the 1 January 2027 trap entry as a record of the
  superseded rule.  That is intended, and the criterion was written before the trap
  entry was.
- The two reader-dependent acceptance criteria have not been run.  They need a fresh
  chat given only the corrected paste message:  pointed at
  `escalation-protocol-cross-project-sharing.md` it should report the four
  out-of-scope open items and should not report that nothing has been rejected, and
  pointed at a single-section file it should read nothing else.
- Whether the `@AGENTS.md` import on `CLAUDE.md` line 1 resolves when this folder is
  attached to a claude.ai chat is still unknown.  It was accepted as non-blocking,
  because the routing paragraph now names `AGENTS.md` directly.
- `AGENTS.md` and `KICKOFF.md` have no stated owner.  Commit history shows the AI
  Stuff project writing both, but the rule is unwritten.  Recorded in the review and
  left alone.
