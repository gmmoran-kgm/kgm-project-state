---
project: Hover Energy
effort: Engineering SharePoint review
chats: [Chat 1 - Phase 5 folder summaries and the answers log]
updated: 2027-01-01
---

# Engineering SharePoint review

## 2026-12-30 to 2027-01-01, Chat 1

**Done.**

- Phase 5 completed: all 36 folder files written.  Thirty-five new drafts, plus `20. CPP`,
  accepted earlier and not rewritten.  Each new one is a draft until Garrett accepts it, and
  none is accepted yet.
- Both Phase 5 scripts corrected, tested, and committed.  `phase5_draft.py` had its page
  lookup rewritten to handle slide, sheet, and chart-sheet marks and Word files that carry no
  marks; `phase5_summaries.py` now names technical library papers as read in
  `hover-technical-library` rather than as unread.
- Summaries committed in eleven groups.  Every draft passed the source checker with no value
  unfound before it was written.
- `align_tables.py` changed to pad only tables of at most 10 data rows and 10 columns.
  `summaries/` fell from 47 MB to 25 MB, folder 09 from 7.32 MB to 2.32 MB, and files above
  GitHub's 1 MB render limit from 12 to 7.
- **Garrett answered all 81 questions of the log on 31 December.**
- **Garrett corrected his standing rule on 1 January: do not edit any Hover file based on an
  answer in the log; where an edit appears necessary, discuss it first and edit only with his
  approval.**  Recorded in `AGENTS.md` and `ANSWERS.md` of `hover-engineering-index`.
- `RESPONSES_TO_ANSWERS_LOG.md` written in that repository, answering every point where he
  asked for something back: the file paths for the installation guide and the two credentials,
  the IEC 61400 check behind 133 mph, what the standard does and does not say about stop time,
  the two Siemens S120 safety points and scenario MG-SCN-375 with draft messages for the
  controls chat, the smart switch, the outdated data room files, the two missing Scopes of
  Work, the library status, and all 21 accept-or-change values.
- **Finding worth carrying beyond this effort: 133 mph is exactly the IEC 61400-2 Class II
  fifty-year extreme wind speed**, 1.4 times a 42.5 m/s reference speed.  Class I would need
  156.6 mph.  No Hover document found in the review states a turbine class.
- **Phase 7 built and run for the first time.**  `scripts/phase7_scan.py` compares the live tree
  with the manifest, folder 32 excluded.  First run, 1 January: **8 documents added, 0 changed,
  46 removed**, the removals all `.git` internals of a nested repository under folder 05.  Seven
  of the eight added are technical library papers, items 249 to 255, now in `LIBRARY_LIST.csv`.
  The eighth is CPP's revised wind tunnel workbook, which is batch 9 for Claude Code.
- **Open item S-6 closed.**  All 1,768 records checked against rule C8: the `date_basis`
  vocabulary has four values, none of them a printout, export, download or file date, and all 23
  records dated December 2026 are documents genuinely of that month.
- **Open item S-11 reported.**  The three batch-8 disagreements set out with their page evidence.
  The second reading governs in all three.  Two are the S120 safety points, so the register edit
  waits on Garrett.
- **G-3 written into `PHASE3_BRIEF.md`**: interim counts as draft.  That releases S-7.
- **Every answer mapped to the contradiction or open item it reaches.**  Six of the 46 close
  outright: C-11, C-13, C-19, C-27, C-29 and C-32.  Twenty more are the accept-or-change values,
  which Garrett has not yet decided.

**Tried and not kept.**

- Writing the overall summary before the answers arrived.  Deferred on Garrett's agreement,
  because its spine is the contradictions and question 82 governs every energy figure in it.
- Reporting the library summary check as finished on 30 December.  That used a mid-run figure,
  42 failures in 55 checked.  **The completed run is 125 passes of 188**, and the long-paper
  rate recovered from 7 percent mid-run to 55 percent.  Do not quote a run that is still going.
- Treating the first answers workbook as the answers.  It held one answer of 81; the live Sheet
  at revision 4 showed the same.  Check the answered count before reading a returned log.
- Applying the new table rule to every file including the accepted `20. CPP`.  Its written half
  was restored, and `align_tables.py` now warns that running it over a whole folder file
  reflows the written half, which `phase5_summaries.py` does not.
