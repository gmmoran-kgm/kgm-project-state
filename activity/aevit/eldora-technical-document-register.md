---
project: Aevit
effort: Eldora technical document register
chats: [Eldora Technical Document Register update]
updated: 2026-12-31
---

# Eldora technical document register

## 2026-12-31, Eldora technical document register update

**Done.**

- The work in this chat ran from 16 November to 3 December 2026 on the Project
  Eldora Technical Document Register.  This section was written on 31 December
  2026.  The register is the Eldora workbook that tracks the contents of the
  project dataroom.  It is not the Master Document Register.
- Source of truth throughout was the laptop copy of the dataroom at
  `C:\Users\garre\OneDrive\Documents\4_Aevit Solutions\202605_Eldora\1_Eldora\`,
  which mirrors a SharePoint site Claude cannot reach.  Google Drive was not used
  as a source.  Markdown extracts of the dataroom sit under `1_Eldora\_Extracts\`.
- Every revision was saved to
  `1_Eldora\00-Project Management\Technical Document Register\` and delivered for
  download.  The revisions ran from Rev4 (16 November) to Rev18 (3 December).
- The baseline was Revision 3, dated 260715
  (`260715_ELD_Aevit_TechnicalDocumentRegister_Rev3.xlsx`, in the same folder),
  which was the newest register when this chat started.  Rev3 was not produced in
  this chat.  It had the Dashboard, Register, and Data Lists tabs and no file
  tracking columns.
- Rev4 and Rev5.  Inventoried the dataroom, matched files to register rows, and
  added file tracking columns.  Answered Ahlatci's five questions of 17 November
  (Ahlatci-owned documents, key documents secured, parties to engage, the ERCOT
  restudy process under Planning Guide Section 5, and critical items beyond EPC
  and offtake) in a Claude Doc.  Rev5 corrected a Rev4 mismatch in which a
  Quarterly Stability Assessment checklist had been matched as a QSE agreement.
- Rev6.  Applied the pasted engineer of record deliverables matrix (EoR-1 to
  EoR-42), adding a 30% Design column and rows 308 to 333 for matrix items with no
  existing row.  Removed the laptop path prefix from 152 cells and removed all
  2,657 hyperlinks to the laptop, at Garrett's instruction.  Filled Current
  Revision (Column H) from revision tables, title blocks, footers, and file names.
- Rev7.  Filled the file and folder columns from the local path column for 18
  rows, and moved 43 Proposed New Rows into the Register at rows 334 to 376.  All
  of these are highlighted neon yellow for Garrett to call out for confirmation.
- Rev8 to Rev13.  At Garrett's direction, deleted the Rev Notes and Proposed New
  Rows tabs and Dashboard row 57, then removed the local path, other copies,
  changes made, last verified, document number, originator document number, and
  document date columns.  Originator reference numbers and document dates were
  folded into Column H first, labeled "Ref:" and "Dated."  Match basis, next
  action, and EoR reference were merged into one Notes column (Column Y).  Fills
  and text colors were normalized to the standard light blue and black.
- Rev14.  Ran a full check of every Register cell.  All 97 unique file and folder
  paths were confirmed to exist on the laptop, and every drop-down value matched
  Data Lists.  Fixed 275 blank 30% Design cells (judgment fills, highlighted),
  three blank priorities (rows 67, 93, and 110, highlighted), stale notes that
  referred to deleted tabs and columns, and conditional formatting that stopped at
  row 308.
- Rev15.  Read the title block of every sheet in the 30% Design Set (58 pages) and
  of EPE Exhibit 3a, and corrected Column H.  Exhibit 3a is Rev 3 (18-Oct-23), not
  Rev 7; the Rev 7 belongs to the later set drawings E601 and E602.  Kimley-Horn
  civil sheets C2 to C6 carry no revision.  E603 to E605 are Rev 3, E401 is Rev 2,
  E402 to E405 are Rev 1, and G001, G101, and E101 are Rev 4.  No "to verify"
  entries remain.
- Rev16 to Rev18.  Removed the "Match basis:" label from 374 notes, added Control
  Room, Module, Project-Wide, Tracker, and Transformer to the Facility Area list
  with a new Column C drop-down, recolored the No and N/A cells in Column M,
  corrected stale Dashboard labels, and deleted the hidden Party Engagement, Key
  Documents Check, and File Inventory tabs.  Rev18 holds three tabs: Dashboard,
  Register, and Data Lists.

**Tried and not kept.**

- Deleting the Document Date and Originator Doc No. columns without first moving
  their contents.  Each was checked against Column H, found to hold information
  Column H lacked, and folded into Column H before deletion.
- Leaving the register's own document numbers (ELD-PKG-NNN, assigned by Claude in
  Rev4 and not taken from the files).  Deleted in Rev10 at Garrett's direction as
  not needed for ongoing support.
- Changing the original Facility Area values that were missing from the drop-down
  list.  Garrett chose to add them to Data Lists instead.
- Removing rows 372, 373, and 376 (SGIA Section 4.4 notice, SGIA amendment, and
  restudy scope), which have no file.  Garrett kept them as required deliverables
  that are not yet produced.
- Openpyxl drops the Status and Priority drop-downs from a file Excel has saved,
  because Excel stores cross-sheet list validation in an extension format.  The
  lists were re-created on every save after Rev14.  Any later script edit has to
  do the same.

**Where it stands.**

- Rev18, dated 3 December 2026, is the current register and is ready to send once
  Garrett confirms the neon yellow call-outs.
- Open for Garrett's confirmation: rows 334 to 376; Columns W and X on the 18
  Low-confidence rows (15, 32, 34, 69, 70, 73, 83, 101, 132, 140, 142, 146, 148,
  172, 177, 185, 197, and 235); the Column M "Yes" entries; priorities on rows
  67, 93, and 110; the corrected Column H revisions; and possible duplicate rows
  340 and 366, which share files with rows 15 and 83.
- Status, Responsible Party, Priority, and the Yes/No columns I to V have not been
  verified by anyone other than Claude.  A review by Discipline was offered and
  not started.
- Garrett said he would clean the older revisions out of the register folder
  himself.
- `aevit.md` already records Rev18 and these open confirmations, so this chat
  produces no project file delta.
