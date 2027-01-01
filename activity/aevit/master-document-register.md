---
project: Aevit
effort: Master document register
chats: [Chat 1 - Master Document Register review, v9 to v11, and overview presentation]
updated: 2026-12-31
---

# Master document register

## 2026-12-31, Chat 1

**Done.**

- The Master Document Register (MDR) is the Project Eldora workbook that tracks
  every document required from development through decommissioning.  It covers
  solar and storage scope in ERCOT.  It is not the Technical Document Register,
  which tracks the dataroom contents.
- Reviewed the original v8 workbook (493 rows, 17 sheets) and the Independent
  Engineer (IE) benchmark report on the Power County and Kawailoa wind facilities.
  Produced v9, v10, and v11, each delivered for download.
- v9.  Corrected 80 Document IDs: ENVI to ENV (30), CIVI to CIV (2), ENGI to ENG
  (4), FIN-COMM to FIN-FIN (40), LAND-REAL to LAND-LAND (2), ELEC-PROC to
  PROC-PROC (1), and SUB-ELEC-DWG-0001 to ELEC-ELEC-DWG-0007 (1).  Removed the
  Deliverable Type column.  Blanked the unused Low priority and SUB package code
  in Data Validation.  Added 28 documents (ERCOT, gen-tie, HSE and ITP, NERC CIP,
  commissioning, O&M training, and Volume G as-builts).  Removed seven v8 working
  tabs.
- v10.  Added 20 documents after Garrett's answers: no federal land, no formal
  consultation started, no structure over 200 feet above ground level, and
  possibly multiple landowners.  The additions cover the landowner lease index and
  lease placeholders, conditional habitat conservation plan and incidental take
  permit documents, the avian and bat protection plan, the mitigation monitoring
  and reporting program, the final stormwater pollution prevention plan, and the
  structural life assessment.
- v11.  Deleted six true duplicates (COMM-COMM-LOG-0001, COMM-COMM-CERT-0001,
  COMM-COMM-CERT-0002, IX-IX-AGR-0002, IX-IX-STDY-0001, FIN-FIN-RPT-0006),
  renumbered the affected series so no number is skipped, and added clarifying
  notes to the legitimate pairs.  Result: 535 rows, no duplicate IDs.
- Gap review of v11.  The 0001 to 8999 series has no skipped numbers in any
  series.  Gaps in the 9001 to 9999 series are cross-type sharing or unpopulated
  IE benchmark slots.
- Built a 15-slide overview presentation of v11, first in color and then, at
  Garrett's request, in a plain format with no colors or shapes.
- v11 statistics, read from Garrett's own v11 copy: 372 rows in the 0001 series
  and 163 in the 9001 series; 17 package codes; 10 turnover volumes (A to J);
  priority Critical 45, High 202, Medium 288.

**Tried and not kept.**

- Saving the workbook through openpyxl without restoring validation.  openpyxl
  warned that the Data Validation extension is not supported and will be removed.
  The Technical Document Register effort found the same defect: cross-sheet
  drop-down lists are lost on save.  Whether the MasterDocRegister drop-downs in
  v9, v10, and v11 were lost has not been checked.
- The colorful presentation.  Garrett liked the content and rejected the format.
- Two near-duplicate pairs listed under "True Duplicates" were not actioned and
  this was not said at the time: FIN-FIN-CHK-0001 with FIN-FIN-CHK-9010, and
  FIN-FIN-REG-0001 with FIN-FIN-REG-9011.  They remain in v11.

**Where it stands.**

- v11 (535 rows, dated 3 June 2026 in the file name) is the current MDR and is
  with Garrett.  The overview presentation (plain format) was delivered and Garrett
  has not commented on it.
- Open, and not yet told to Garrett as a list:
  1. Drop-down validation on the MasterDocRegister sheet may have been removed by
     the save process.  Check in Excel and restore if missing.
  2. Every data cell was rewritten with a fixed font and no text wrapping, which
     may differ from the formatting Garrett had.
  3. The Dashboard "Total documents" cell was overwritten with a typed value in v10
     and v11 and may have replaced a formula.  The version note text was also
     replaced.
  4. The MasterDocRegister_bkup sheet in Garrett's file was deleted in v11 without
     asking.
  5. The two near-duplicate pairs above need a decision from Garrett.
  6. The v11 Change Log count is wrong in places: notes were added to about 24
     documents, not 28; there are 7 legitimate groups covering 16 documents, not
     15 pairs; and slide 4 says 11 Change Log entries while the log has 15.
  7. Slides 4 and 13 of the presentation state v1 to v7 and v8 document counts
     that are not supported (v8 had 493 rows), and describe a v11 Change Log tab
     and 10 tabs, while Garrett's v11 has 9 sheets and no such tab.  The Review
     Matrix, Required Document Sets, and Lifecycle Matrix descriptions were never
     verified against their content.
  8. Several Source and Note cells in v10 and v11 name the IE firm and the
     Power County and Kawailoa report, with table references.  These were not
     verified, and naming a third-party report in the register may raise a
     confidentiality question.
  9. In v9 the three new as-built drawings were numbered ENG-ENG-DWG-9016 to 9018,
     which conflicts with the presentation statement that the 9001 series is the
     IE benchmark import.
  10. Renumbered IDs were not searched for in Notes, Source, and Superseded By
      text.  Change Log dates all read 2026-06-03.
- Suggested, not decided: rebuild the v11 deliverables from Garrett's own file with
  validation restored, and correct the presentation.  Garrett has made no decision
  on either.
- `aevit.md` already records v11 and the overview presentation, so this chat
  produces no project file delta.  The open items above are not lifted into it
  until Garrett decides them.
