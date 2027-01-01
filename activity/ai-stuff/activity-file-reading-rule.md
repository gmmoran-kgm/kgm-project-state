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
- Recorded the review, its findings, and the decisions as
  `claude/activity-file-reading-review.md` in the AI Stuff project.
- Ran the two reader-dependent acceptance criteria as fresh sessions holding none of
  the reviewing chat's context, each given only the corrected paste message.  Both
  passed.  Against `escalation-protocol-cross-project-sharing.md` the session applied
  test 2 to the "Corrections only" first line, took the 2026-12-31 section as the
  state of the effort with the corrections above it applied, and reported the four
  out-of-scope open items and thirteen rejected approaches rather than "Nothing".
  Against the single-section `kelly-email-automation.md`, test 1 ended the read at
  that one section.  Neither session had `AGENTS.md` loaded for it, so both reached
  the reading rule through the routing clause added to `KICKOFF.md`.
- Updated `ai-stuff.md` on finishing the effort, which is milestone 5, and because
  the reading rule is a decision other projects need.  Two entries under "Decisions
  made and their dates", two under "What other projects need to know about this
  one", two open questions, and a correction to "Current state", which still said one
  of the six project files was a stub awaiting the Aevit project when `aevit.md` has
  been filled in since 31 December 2026.  `INDEX.md` was regenerated and came out
  unchanged, because the newest section date in that file was already 2027-01-01.
- Corrected the illustrative activity file example in `AGENTS.md`, which still
  carried this effort's pre-rename name, "Escalation protocol and cross-project
  state", in its front matter, its `chats:` list, and its section heading example,
  while the real file has read "sharing" since the rename of 31 December 2026.  The
  example sits immediately above the slug rule warning that a session deriving one
  name from the other lands on a name that does not exist and starts a second file
  for an effort that already has one.  The reader test found it.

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
- Correcting the stale example to the current effort name.  Offered and not taken.
  Renaming an effort is one `git mv`, so a named example drifts again at the next
  rename.  The named effort was replaced with placeholders in the style of the
  `<project-slug>` and `<effort-slug>` line directly above it, which cannot drift.

**Where it stands.**

- The effort is carried by commits `a0f1208`, `af02fcc`, and `941681b`, plus the
  commit holding this update and the `ai-stuff.md` entries.  What is pushed is read
  from git rather than recorded here, because a line stating it goes stale at the
  next push.
- Both checks are unchanged from before the edits:  `check_activity.py` reports 48
  activity files with 0 problems, and `make_index.py --check` reports `INDEX.md`
  matching 6 project files.  No project file was touched.
- Acceptance criterion 1 of the review is met in `KICKOFF.md`, which retains no
  statement of reading depth, and is not met in `AGENTS.md`, where "read the top and
  stop there" survives inside the 1 January 2027 trap entry as a record of the
  superseded rule.  That is intended, and the criterion was written before the trap
  entry was.
- Every acceptance criterion has now been run.  Criteria 2, 3, 4, and 5 pass.
  Criterion 1 passes in `KICKOFF.md` and fails in `AGENTS.md` as recorded above.
  Criterion 6 passes in substance:  the session reading the single-section file
  stopped at that one section and asked for no historical review, but it also read
  the headings of `mail-automation-version-control.md` to confirm a different effort
  and three short ranges of `home-lab.md`, both of which the rules invite and the
  criterion's wording did not anticipate.
- Whether the `@AGENTS.md` import on `CLAUDE.md` line 1 resolves when this folder is
  attached to a claude.ai chat is still unknown.  It was accepted as non-blocking,
  because the routing paragraph now names `AGENTS.md` directly.
- `AGENTS.md` and `KICKOFF.md` have no stated owner.  Commit history shows the AI
  Stuff project writing both, but the rule is unwritten.  Recorded in the review and
  now carried as an open question in `ai-stuff.md`;  no rule was written.
- `ai-stuff.md` is current as of this effort and is over four hundred lines, well
  past the two hundred line review trigger in `AGENTS.md`.  That review has not been
  run and is not part of this effort.  It is carried as an open question in
  `ai-stuff.md`, with a recommendation, not a decision, that it run as its own
  effort.
