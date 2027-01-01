---
project: Hover Energy
effort: VAWT system requirements and statement of work review
chats: [VAWT SRD and SOW review and version 1.3 update]
updated: 2026-12-31
---

# VAWT system requirements and statement of work review

## 2026-12-31, VAWT SRD and SOW review and version 1.3 update

**Done.**

- Reviewed four documents against one another.  The four are the HE4.5 vertical
  axis wind turbine (VAWT) System Requirements Document (SRD) version 1.2, the VAWT
  Structural Design Statement of Work (SOW), the Microgrid Management System (MMS)
  SRD, and the MMS and Wind Turbine Power Panel (WTPP) Development SOW.
- Garrett stated that the WTPP SOW is the authoritative source for the interface
  signal list.
- The review found five gap categories.  Each is listed below with Garrett's
  answer and what was changed in the SRD as a result.
  1. The Siemens SINAMICS S120 drive and the 1FT7136 permanent magnet synchronous
     motor (PMSM) were treated as to be determined (TBD) in the VAWT SRD while the
     sibling documents treat them as committed.  Garrett's answer: the S120 and
     1FT7136 are a committed decision, and the S120 nameplate is 31.4 kW.  The SRD
     power rating rows, the Section 8 introduction, and the TBD rows in Section 21
     were updated so that the nameplate is stated as 31.4 kW.
  2. The diverter roof shaft connection and the yaw or slew system were
     under-specified.  Garrett's answer: the existing diverter needs no change
     other than connecting the shaft to the diverter roof, and the yaw and slew
     system is committed and needs no change or update.  Garrett asked what SRD
     updates, if any, would make each point clearer.  Claude added definitions for
     "Diverter roof" and "Yaw / slew system" in Section 3, widened the "Upper
     bearing / top shaft support" definition to include the diverter roof
     connection, and updated the Section 6 upper shaft support row and
     requirement VAWT-RA-009.  Garrett did not separately approve this wording.
  3. The VAWT SRD signal tables were narrower than the WTPP SOW interface list.
     Garrett's answer: the WTPP SOW is the authoritative signal list.  Sections 14
     and 16 gained local or remote mode status, emergency stop chain healthy
     status, and drive direct current link voltage, current, thermal loading, and
     cabinet temperature.  The Section 14 introduction now names the WTPP SOW as
     authoritative.
  4. Three standards that appear in the governing SOW's Appendix A were missing
     from the SRD.  Garrett's answer: incorporate the standards in the SOW into the
     SRD.  Three rows were added to the Section 5 standards table: Occupational
     Safety and Health Administration (OSHA) and local safety requirements, Institute
     of Electrical and Electronics Engineers (IEEE) 2030.7 and 2030.8, and American
     Institute of Steel Construction (AISC) 341.  Reference item 14 was added to
     Section 23.  The baseline standard in the SRD remains International
     Electrotechnical Commission (IEC) 61400-2.
  5. The roughly 30 kW power class placeholder in Section 6 conflicted with the TBD
     in Section 21.  Garrett's answer is the same as for the first category, a
     31.4 kW nameplate.  The Section 6 power rating row and the Section 21 rows for
     rated power and for generator and drive data were narrowed.  The VAWT-EL-002
     note was also updated.
- Garrett asked what "RTM" means.  It is the Requirements Traceability Matrix.
- Garrett instructed that acronyms be defined inline in the text at first use, not
  in a separate section.  This was applied throughout the SRD.
- The SRD was revised to version 1.3 and delivered to Garrett in the chat as
  `20260715_v1_3_HE4_5_VAWT_SystemRequirementsDoc.docx`.  The version 1.2 upload
  was not modified.  The version 1.3 file was validated and converted to PDF of 40
  pages.  Table of contents page numbers were not regenerated and update on opening
  in Word.
- The version 1.3 file is not stored in this repository or in SharePoint from this
  chat.  No decision has been stated on where it is filed.

**Tried and not kept.**

- Nothing was set aside.
- Not added to the SRD: International Electrotechnical Commission 62443, which
  appears in the MMS and WTPP SOW and not in the VAWT SOW.  Only the standards in
  the VAWT SOW were incorporated, per the instruction.
- A second occurrence of the phrase beginning "for PLC, drive, HMI, SCADA, or
  MMS" was left with its acronyms unexpanded, because the first occurrence defines
  them.

**Where it stands.**

- Two points in the reviewed documents are out of date and supersede what the
  documents say.  Both are recorded in `hover-energy.md`.
  - The committed drivetrain has moved toward direct drive.  The Siemens SIMOTICS
    T-1FW3208 and the Alxion 800STK4M are both live and neither is selected.  The
    SRD version 1.3 statements that the S120 and 1FT7136 are committed, and the
    31.4 kW nameplate derived from them, are therefore potentially stale.
  - The diverter now changes for the HE4.5, with the central shaft extended upward
    through a bearing.  The instruction received in this chat, that the existing
    diverter needs no change other than the shaft connection to the diverter roof,
    is therefore potentially stale, as are the diverter definitions added in
    Section 3.
- All four reviewed documents, and the SRD version 1.3, are potentially stale on
  those two points.  The documents were not changed from this chat, and no decision
  has been made on when or how they are revised.
- Two questions from this effort remain open in `hover-energy.md`.
  1. Whether the diverter roof shaft connection is co-located with the existing
     shroud-top bearing assembly or is a separate structural interface point.
  2. Whether turbine fault code families reference Siemens S120 and 1FT7136 fault
     group nomenclature or remain generic.
- No decision is recorded on how the SRD should be revised for direct drive.  That
  entry is open until Garrett states the choice.
- The project file `hover-energy.md` was not changed from this chat.
