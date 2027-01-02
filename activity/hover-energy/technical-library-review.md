---
project: Hover Energy
effort: Technical library review
chats: [H4.5 VAWT research papers, the wake ratio decision, step 5 close-out, and the B8 recount]
updated: 2027-01-01
---

# Technical library review

## 2027-01-01, the wake ratio decision, step 5 close-out, and the B8 recount

**Done.**

- Took over the Lit Review role on 1 January 2027 from
  `claude/lit-review-new-chat-message.md`, after the previous chat ran out of room the
  same day.
- Verified the effort's status counts from `register/*.jsonl` directly rather than from
  the status documents: 255 records, read coverage full on every one, 39,383 findings,
  24,222 of them carrying `source: image` at 62 percent, confidence 236 high and 19
  medium, and relevance 44 high, 147 medium, and 64 low.  Every figure matched what
  `claude/library-remaining-tasks.md` and `PHASE3_HANDOFF.md` stated.
- Corrected the handover's instruction to have Garrett push commit `65ff3f3`.  It was
  already pushed, at 08:30:15 on 1 January 2027 by `git reflog show origin/main`.
- **Recounted task B8.**  `register/reports/questions_all.csv` is short by **153 rows from
  library items 249 to 255**, not by 113 from items 251 to 255.  The 113 counted the
  `questions_for_garrett` field alone, and 40 `open_questions` rows are missing as well.
  The highest item number anywhere in the file is 248, so items 249 and 250, read on
  25 December 2026, were never gathered either.  Counted from a join of the records to
  `manifest/phase3_queue.csv` on `rel_path`.  The acceptance criterion was extended to both
  fields, `questions_for_garrett` at 3,401 and `open_questions` at 812, giving 4,213 rows;
  the earlier criterion checked the first field only and would have passed with all 40
  `open_questions` rows still missing.
- **Recorded Garrett's decision that the CPP wake velocity ratio is not to be used**, in
  `ANSWERS.md` under Reference velocity and in section 10 of `claude/lit-review-handover.md`,
  commit `91d78cc`.  He confirmed that uref is a logged value that never passed through the
  corrected cells, so the 0.196 and 0.206 power coefficient anchors are unaffected.  At his
  instruction synthesis part 06, the induction-factor range of 0.05 to zero, and task D11 are
  unchanged.
- **Closed step 5 of the synthesis check on both sides.**  The ninth leftover was fixed in
  part 7, which had said four measurements between 0.85 and 1.09 where the same document
  states three and states twice that Sheldahl and Klimas is computed.  The four further
  points were verified at the documents and corrected in parts 2 and 4 and the index, and a
  fifth was found here: the index read 61 percent against its own table's 62.  The index
  counts now come from the records.
- Presented the three critical-path decisions A6, A7, and A8 as four decision classes and one
  judgment call rather than 284 individual approvals, and found two scope corrections in
  `register/reports/corrections.md`: a fourth blockage row at library item 129 that sits
  outside the 284, and 18 further lines across seven summaries that take the same change as a
  listed row.
- **Corrected a finding recorded in the 30 December 2026 section of this file**, which this
  chat may not edit.  The fault rate does not track document length.  On the full set, 13 of
  the 29 documents at or above 190,000 characters fail and 50 of the 159 below it.  The
  earlier section's five of 11 and none of 30 were the partial set.
- Brought the documents current: `PHASE3_HANDOFF.md` in commit `fbb261c`, `ANSWERS.md` in
  `91d78cc`, `claude/library-remaining-tasks.md`, `claude/lit-review-handover.md`, and
  synthesis parts 2, 4, 7, and the index.
- **Thirteen close-out tasks finished in all: B8, C9, C10, D9, D10, D11, D12, D13, D14, D15,
  D16, D17, and D18.**  B8 was checked here against all five of its acceptance conditions
  rather than taken from its report; the diff was 217 insertions and 0 deletions, so no
  existing row changed.  **Four of the thirteen changed a conclusion rather than confirming
  one.**  D17 found that Migliore's virtual incidence and Fiedler's equivalent preset are one
  quantity, so flow curvature adds no second nose-in effect and the aero repository's 6.8
  degrees disagrees with the founding source by a factor of 2.9 at the CAD station.  D10 found
  that item 188's blockage insensitivity at tip speed ratio 2 is a near-zero-denominator
  artifact, the value being minus 0.08.  D12 found that the Sandia torque-ripple definition and
  its 11 percent appear in none of the 255 records.  D9 found that the duplicate-group rule
  needs four cases rather than one and that two documents carry independence lists that
  disagree.
- Wrote `claude/library-question-detail-88-89-90-92.md`, all four detail packages, which
  unblocks A9; and `claude/library-control-points-for-controls-chat.md`, task C10.
- Brought the findings register, the capability register, the handover, and the process record
  current, including the counts in the findings register, which were a library of 248 behind.
