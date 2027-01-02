---
project: Hover Energy
effort: Engineering SharePoint review
chats: [phase 5 summaries, the answers log, and the batch 9 and library close-outs]
updated: 2027-01-01
---

# Engineering SharePoint review

## 2027-01-01, phase 5 summaries, the answers log, and the batch 9 and library close-outs

The work recorded in this section ran from 30 December 2026 through 1 January 2027.  The
heading carries the date the section was written, 1 January 2027, as the format requires.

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
- **S6 run, 1 January 2027.**  The nine leftover synthesis corrections of 25 December were checked
  against Parts 2, 4, 5, 7, and 8 and the index, read in full.  **Eight are corrected; one survives**
  in Part 7's "Questions arising," which still says four measurements where there are three.  Four
  further points were found and reported: Part 2's heading still carries the framing its own
  correction removed; Part 4's 12 percent rests on interpolating a coarse sweep and only A.6 says
  so; Part 4's "no conversion needed" claim is conditional on C-24 resolving to 37 percent; and the
  index's counts disagree, 248 against 250.  Parts 1, 3, and 6 were not re-read, and no value was
  re-verified at its page.
- **S1 part done.**  Section 8 of the contradictions list now records his decisions: 6 of 46 closed
  outright, 8 settled with something to reconcile, 4 kept open at his instruction, 3 not settled by
  the answer given, 21 waiting on the accept-or-change values, 4 reached by no answer.  **C-11 is
  the one where his decision reverses Claude's suggested source**, and section 8 says so.  What
  remains of S1 is the Answer column of the questions document, which needs the source workbook.
- **S4 done, open item E1 closed.**  Questions 82 to 93 are merged with their answers.  L-1 and L-2
  are corrected from 782 to 840 and closed, the 782 reconciling to nothing in the repository.  The
  two notes went to questions 22 and 26, not the "4 and 3" the handover named, because those are the
  questions the Lit Review chat annotated.
- **Found in the merge: questions 74 to 81 are answered.**  `ANSWERS.md` records all 81 questions of
  the workbook as answered on 31 December, and 74 to 81 are in that workbook.  The header of
  `claude/questions-for-garrett-library-additions.md` says they remain unanswered, which is wrong.
  Seven of them came back "I do not know, keep as an open item," including **question 80, the
  largest safety finding the library produced**.  An answered-as-unknown question is a confirmed gap
  needing an owner, not a question still waiting to be read.  Question 74's answer is recorded
  nowhere reachable from this chat.
- **S9 done, open item S-7 closed.**  One of twelve interim records changes.  Found alongside it and
  left for Garrett: five records carry "preliminary" in the title at lifecycle unknown, and on two
  of the three documents the document marks itself.  "Preliminary" was already in the rule before
  G-3, so that is a reading miss rather than a decision.
- **Lesson.  A step listed as unblocked is not a step that has been run.**  Garrett asked for the S6
  result as though it were ready to send.  It was not; it had only ever been listed.  When reporting
  remaining work, say plainly which items are merely unblocked.
- **Lesson.  Count every list before writing its total.**  Two counts in one document were wrong on
  the first pass of S4 and had to be corrected inside the same turn.
- **S1 complete, 1 January 2027.**  All 81 answers are transcribed verbatim into
  `claude/questions-for-garrett.md` under "Answers as given," and **the source workbook is committed
  at `answers/20261225_Full_List_Questions_for_Garrett.xlsx`** at Garrett's instruction, so it is
  version controlled and cannot be lost with a chat again.  The Answer column of the question tables
  is deliberately left empty so there is one place to read an answer.