- Citing a value and its unit together in a source mark, such as "25 minutes".  The register
  holds value and unit as separate fields, so the checker never matches.
- Putting source marks inside Markdown table cells.  The escaped pipe breaks the page parsing.

**Where it stands.**

- Earlier chats in this effort predate this repository, so this file starts at Phase 5.  The
  history is in `claude/engineering-sharepoint-index.md` and
  `claude/sharepoint-review-handover.md`.
- **Garrett is completing the technical library review before this effort moves further**,
  stated 1 January 2027.  This effort is parked in a clean state: everything committed and
  pushed, nothing half-written.
- Seven answers disagree with each other or with the record and are unresolved.  The sharpest
  is question 18, keeping "Rated for up to 133 mph" in print where the only supporting analysis
  omits wind load on the rotor, wind on the parked rotor is in nobody's scope, and the 2020
  reports show members as drawn exceeding their limits by up to 5.2 times at 150 mph.
- **Six approved drafts are held at Garrett's instruction of 1 January**, to be brought back at
  the end of the effort: questions to Siemens and Alxion, to Prime Controls, and for patent
  counsel; the HE4.5 drawing error list for Realtime; an expanded outside-source list; and drafts
  of the two missing Scopes of Work.  They are H-1 to H-6 in section 9 of the handover.  Each
  produces something he must read and judge, which competes with the library review rather than
  progressing it.
- **The earlier statement that the register was stale by 20 documents was wrong.**  The aero code
  drop of 22 December is already in the manifest and all 17 of its documents already have records.
  Only the CPP workbook is genuinely new to this register.
- What remains unblocked and owned by this chat: folding the answer map into section 8 of the
  contradictions list, and merging questions 82 to 93, open item E1.
- The register join waits only on word from the Lit Review chat that record writing has stopped.
- **Batch 9 read and checked, 1 January 2027.**  The revised CPP workbook is item 1770, lifecycle
  current on Garrett's confirmation, superseding item 1389.  The register now holds 1,769 records
  and 48,186 findings, with 0 failures.  `scripts/phase3_work.py` now matches the CPP workbook by
  prefix rather than by the first filename, so every revision is exempt from row-by-row reading.
- **A defect in CPP's revision, found in the cells and confirmed against the email.**  William Lin
  confirmed on 4 December 2026 that a factor of 2^0.5 was needed on u2.  Sheets 3 through 9 of the
  revision apply it to the differential pressure and then take the square root, which raises the
  velocity by 2^0.25, 1.1892, not 1.4142.  The revised velocities are still a factor of 1.189 short
  of the fix CPP itself confirmed, and page 21 of report D02 carries the same shortfall.  The
  conversion also reads no density term although the density column sits in the same row.
- **The defect does not reach the performance numbers.**  `uref` is a logged value from CPP's
  acquisition system, not computed in the workbook, so the power coefficient and tip speed ratio
  columns never pass through the defective chain.  The power coefficient is identical in both
  versions to the last digit.  That is why the item could be closed safely.
- **Garrett's decision, 1 January 2027: stop chasing the correction and record it.**  The downstream
  probe sits 3.5 rotor diameters behind the rotor and 217 mm below its mid-plane, so the measurement
  is unusable whatever the arithmetic.  Recorded in section 5C of the updates list with two checks
  to run on any further CPP tunnel data.  Claude agreed, on stronger grounds than the probe distance
  alone: applying the confirmed correction drives U2/Uref above 1.0, which implies a negative
  induction factor and is therefore not a wake measurement at all.
- **Lesson.  An earlier reply framed the absence of a blockage correction as a suspicious omission.
  That was wrong.**  CPP's stated position, recorded in `logs/head_cpp_v2.md`, is that the tunnel
  roof is designed to tolerate blockage up to about 10 percent, and the Lit Review chat has already
  tested a blockage correction against pre-registered criteria and found that it worsened the
  solver's over-prediction.  Check the project documents for an existing position before proposing
  that a vendor be asked about it.
- **Carried to the Lit Review chat:** the 0.9 to 1.0 wake ratio stands as a verified anchor in
  section 10 of `claude/lit-review-handover.md` and in synthesis part 06, with induction-factor
  inferences drawn from it.  It rests on the under-corrected formula and needs marking unusable.
  That chat owns those documents; this one may not edit them.
