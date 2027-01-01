---
project: Hover Energy
effort: Technical library review
chats: [H4.5 VAWT research papers]
updated: 2026-12-30
---

# Technical library review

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