- **Three answers settle something the record still calls unknown.**  Question 13: the heavier 2020
  frame members, base plates, and anchors **were built**, and the HE4.5 will use heavy ones, to be
  sized for the HE4.5.  The updates list still reads "Whether the larger sizes were ever built is
  not known."  Question 63: the Nuhfer Manufacturing Services Agreement is held in OneDrive at
  `1_HoverEnergy\1_Contractors\2025_2026_Nuhfer\`, outside the SharePoint tree, which is why the
  tree search recorded it as not found.  Question 74: the CPP model blades are 3D printed, so the
  surface finish is unspecified, which is a live uncertainty rather than a closed question, since
  roughness is worth 22 to 34 percent of maximum lift.
- **Preliminary lifecycles applied.**  Garrett directed that all five records carrying preliminary
  in the title move to draft.  Four are self-marked; the fifth, an email quoting CPP's preliminary
  report title, carries no status marking of its own, and its basis records that plainly and credits
  the marking to his direction rather than asserting a marking the document does not have.
- **Open item S-11, two of three corrected, and a lesson.**  Garrett replied "I don't know what any
  of this is."  That was a fair answer to a badly framed ask: it is a record-accuracy correction
  inside this repository, both readings were checked at the page here, and it should never have been
  put to him as a decision.  Corrected without him.  **Disagreement 3 was not corrected, because its
  finding reference does not resolve**: finding 89 of item 1059 does not assert single-channel
  monitoring of the braking, and the nearest finding that mentions one channel is about single-channel
  selection of SS1, which is a different and correct statement.  Changing a safety finding on a
  reference that does not resolve is worse than leaving it.
- **Lesson.  Do not escalate a bookkeeping correction as a decision because the subject is safety.**
  The safety consequence travels separately, to the controls chat under question 19.  What was in
  front of Garrett was register hygiene, and labelling it "safety" made it look like his call.
- **Lesson.  Check that a report's own cross-references resolve before acting on them.**  The S-11
  report named a finding number that does not carry the claim the report attributes to it.  The
  report is now corrected to say so.
- **Step 5 closed in both directions, 1 January 2027.**  The Lit Review chat fixed the ninth
  leftover, accepted all four further points, and found a fifth of its own, 61 percent against its
  own table's 62.  All of section 6 of `claude/library-synthesis-check.md` is now closed.  It also
  checked the 12 percent figure and it stands: interpolating 0.290 at zero and 0.310 at 3.9 degrees
  gives 0.3054 at 3 degrees, and 0.342 over 0.305 is 1.12.
- **Two corrections came back to this chat, and both are taken.**
  1. **The library count.**  The step 5 message said `LIBRARY_LIST.csv` holds "255 items: 250 read,
     plus the five outside sources added on 1 January as items 251 to 255."  Wrong.  Counted here
     from `hover-technical-library/register/*.jsonl`: **255 records, read coverage full on every
     one**, confidence 236 high and 19 medium.  Items 251 to 255 were read the same day.  Corrected
     at L-15.
  2. **The induction-factor inference.**  The step 5 message argued that a corrected wake ratio above
     1.0 implies a negative induction factor and therefore is not a wake measurement.  **The first
     half does not hold.**  A ratio above 1.0 says the probe is not sampling a momentum-deficit
     region; it says nothing about the rotor's induction, because that inference assumes the probe is
     in the wake, which is the thing in doubt.  Taken.
- **One half of their supporting argument does not hold either, and was sent back.**  They attribute
  the high ratio partly to the probe sitting below the rotor mid-plane, at 1 m against 1.217 m, where
  bypass flow accelerates.  **The probe is inside the swept height.**  `Hrotor` is 0.753 m in the
  workbook, so with the mid-plane at 1.217 m the rotor spans 0.8405 to 1.5935 m, and the probe at
  1.000 m sits 0.159 m above the lower edge, 21 percent of the span up from the bottom.  The 217 mm
  offset therefore places the probe in the lower fifth of the swept band, not in bypass flow above or
  below the rotor.  **The blockage half of their argument stands on its own** and is the stronger
  half: in a closed section at 8 to 10 percent blockage the bypass accelerates and `uref`, measured
  4.5 diameters upstream, understates the local approach speed, which inflates the ratio without any
  statement about induction.
- **The conclusion is unchanged and both chats reach it:** the wake measurement is not usable, and
  the reason is the probe station together with the uncorrected blockage, not the vertical offset and
  not anything about induction.
- **Lesson.  Do not carry an inference one step further than the measurement supports.**  The ratio
  was evidence about the probe, and it was written up as evidence about the rotor.
- **The vertical offset is irrelevant to the ratio, and this chat's own correction did not go far
  enough.**  The Lit Review chat accepted the geometry and then retired the offset outright with a
  point neither chat had made: **both probes sit at 1.000 m.**  The ratio is taken between two
  points at the same height, so an offset common to both cannot bias it, whether the probe is inside
  the swept band or outside it.  This chat argued that the offset does not put the probe in bypass
  flow, which is true but still treats the offset as relevant.  It never was.  One qualification:
  the cancellation is first order, not exact, because the vertical profile differs between a station
  4.5 diameters upstream and one 3.5 diameters downstream, over which the floor boundary layer grows
  and the wake has its own vertical structure.  That does not rescue the offset as an explanation.
- **A distinction worth keeping.**  The 217 mm offset still bears on how well `uref` represents the
  inflow the rotor actually sees, which is what synthesis part 06 raises.  It does not bear on the
  ratio.  Those are two different questions and the offset answers only the first.
- **A third reason the measurement cannot carry an induction factor**, from their close-out: at 21.2
  percent of the span up from the lower edge the probe sits where tip vortices and strut wakes
  dominate, so even granting it is in the wake it reads a local deficit near the lower edge rather
  than the rotor-average deficit.  That is independent of the blockage and of the workbook
  arithmetic.
- **Their corroboration of `Hrotor` checks out here.**  A quarter of the HE4.5's 3.0226 m blade span
  is 0.75565 m against the model's 0.753 m, a difference of 2.7 mm at model scale, which is
  consistent with a 1:4 model.
- **Step 5 is closed on both sides.  Nothing changed in any document from this exchange on either
  side**; the bypass claim lived only in the messages carried across.
- **Project documents brought current, 1 January 2027.**  The handover's status table carried four
  stale library rows, its push line was wrong, its record of the Lit Review chat's last message
  predated two exchanges, and its Claude Code rows still read "Running, 25 December."  All corrected.
  The updates list gained three items from the answers: question 13, that the heavier 2019 frame
  members were built and the HE4.5 will use heavy ones sized for it; question 63, that the Nuhfer
  Manufacturing Services Agreement is in OneDrive outside the tree and is located but not read; and
  question 50's "UL1731," which needs confirming against the sheets' UL 1741 before anything changes.
- **The Phase 6 material is untouched and is the largest piece left.**  `questions_all.csv` holds the
  1,041 `questions_for_garrett` rows and says in its own notes that "the `open_questions` field was
  not read here."  **The register holds 9,832 open questions across 1,769 records** and none has been
  gathered or read.  Concentrated in folder 06 at 2,829, folder 00 at 1,699, folder 13 at 1,093, and
  folder 23 at 733.
- **Two gates in section 7.2 of the handover do not hold on inspection, and are recorded here rather
  than silently worked around.**  S12, the gaps phase, is gated on S3 and S11.  The extraction of
  gaps comes from this register alone; the library comparison at S11 adds gaps rather than enabling
  them, and the overall summary at S3 consumes the gaps rather than producing them.  Only the Phase 6
  write-up needs either.  S13, the weekly rescan, is gated on S12 for no reason found: the script is
  written and corrected, the first scan ran clean at 0 added, 0 changed, 0 removed, and the schedule
  is settled at Monday 7:00 a.m. from answer 71.
- **The register join is preparable now.**  Checked here: the two registers carry identical field
  sets, 32 shared with none unique to either, and identical finding keys.  The join itself still waits
  on R7, which has not come and which that chat's own task B3 blocks, but the script can be written and
  dry-run against today's registers so the join is one run when R7 lands.
- **Phase 6 step 1 run by Claude Code and checked here, 1 January 2027.**  Commits `db8b7a2` and
  `0593146`.  Three files added and nothing else touched: `scripts/phase6_gather.py`,
  `register/reports/open_questions_all.csv` at 9,779 rows, and
  `register/reports/open_questions_sorted.md` at 1,194 lines.  **The deliverable is 105 grouped gap
  topics drawn from 605 `G1` rows.**
- **Dispositions of the 9,779 rows:** 605 genuine gaps, 18 answered by another record, 100 answered
  by a Hover document, 381 for Garrett, 703 for a supplier or other outside party, 5,598 internal to
  one document, 2,374 repeats.
- **What was checked here, and passed.**  Counts recounted independently from the register: 9,832
  open questions, 53 in folder 32, 9,779 expected and 9,779 present.  Every level reconciles: 2,374
  repeats against 7,405 distinct; `G1` to `G6` summing to 7,405 and `G7` bringing the total to 9,779;
  6,700 read in full plus 705 by rule; `G6` of 5,598 being 4,893 read plus 705 by rule.  Nothing
  barred was changed, confirmed by diff against `register/*.jsonl`, `manifest/`, `mirror/`, `corpus/`,
  `summaries/`, and the four existing scripts.  The validator is unchanged at 1,769 records and 0
  failed.  **All 9,779 question ids resolve to their own question text**, zero malformed and zero
  mismatched, so the identifiers are stable as the brief required.  A 12-row sample of the gaps
  traces verbatim to its records with matching paths.
- **The report states that the gap set is not complete**, as the brief required, and its Limits
  section names a gap its own method misses: the safety containment design basis of item 1347 section
  21, which no question asks about on its own.  It also records that drawing and picture text is not
  extracted and that this sweep did not read the findings field.
- **Two traceability gaps, neither a data error, reported back.**  First, the narrative's "a rule
  marked 1,881 distinct rows as `G6`" and "the agents called 4,737 rows internal" do not connect to
  the final `G6` of 5,598 from anything the report states; the CSV reconciles, the prose does not show
  how those intermediate figures reach it, and the brief required each count to reconcile with the one
  before it.  Second, the 112 reclassifications out of `G6`, being 67 to `G5`, 27 to `G1`, 16 to `G4`,
  and 2 to `G3`, are asserted in prose but recorded on no row: a search of the note field finds one
  row mentioning internal classification, so the claim cannot be checked against the data.
- **Corroboration worth noting.**  The gap topics line up with findings reached by other routes: gap
  11, no stop time, is contradiction C-14 and the EN 61400-2 finding; gap 20, the blade mounting
  station, is C-24; gap 49, the rotor speed limit, is D-010 and C-25.  Arriving at the same places from
  the open-questions field is independent support for both.
- **A false finding of this chat's, caught before it was reported.**  A first trace of the gap sample
  showed every qid failing an index check.  The qid format is `doc_id-N` with zero-based indexing and
  the check assumed one-based.  Re-run correctly, all 9,779 resolve.
- **The four unblocked tasks done, 1 January 2027.**
  1. **S-11 disagreement 3 resolved by reading pages 650 and 651, and it was not a disagreement.**
     Page 651 states that the p9652 timer is implemented with two channels while deceleration along
     the OFF3 ramp is only one channel.  **No finding of that record carried the sentence**, and a
     search of all 2,589 findings for any channel count found seven, none of them this one.  So the
     second reading was right on substance, the first wrong on one word, implemented against
     monitored, and the register was silent.  One finding added at page 651 quoting the sentence;
     nothing retired, because nothing said the wrong thing.  Validator 1,769 records, 0 failed,
     text findings 35,377 from 35,376.  **The safety consequence**, that a single-channel
     deceleration leaves no controlled braking if that channel faults, goes with the two S120
     points already drafted for the controls chat under question 19.
  2. **The "Files cited" check passes.**  32 of the 36 folder summaries carry the table, 137 item
     citations in all, and every one resolves to a queue row with a register record and a matching
     file name.  The four without a table are explained: 15, 27, and 33 carry no source marks by
     design, and `20. CPP` predates the source-mark convention.
  3. The Windows Task Scheduler steps for `scripts/phase7_weekly.ps1` were written for Garrett,
     who creates the task, since this shell cannot.
  4. A message to the Lit Review chat: E1 is closed and their row is stale, the header of their
     additions document wrongly says questions 74 to 81 are unanswered, **A3 is not blocked because
     the detail sheet it waits on is section 11 of `RESPONSES_TO_ANSWERS_LOG.md`**, E2 is ready to
     run the moment D8 lands, and the `doc_type` vocabulary difference does not affect the join.
- **Two false findings of this chat's in the "Files cited" check, both caught before reporting.**
  The first run said 12 of 12 citations had no record, because it looked for an `item` field that
  register records do not carry; item numbers live in `manifest/phase3_queue.csv`.  The same run said
  only 1 of 85 summaries had a table, because the regex demanded an exact header layout.  Corrected,
  the answer is 32 tables and 137 citations, all resolving.
- **Lesson.  A report's cross-reference is not evidence.**  The S-11 report named finding 89 as
  making a claim it does not make, and acting on that pointer would have changed a safety finding on
  a bad reference.  Reading the page settled in minutes what the report could not.
- **All four follow-on tasks done, 1 January 2027.**
  - **A, the gap map**, `register/reports/gap_map.md`.  **76 of the 105 gap topics are already held**
    by a contradiction, a question, a decision register entry, or the updates list, and **29 are
    new**.  Four of the 29 are safety items that appear in no risk register, requirement, or
    contradiction: who verifies the safety functions, the failure mode and effects analysis, wind
    speed limits for work at height, and the guard mesh openings.
  - **B, the undetermined findings**, `register/reports/undetermined_findings.md`.  380 findings
    across 154 records mark something undetermined.  **The 98 in folder 17 were read in full; the
    other 282 were read by statistics and subject, not line by line**, and the report states that
    limit.  **The finding that matters most: VAWT-QA-005 requires every TBD to carry an owner and a
    closure plan, and section 21 of the same document provides neither.**  Also: the power panel
    draft carries a dozen unvalued protection setpoints at once, and section 21's own count is 12 by
    one reading against the Phase 6 report's 14, with neither printed in the document.
  - **C, the folder structure**, `register/reports/folder_structure.md`.  One plain error, the
    misspelled folder 24.  Six pairs holding one subject under two names, with the 00, 04, and 05
    data-dump triple recommended to stay because it records provenance rather than subject.  Two
    folders named after people.  A recommendation to leave the numbering alone, since it is embedded
    in 1,770 paths for a gain that is only tidiness.
  - **D, the `G6` reconciliation**, appended to `open_questions_sorted.md` as section 4.  **The rule
    path closes on the report's own figures**: 705 by rule, plus 1,064 that stayed, plus 3,829 from
    the no-rule group, making 5,598.  **The 4,737 does not close** and cannot be derived, because
    that intermediate state was not persisted.
- **Garrett overrode the effort flag on B.**  It was flagged as warranting Extra high effort in a
  fresh session, and he asked for it here.  The report carries the consequence as a stated scope
  limit rather than as a silent one: folder 17 read in full, the other 282 not.
- **Lesson.  A structural finding can subsume a list.**  B set out to find gaps and the most useful
  thing it found was a requirement the document sets for itself and does not meet.  Closing
  VAWT-QA-005 would do more than deciding any single item inside section 21.
- **A6 decided by Garrett, 1 January 2027.**  He was given three numbered questions with a
  recommendation on each and answered "Go with your recommendations for all."  **All 284 corrections are
  made, approved by category rather than row by row, with a 10-row sample of the value fails verified at
  the page before anything is applied.**  Recorded in `claude/A6-A7-decision-and-judgment-rows.md`, a
  Project document this chat owns, because the Lit Review chat owns the library task register and the
  `hover-technical-library` repository.
- **The escalated set was revised after the rows were read in full, and the revision was stated rather
  than quietly applied.**  The accepted recommendation named 22 rows.  Reading all 22 cut it to 21 rows
  and 20 decisions.  **Corrected the same day: this was first reported in chat as 19 rows and 18
  decisions, which was wrong by two.**  22 less item 244 is 21, and merging items 115 and 116 gives 20.
  - **Item 244 left the set because it is settled by the mathematics, not by a reader's judgment.**  The
    summary prints `α = arctan(−cos θ/(λ + sin θ))`.  At azimuth zero the angle of attack must be zero,
    and the printed form gives `arctan[−1/λ]` instead, which is not zero at any finite tip speed ratio.
    The proposed form gives zero.  **Wrong under every azimuth convention**, so no page reading decides
    it.
  - Items 115 and 116 merged into one decision: identical prose, identical line, identical fix, on the
    two copies of a duplicated paper, governed by the published-copy-governs rule of task C3.
- **Three of the 19 genuinely need Garrett or a look at the page.**  Item 126 is a reversal, where the
  two readers disagree about which symbol page 8 prints.  Item 3 changes the pass and fail counts, 96
  printed against 97 read from the curve.  Item 79 rewrites a dynamic stall model description and could
  reach the aero repository.
- **Two of the 13 unsupported rows bear on the HE4.5 directly.**  Items 24 and 70 both record that peak
  power coefficient rises to solidity 0.3 before falling, where the present prose says only that higher
  solidity lowers the peak.  The HE4.5 sits at chord-to-radius 0.313, so the corrected reading is the
  more favorable one and it is the one the papers support.
- **A7 put to him the same day, not yet decided.**  95 R2 rows across 57 items.  Recommendation 7.1a,
  correct records and prose together, because the Lit Review chat rebuilds its synthesis from the
  records and not from the prose, so a wrong record keeps propagating.  **The binding rule carries the
  whole risk: every record correction comes from the mirror page, never from the proposed prose, and the
  validator passes unchanged.  Editing a quote so that it matches a value is the same error as widening
  a check to make something pass.**
- **Lesson.  A decision framed as N choices is usually a handful.**  A6 read as 284 decisions and was
  three, plus 18 judgments.  Reading the judgment rows in full then removed one of them outright.  The
  cost of framing it the other way would have been hours of Garrett's time on rows that needed none.
- **A7 decided by Garrett, 1 January 2027: 7.1a, records and prose corrected together, with the binding
  rule that every record correction comes from the mirror page and never from the proposed prose.**
- **The three judgment rows read at the page, 1 January 2027, at his direction.**  He also set the rule
  for item 3: a hedged text value against a curve reading of 97 plus or minus 1 should pass.
  - **Item 3 passes.**  Page 111 of the Du thesis states the torque peak occurs at "almost the same"
    angle, "about θ = 96°".  The text hedges twice and the curve band spans 96 to 98, so the two agree.
    **The counts stand at 59 pass and 3 fail for the first run, and 184 pass and 66 fail across all
    250.**  The correction is still made under 6.1a, because it records 96 as the text value and 97 as
    the curve reading.
  - **Item 126: the correction is right, the line is deleted.**  Page 8 prints the design factor as U
    with subscript p, introduced by "Based on the comprehensive peak gust data."  There is no misprint.
    The first reader was wrong and the second was right.  **The decisive evidence is the sentence, not
    the glyph**, since a subscript is exactly what optical recognition gets wrong.
  - **Item 79: the correction is right, and this was the one that could have reached the aero
    repository.**  The present prose keys the lift decay to `t_DS·Vrel/c` reaching 1.  Equation A10 on
    page 81 makes that one of the two triggers for the **jump to** CL,max, while equation A11 on page 82
    keys the decay to `θ − θ_αmax`, so it begins when the angle of attack peaks and starts to fall.
    Anyone implementing the MIT dynamic stall model from the present line would start the decay at the
    wrong point in the cycle.  Two other lines in the same summary, citing the same pages, already
    stated it correctly, so the file contradicted itself.
- **Item 3 turned up a defect in the thesis that the corrections list did not catch.**  Figure 4.10's
  caption reads "λ = 0.4 and λ = 0.8", but page 111's text discusses λ = 2 for the same figure, gives a
  peak of 13.6 N·m against 1.33 N·m at λ = 0.4, and runs on into Figure 4.11, whose caption states λ = 2
  explicitly.  **Panel (b) is λ = 2 and the caption is wrong.**  Strongly indicated from the extracted
  text, not verified against the page image.  **It matters beyond item 3:** the reader measured panel
  (b) against a λ = 2 statement, so the comparison behind item 3 is valid only because the caption is
  wrong.  Belongs in the record of source defects, not in the corrections list.
- **Lesson.  Checking a disagreement between two readers is worth more than it looks.**  Three rows were
  read.  One reversed a first reader, one cleared a summary, one caught an error that would have
  propagated into the solver, and one of the three turned up a defect in the published source that
  neither reader had reported.
- **Correction, 1 January 2027, same day.**  This chat reported after the three page reads that there was
  "nothing left with you" on A6 or A7.  **That was wrong.**  Three of the 21 escalated rows were read.
  **18 rows, covering 17 decisions, were not, and remain open:** the 13 unsupported rows, and the five
  equation rows on items 54 line 71, 114, 115, 116, and 198.
- **Recommendation that revises the escalation a second time.**  The 17 should not go to Garrett.
  Reading them showed that none is a judgment about what a paper supports; each is a check against a
  page.  Every unsupported row replaces a vague claim with the specific numbers behind it, and the
  equation rows are convention questions the paper settles.  **Fold all 18 into the verification pass of
  decision 6.3**, so that pass reads the 10-row sample of value fails and all 18 escalated rows.
- **Lesson, and it is the same one twice.**  The escalated set was cut from 22 to 21 by reading the rows,
  and is now recommended down to 3 by reading them again.  **Escalating a row because its category
  sounds like a judgment is not the same as checking whether it is one.**  The cost of the first framing
  would have been 20 decisions of Garrett's time where 3 were owed.
- **Question 6.5 decided by Garrett, 1 January 2027: fold them in.**  The 18 remaining escalated rows go
  into the 6.3 verification pass rather than to him.  **That pass now covers a random 10 of the 56 value
  fails plus all 18 escalated rows, 28 rows in total, each read at the mirror page before any of the 284
  corrections is applied.**
- **A6 and A7 are fully settled and nothing in either waits on Garrett.**  6.1 all 284 made; 6.2 approved
  by category; 6.3 verification first; 6.4 items 126 and 79 confirmed and item 3 passing; 6.5 the 18
  folded in; 7.1a records and prose together under the binding rule.
- **The relay message went to the Lit Review chat on 1 January 2027.**  It carries both decisions, the
  binding rule, the three page readings with their evidence, the item 244 mathematics, the 115 and 116
  merge, the Du thesis caption defect marked as text-only evidence, and both corrections this chat made
  to its own counts, so that chat does not inherit them.  **The Lit Review chat now owns the 6.3 brief
  for Claude Code and then task B3.**
- **The Lit Review chat's reply, 1 January 2027.  One correction accepted, one disagreement that does
  not hold, one figure that does not reconcile.**
- **Item 244: this chat was wrong and the Lit Review chat is right.**  Derived here independently rather
  than deferred to.  With wind along +x at speed V and the blade at azimuth θ from +x, position
  R(cos θ, sin θ), rotating counterclockwise at ωR, the relative wind is (V + ωR sin θ, −ωR cos θ).
  Against the tangential unit vector (−sin θ, cos θ) that gives −(ωR + V sin θ), and against the radial
  (cos θ, sin θ) it gives V cos θ, so **α = arctan[cos θ/(λ + sin θ)], which is the printed form.**  At
  θ = 0 the blade sits at (R, 0) moving across the wind, and α = arctan(1/λ) is its maximum, not zero.
  **The claim that α must be zero at azimuth zero holds only for the origin rotated 90 degrees**, where
  the blade moves along the wind.  Both forms are one relation under different azimuth origins, and only
  McLaren's own definition decides.  Item 244 goes into the verify-at-page set.
- **The 263 scope does not hold on the convention's own wording, and the gap is check-widening.**  Section
  4b of `mismatch_trace.md` read in full here.  Garrett's convention of commit `23ba6d4` says a condition
  may be "printed on a neighbouring page."  Measured against the 21 rows: **8 have the condition strictly
  adjacent, 4 are two pages away, and 8 are three or more pages away, reaching 15 pages on item 84 and 22
  and 26 pages on item 204.**  A 26-page gap is not a neighbouring page.
- **One of the 21 is a genuine defect by the convention's own exclusion.**  Item 169, summary line 51:
  the record puts 0.363 on page 16, and the trace records that the page picture shows no such sentence
  there, the extracted text holding a hidden copy.  **Page 16 prints neither the value nor the
  condition**, which the convention's own "what it does not cover" paragraph calls a defect still.  The
  Lit Review chat set this row aside as the one exception and then did not carry it into the arithmetic.
- **The scope is therefore 263, 264, 272, or 276 depending on how wide "neighbouring" is read**, and that
  is a decision for Garrett, framed as what it is: **widening a check so that rows pass is the standing
  prohibition in this effort**, so it has to be decided knowingly rather than absorbed.
- **A7's figure of 23 does not reconcile from here.**  If the page-only rows close, 74 R2 rows remain: 15
  non-narrow, all of them fails (13 value, 2 equation), and 59 narrow.  Their 23 requires 8 narrow rows
  inside the verification set, and **zero narrow rows are among the 19 escalated.**  The 6.3 sample draws
  10 from the 56 value fails, of which 13 are R2, so it would catch about two on average.  Their
  recommendation to hold the 51 is sound on its logic either way; the figure needs naming.
- **Their "splitting a finding in two is a schema change" is wrong, though their conclusion stands.**
  Adding a finding to a record's findings array is an ordinary record edit: this chat did exactly that in
  the SharePoint register today, adding the page 651 finding to the Simatic record.  The convention is
  still the better answer, but the reason given should not become precedent against a legitimate fix.
- **Question 6.6 decided by Garrett, 1 January 2027: 272.**  "Neighbouring" is read as within two pages.
  **Twelve of the 21 page-only rows close under the convention (8 adjacent, 4 at two pages) and nine
  stand as corrections** (the 8 far-condition rows and item 169 line 51).  Scope is 284 less 12 = 272.
- **The Lit Review chat's execution claim is also wrong, and the validator proves it.**  Read here:
  `phase3_validate.py` checks the quote and the value against the cited page under C7, and checks the
  statement only under C6, which requires a `convention` field when the statement names solidity, tip
  speed ratio, power coefficient, or pitch.  **Nothing in the validator tests whether a statement's
  condition is printed on the cited page.**  So the fix for the 8 far-condition rows is to correct the
  **statement**, leaving page, quote, and value untouched: C7 still passes because the value and quote
  are on the cited page, and C6 still passes while the convention field stays filled.  That chat assumed
  the only fix was moving the page field, which is what would have broken C7.
- **Item 169 line 51 is fixable by moving its page, and it exposes a hole in the validator.**  The record
  puts 0.363 on page 16, where the printed page shows no such sentence but the extracted text holds a
  hidden copy, **so C7 passes today on a record that is wrong.**  The sentence carrying 0.363 and 0.372
  is printed on page 15.  Moving finding 68 to page 15 puts the quote and the value on a page that
  actually prints them.
- **All nine rows are therefore fixable, none requires breaking the validator, and none is a schema
  change.**
- **ANSWERS.md commit `23ba6d4` is now wrong and belongs to the Lit Review chat to fix.**  It states that
  the convention "closes the 21 page-only register defects" and "the matching 21 summary corrections."
  Under Garrett's 272 it closes twelve of each.  **Its wording should also be tightened from
  "neighbouring page" to within two pages**, so the reach cannot be stretched later.
- **Lesson.  A constraint asserted from a tool's behavior is worth reading the tool for.**  The claim that
  the 21 could not be corrected without breaking the validator rested on one fix route.  The validator
  does not check the field that is actually wrong, so a second route was open the whole time.
- **The duplicate-finding defect class swept in the SharePoint register, 1 January 2027.  Nothing found,
  and the sweep carries a correction to how that class can be found at all.**
  - **Exact test: zero.**  Across 1,758 records outside folder 32, no two findings share a full statement
    and unit with differing values, on one page or across pages.
  - **Looser tests produced only false positives.**  Same page, same unit, values within 5 percent: 1,165
    pairs, falling to 122 after excluding identifier units, and to 261 subject-keyed groups.  Every one
    inspected was a legitimate parameter pair whose distinguishing condition sits in the statement's tail:
    different Reynolds numbers, different controller cycle times, different connector sizes, different
    measuring distances.
  - **Why the class shows in the library register and not here.**  The SharePoint corpus is equipment
    manuals and parameter tables, where near-equal values under near-identical statements are normal and
    correct.  The library corpus is papers, where a quantity usually appears once, so a second value for
    it is a genuine signal.
  - **Their claim that the class "needs no page renders, only a comparison of findings inside each record"
    is wrong as a query.**  Library item 12's own pair reads "0.117 at 0.01 percent turbulence intensity"
    against "0.1163 for the same point": the statements differ, so no statement comparison finds it.  **A
    reader noticing the phrase "for the same point" found it.**  Run as a query in the library register it
    will return what it returned here.
- **Lesson.  A negative result is worth as much as a positive one when it is stated with its reach.**  The
  sweep found nothing, and the useful output was learning why the detector cannot work and which corpus
  the class belongs to.
- **The Lit Review chat's task register checked at Garrett's request, 1 January 2027.  One of the two
  checks passed and one failed.**
  - **The 272 is recorded correctly.**  The A6 row, the header, and the scope history all carry it, with
    the distance measurement and the check-widening point stated plainly, and that chat's three withdrawn
    claims recorded.
  - **Task A4 attributes a decision to Garrett that he did not make here.**  It reads that "A6's answer
    here held back the 34 rows where no finding covers the statement."  **Nothing he answered in this chat
    held back 34 rows.**  The 34 are the R3 group.  Question 6.1 offered all 284, the 84 fails, or 152,
    and he took all 284; 6.2 to 6.6 and 7.1 said nothing about R3.
  - **And the document contradicts itself on it**, stating the scope is 272 and that 34 rows are held
    back, without reconciling the two.
  - **The overlap that the A4 row calls unknown is 7, computable without a run.**  Of the 19
    verify-at-page rows, 11 are R1, 1 is R2, and **7 are R3**: library items 38, 114, 115, 116, 157, 174,
    and 198.  So **7 of the 34 are already in the verification pass and 27 are not.**
  - **The coordination hazard behind it: A6 belongs to that chat's task register but was decided in this
    one.**  If both chats put A6 to Garrett under different framings, there are two A6 answers and they
    need not agree.  Raised as a question rather than an assertion, since this chat cannot see what was
    asked there.
- **Lesson.  Check the other chat's record of your own decisions, not only its analysis.**  The scope
  figure was right and the attribution of the decision was wrong, and only the second kind of error puts
  words in Garrett's mouth.
- **The Lit Review chat's 273 is right, and this chat's method is what missed it.**  `corrections.md`
  line 357 carries a fourth blockage entry as prose, item 129 line 147, marked "not in the brief or in
  the row count."  The table holds 284 rows, confirmed by recount.  **This chat built a parser and
  counted table rows; that chat read the file.**  The same lesson this chat wrote about their schema
  claim, turned back on it.
- **But 273 is not the end of it, and reading to the end of the file shows why.**  A section headed
  "Other lines the same change touches" names **18 further summary lines outside the row count**: item
  12 line 66, item 121 line 94, item 114 line 41, item 93 line 27, item 246 lines 32 and 38 to 40, item
  204 lines 23 to 25 and 27 and 34 to 37, and item 124 lines 28 and 29.
  - **Two fall away** with the convention, being item 124's, since its parent row is among the 12 cleared
    at two pages.
  - **Twelve stand**: item 204's eight, whose parent row sits 22 and 26 pages out, plus items 12, 121,
    114, and 93.
  - **Four are unresolved**, item 246's, because that item has two page-only rows, line 24 cleared as
    adjacent and line 90 standing at three pages, and the text says only "the rows listed."
  - **So the row scope is 273 and the number of summary lines to edit is 285 to 289.**  A row and a line
    are not the same unit, and the reports have been counting rows while B3 will edit lines.
- **Their commit `1a3254f` contradicts their own message.**  Its subject ends "scope is 272" and
  `ANSWERS.md` line 130 still reads "scope is therefore **272, not 263**."  Their message says 273.
  Theirs to fix, and it is now at least the fifth revision of this figure.
- **`corrections.md` also records what was not checked**, including that a blockage statement phrased
  without the word "blockage" would be missed, which is how the fourth went unfound until this evening.
- **Lesson, and it is this chat's own.  Counting a table is not reading a file.**  The scope figure has
  moved 284, 263, 272, 273, and now 285 to 289, and every move came from someone reading further into the
  same document rather than from new information.
- **The A4 question is resolved: Garrett did answer the 34 R3 rows, in the Lit Review chat, as question
  94 option 3.**  That chat's A4 row was not a misattribution.  This chat could not see the question and
  was right to ask rather than assert.  Their wording fault is recorded by them: option 3 said "the 34
  unsupported statements", which reads as the 13 rows typed `Unsupported` rather than the 34 typed R3.
- **But option 3's own text reads "All 263", and that scope has since been superseded twice.**  The
  arithmetic, all of it recounted here:

  | Figure | Composition |
  | ---: | --- |
  | 284 | table rows in `corrections.md` |
  | 285 | plus the fourth blockage entry, item 129 line 147, written as prose outside the row count |
  | 263 | 284 less all 21 page-only rows, the superseded scope that question 94 was framed on |
  | 273 | 285 less the 12 the narrowed convention clears |

  **273 less 263 is 10, being the 9 page-only rows that turned out not to be cleared plus the fourth
  blockage entry.**
- **The fourth blockage entry is approved under neither framing.**  It sat outside the 284 this chat put
  to Garrett at question 6.1, and outside the 263 their chat put to him at question 94.  **Item 129 line
  147 therefore has no approval behind it at all**, and it is a Hover blockage statement, not a minor row.
- **And the two answers conflict on 27 rows.**  Question 6.2 here approved every correction **by category**,
  which covers the R3 group.  Question 94 option 3 there **gates the 34 R3 rows** for per-item approval, of
  which 7 are already in the verification pass and 27 are not.  **Whichever he answered later governs, and
  only Garrett or that chat's timestamps can say which.**  The substantive point for him: he chose category
  approval at 6.2 expressly to avoid spending decisions row by row, and question 94 option 3 spends 27.
- **Their point 5 repeats the 273 finding as new, so the messages crossed.**  They have not yet seen the 18
  dependent summary lines, the 285 to 289 line count, or the `ANSWERS.md` 272 against 273 contradiction.
- **The verbatim-question practice is adopted by them as standing, recorded in their A4 row.**  They record
  it as the second coordination failure of the day that cost real time, after the simultaneous A6 and A7
  records at 18:07.
- **Lesson.  When a row belongs to another chat's register, ask before concluding it was misrecorded.**
  This chat came within one message of telling Garrett that his own decision had been invented.
- **Questions 6.7 and 6.8 decided by Garrett, 1 January 2027, settling the two-framing conflict.**
  - **6.7: category approval governs the 34 R3 rows.**  The per-item gate from question 94 option 3 is
    replaced by a requirement that the verification pass report every R3 row whose statement it cannot
    support at the page.  He took category approval at 6.2 so as not to spend decisions row by row, and
    the gate spent 27; the protection it existed for comes from a pass already rendering those pages.
  - **6.8: the fourth blockage entry, item 129 line 147, is approved with the other three.**  It had no
    approval under either framing, and it states that the HE4.5 model test has no recorded blockage,
    which is false on Hover's own `ANSWERS.md`.
- **The scope is settled: 273 rows, and 285 to 289 summary lines.**  Nothing in A6 or A7 now waits on
  Garrett, and no rows are gated.
- **The figure moved five times and every move came from reading further into one document**, not from
  new information: 284 table rows, 263 on clearing all page-only rows, 272 from this chat parsing the
  table and never reading the prose between tables, 273 once the fourth blockage entry in that prose was
  found, and then the separate line count once the dependent-lines section was read.
- **The cost of question 6.7 was misstated to Garrett, and the Lit Review chat caught it.**  He was told
  the verification pass is rendering those pages anyway, so replacing the gate cost nothing.  **Only 7 of
  the 34 R3 rows are in that pass.**  The other 27 are outside it, B9 was sent at 19:16 and is running so
  they cannot be added, and part 1 of the pass reaches them only by chance, sampling 10 of 56 value fails
  of which about 13 are R3.  **So the real trade was a gate over 27 rows against protection over 7**, not
  free protection.  Put back to him with a third option rather than left standing.
- **Their caution about the table parser does not reach this chat's figures, verified both ways.**  The
  Fails table does carry escaped pipes: under a naive split, 47 of the 284 rows come out with 10, 12, or
  14 columns instead of 8.  **But the figures are unaffected**, because the extractions index from the
  ends and from the front, not from the middle: item at column 0, type at column 3, record outcome at
  minus 2, grade at minus 1, while the escaped pipes sit only in the two middle text columns.  Re-run with
  escaped-pipe protection, every figure is identical: 284 rows; 81 fail, 200 mismatch only, 3 not graded;
  R1 152, R2 95, R3 34, not traced 3; R3 being 21 fails and 13 mismatch-only; and the same seven types.
  **Their own parse had the fault; this chat's indexing is what avoided it.**
- **Lesson.  A caution about method deserves the same check as a caution about a number.**  The right
  answer was to re-run the parse both ways and compare, not to argue from how the code was written.
- **Question 6.9 decided by Garrett, 1 January 2027: 6.9c.**  A follow-on pass of 27 page renders after
  B9 lands, then the 27 R3 rows apply under category approval.  **The protection is not free, as he was
  wrongly told at 6.7, but it is cheap in the right currency**: 27 page renders is roughly a third of B9,
  where 27 decisions is an evening of his time.  Category approval from 6.2 is kept and the rows where the
  register holds nothing behind the statement still get checked.
- **A6 and A7 are now closed for the second time, and this time nothing is misstated.**  6.1 all
  corrections made; 6.2 by category; 6.3 verification first; 6.4 items 126 and 79 confirmed and item 3
  passing; 6.5 the 18 escalated rows folded in; 6.6 the convention narrowed to two pages; 6.7 category
  approval governing the R3 rows; 6.8 the fourth blockage entry approved; 6.9c the 27 checked in a
  follow-on pass.  **Scope: 273 rows and 285 to 289 summary lines.**