- **A6, A7, and A4 answered, and D2 complete.**  The corrections scope settled at **272** after the
  SharePoint chat measured the distance from the cited page in all 21 page-only rows and showed the
  convention did not reach 9 of them.  `ANSWERS.md` amended in `1a3254f`.  D2 closed with all 362
  `library_answerable` rows resolved across 17 subject reports: **196 resolved, 142 partly, 24 the
  library does not settle, none unplaced.**  Every count checked here against the register rather
  than taken from the run's report.
- **The 23-row verification changed a recommendation within twenty minutes of its being given.**
  19 records wrong, 3 right, 1 the page cannot settle, and the mismatch trace itself over-called in
  4 of 23.  This chat had recommended leaving the other 51 alone on the expectation that the second
  reader was over-calling; the sample showed the opposite and all 51 now go to the page.
- **Verified the SharePoint chat's four-point report of the same evening, all four at their
  sources**, under a read-only grant on `C:\github\hover-engineering-index`.  **Nothing in it
  needed correcting, which is the first time that has happened in this chat.**  E2's numbers
  were reproduced from `joined_register.jsonl` rather than taken from its report (1,758 and 255
  joining to 2,013; page kinds 38,876 number, 6,822 none, 2,154 sheet against 39,383 all
  number), and two things were checked beyond what it reported: the join script writes only
  inside the index repository, and its 43 MB output is gitignored, so it crosses no write
  boundary into `hover-technical-library`.  **E1 closed and A3 unblocked**, taking startable
  tasks to 6 and blocked to 10 with the open count unchanged at 16.
- **Transcribed the eight answers to questions 74 to 81** from the committed workbook into
  `claude/questions-for-garrett-library-additions.md`, whose header had said they were
  unanswered.  **Seven are "I do not know, keep as an open item,"** which is a confirmed gap
  needing an owner rather than an unread question, and **one of those seven is question 80, the
  largest safety finding the library produced.**  The eighth, question 74, is a substantive
  answer not previously held here: the CPP tunnel model's blades are 3D printed and no surface
  finish was specified or verified.  **The answer does not say which model**, the one already
  tested or the Q1 2027 model, and that decides whether it is an uncontrolled variable in every
  CPP figure held or a specification gap still open.  Part 6 carries it.

**Tried and not kept.**

- The argument that the CPP wake ratio was inflated partly because the downwind probe sits
  217 mm below the rotor mid-plane, in accelerated bypass flow.  Both probes sit at 1.000 m,
  so an offset common to both cannot bias a ratio taken between them, and on the workbook's
  own rotor height of 0.753 m the probe is inside the swept band in any case, 0.1595 m above
  a lower edge at 0.8405 m.  The blockage half of the argument stands and is the reason the
  measurement is unusable, together with the 3.5 diameter station.  A later chat should not
  revive the offset as an explanation for the ratio, though it still bears on how well uref
  represents the inflow the rotor sees.
- Propagating the wake-ratio finding into synthesis part 06 and task D11.  Proposed twice and
  declined both times.  One line in each of two places was taken instead.
- **Claiming the page-citation convention cleared all 21 page-only rows.**  Written into
  `ANSWERS.md` as `23ba6d4` with the wording "a neighbouring page", and amended the same night as
  `1a3254f` after the other chat measured the gaps, one of them 22 and 26 pages.  Two smaller
  withdrawals went with it: library item 169 line 51 was named as an exception and then counted as
  cleared anyway, and "splitting a finding in two is a schema change" was offered as a reason and
  is simply untrue.  **The conclusion survived all three; the reasoning did not.**
- **Calling group 3 of the duplicate list an error.**  Item 36 is Zhang, Lien, and Yee at
  Waterloo and item 76 is an MDPI edited volume by other authors, so the two looked unrelated
  on their metadata.  **Item 76 is a book reprinting the Energies special issue that contains
  that paper, at its pages 100 to 121, and its own record says so in 93 findings.**  The claim
  was written, committed, and corrected the same day, commit `61a47c9`.  A later chat should
  read the record before judging a grouping: titles and authors answer whether two files are
  the same work, not whether one contains the other.
- **Stating that answer 26 settles the torque ripple definition.**  Written into synthesis part
  6, the findings register, the additions document, and a note in the SharePoint chat's
  `claude/questions-for-garrett.md` on the afternoon of 1 January, then withdrawn from all four
  the same evening.  **Question 81 of the same workbook asks the same question and answers it "I
  do not know, keep as an open item,"** and the SharePoint chat had already recorded the pair as
  an unresolved disagreement.  **The HE4.5 requirements have no agreed ripple definition to
  carry.**  The same round also established that the Sandia definition and the Sandia 34 m
  machine's 11 percent, both quoted in those notes, have no source in the 255 records.
- Resolving the remaining 315 `library_answerable` questions in chat.  At the standard the
  first 47 were done to, each needs its record read and often its page rendered, so it went to
  Claude Code as a task instead.

**Where it stands.**

- **13 open tasks, 3 of them Garrett's**, being A3, A8, and A9.  Task B9, the consolidated
  verification pass, is written and ready to send: 10 of the 56 value fails, the 19 escalated rows,
  and all 51 narrow rows, about 70 page renders.  B3 follows it.
