---
project: Hover Energy
effort: Engineering SharePoint review
chats: [Chat 1 - Phase 5 folder summaries]
updated: 2026-12-30
---

# Engineering SharePoint review

## 2026-12-30, Chat 1

**Done.**

- Phase 5 completed: all 36 folder files written.  Thirty-five new drafts, plus
  `20. CPP`, accepted earlier and not rewritten.
- Both Phase 5 scripts corrected, tested, and committed.  `phase5_draft.py` had its
  page lookup rewritten to handle slide, sheet, and chart-sheet marks and Word files
  that carry no marks; `phase5_summaries.py` now names technical library papers as
  read in `hover-technical-library` rather than as unread.
- Generated halves of all 35 folder files, 84 files, no marker refusals.
- Summaries committed in eleven groups.  Every draft passed the checker with no
  value unfound before it was written.
- `align_tables.py` changed to pad only tables of at most 10 data rows and 10
  columns.  `summaries/` fell from 47 MB to 25 MB, folder 09 from 7.32 MB to
  2.32 MB, and files above GitHub's 1 MB render limit from 12 to 7.
- Section 7 of `claude/sharepoint-review-handover.md` rewritten as the full
  remaining-steps list, by owner, with the blocking chains.
- Verification pass across every summary: American spelling, no em dashes, sentence
  spacing, and a scan confirming that no key or token is printed.  The only matches
  were picture filenames.
- Established that the SharePoint tree has moved since the 20 December manifest:
  274 files outside folder 32, of which 20 are documents.  Eighteen are the
  `20261222_v11_29_vawt_aero` drop and two are executed NDAs.  None is in the
  register.

**Tried and not kept.**

- Writing the overall summary now.  Deferred, because its spine is the
  contradictions and question 82, the reference area for a diverter or shroud gain,
  governs every energy figure in it.
- Merging questions 82 to 93 into the questions list now.  Held until the first
  round of answers, so the list stops moving while Garrett works through it.
- Adding folder 33's HTML and markdown files to the reading list.  Garrett said to
  skip that folder entirely.
- Citing a value and its unit together in a source mark, such as "25 minutes".  The
  register holds value and unit as separate fields, so the checker never matches.
  Cite the bare number or a phrase present in the mirror.
- Putting source marks inside Markdown table cells.  The escaped pipe breaks the
  page parsing.  Sources go on a line below the table.
- Applying the new table rule to every file including the accepted `20. CPP`.  Its
  written half was restored, and `align_tables.py` now warns that running it over a
  whole folder file reflows the written half, which `phase5_summaries.py` does not.

**Where it stands.**

- Earlier chats in this effort predate this repository, so this file starts at
  Phase 5.  The history is in `claude/engineering-sharepoint-index.md` and
  `claude/sharepoint-review-handover.md`.
- Phase 5 is complete and pushed.  Each of the 35 new summaries is a draft until
  Garrett accepts it, and none is accepted yet.
- Garrett is answering questions 1 to 81.  Recording the answers, the overall
  summary, and the merge of questions 82 to 93 all wait on the first round.
- Unblocked and owned by this chat: a Phase 7 scan by hand and reading the 20 new
  documents, the library item 25 entry on the updates list, the three batch-8
  disagreements, the rule C8 date check, the check of the last synthesis
  corrections, and preparing the register join.
- The register join waits only on word from the Lit Review chat that record writing
  has stopped.  Claude Code finished the library summary check, 62 of 250 with 57
  passing, and the third chart reading, which closes L-3 as scoped and L-4.
- Open for Garrett: the folder 09 report figures, 16,200 J paired with 145 rpm and
  the inertia ratio, to go on the questions list after his first round; and whether
  to split the seven summary files still above 1 MB.