- **Superseded during the session: 16 open tasks, 10 blocked, 6 able to start now**, down from 29 at the start of this
  session.  **Five of the six are Garrett's**, being A3, A6, A7, A8, and A9, and the sixth is
  D2, which is with Claude Code.  **Every task that needs no decision from him is finished.**
- **A6, A7, and A8 had never been put to him as questions.**  They existed only as task rows,
  so they carried no answer column.  They are numbered 94, 95, and 96 and issued in a workbook
  on the pattern of `answers/20261225_Full_List_Questions_for_Garrett.xlsx`, with A3's 21
  values on its second sheet now that section 11 of `RESPONSES_TO_ANSWERS_LOG.md` supplies the
  detail he asked for at question 73.
- Waiting on Garrett: A6, which of the 284 proposed corrections are made; A7, whether the 95
  register defects are corrected in the records as well as the prose; and A8, whether task C4
  is dropped.  A4 follows from A6 and A7, and B3, C8, D8, E2, E3, F1, and F2 follow from
  those.
- No Claude Code run is in progress.  B8 is the only open task that needs it, and
  `hover-technical-library` is pushed and clean at `fbb261c`, so it can start at any time.
- `hover-technical-library` is on branch `main` at `fbb261c`, pushed at 14:45 on 1 January
  2027.  The branch was renamed from `master` between 27 and 30 December 2026, which the
  30 December section of this file records as stale in the handover; that is now corrected.

## 2026-12-30, H4.5 VAWT research papers

**Done.**

- Took over the Lit Review role on 25 December 2026 from
  `claude/lit-review-handover.md`.  Earlier chats in this effort wrote no section
  here, because this file did not exist until today.  Their history is in that
  handover, in `claude/HE4.5-library-effort-process-record.md`, and in the nine
  rebuilt synthesis documents.
- Step 4 of the close-out, the question sort.  All 840 distinct subject-tagged
  questions in `register/reports/questions_all.csv` were read one by one, and the
  3,082 paper-internal ones were screened by keyword for any naming the HE4.5,
  Hover, CPP, a drawing, or the diverter.  Nineteen matched and none needed an
  answer from Garrett.  The disposition of every question is recorded in
  `claude/library-question-sort.md`.
- 126 questions needed someone outside the chat.  They were gathered into
  questions 82 to 93 in `claude/questions-for-garrett-library-additions.md`, four
  of them marked answer first.  The block was carried to the SharePoint chat on
  25 December 2026.
- Two figures in the handover were corrected against the register: the sorted pool
  is 840 distinct questions and not 782, and the confidence distribution is 231
  high and 19 medium and not 229 and 19.
- Step 3, the check of Claude Code's summary check of 25 December 2026.  Group 1
  proved to be exactly the 41 records graded high, group 2 exactly every tenth of
  the remaining 209 in queue order, and the finding counts reconciled to the unit.
  All nine reported mismatches were opened at their pages and confirmed.
- Three of the four disputed chart readings were confirmed by independent
  measurement: library item 76 page 66 at 1.20 for the CFD marker against 1.16 for
  the model marker, library item 130 page 17 at minus 1.7 plus or minus 0.1 by
  matching the figure against the 18 bands of its color bar, and library item 180
  page 116 at 0.678 on the center line of the curve.
- One caution in that report was withdrawn.  The color bar of library item 130 is
  not missing a band and its scale is not displaced: the 18 bands fall on the
  printed ticks, and only the three darkest are absent, which is what a roof that
  never reaches below minus 1.8 gives.
- The fault rate was shown to track document length rather than relevance grade.
  Five of the 11 documents of 190,000 characters or more failed, and none of the
  30 shorter ones did.
- The Claude Code message for the remaining 188 summaries was written on that
  basis, ordered longest first and checkpointed every 20 summaries.  That run was
  started on 30 December 2026.

**Tried and not kept.**

- Pixel measurement of the polar chart on page 65 of library item 76.  The ring
  calibration could not be established cleanly on that panel, so no independent
  value was produced for that one reading.  The same method worked on page 66.  A
  later chat should not repeat it, because nothing in the design depends on that
  figure.
- A request for file deletion permission scoped to `C:\github\kgm-project-state`.
  Permission applies to a whole connected folder root, and the root here is
  `C:\github`, so the request was refused.  This effort works without it and moves
  the git lock aside after each commit, as `hover-technical-library` already does.

**Where it stands.**

- Claude Code is checking the remaining 188 per-paper summaries against their
  sources, writing `register/reports/summary_check_remaining.md`.  It had not
  written its first checkpoint when this section was written.
- Waiting on Garrett's answers to questions 1 to 93.  Steps 5 to 10 of section 7
  of the handover follow from them.
- Queued for this chat once the run ends, all in `hover-technical-library`: three
  additions to the "Do not cite" list of `ANSWERS.md`, the rule that the published
  copy governs where one paper sits in the library twice, and four file-naming
  fixes.
- `hover-technical-library` is on branch `main` with one unpushed commit,
  `eb3e65c`.  Section 4 of `claude/lit-review-handover.md` still records the
  branch as `master` and is stale.
