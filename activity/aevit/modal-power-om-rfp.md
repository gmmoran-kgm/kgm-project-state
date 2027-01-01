---
project: Aevit
effort: Modal Power O&M RFP
chats: [Modal OM RFP package]
updated: 2026-12-28
---

# Modal Power O&M RFP

## 2026-12-28, Chat 1

**Done.**

- Work in this chat ran from 19 October to 22 December 2026, on the 19-project
  Modal Power solar portfolio O&M RFP, from bid consolidation through the best and
  final offer (BAFO) package.  The RFP itself and its bidder response workbook,
  dated 18 September 2026, predate this chat and were not drafted in it.
- Built `consolidate_om_bids.py`, which reads each bidder response workbook into a
  single comparison workbook whose main tab, "Comparison vs ACT", compares every
  bid with ACT's current contract, vegetation management included.  Blue text is a
  value copied from a bid; black text is calculated.
- Consolidated the bid workbooks from ACT, NovaSource, RES, QE Solar, CAMS (with
  CSS and Servist), Pearce, RNWBL, and SOLV.  ACT's September 2026 reprice proposal
  was transcribed from its PDF, and ACT's own workbook of 27 October added two ACT
  proposals.  SOLV priced only its three Texas projects.  CES and Deriva were also
  loaded; Deriva submitted a remote operations center proposal, not a full-scope
  bid.  The NovaSource, RES, and QE Solar vegetation options of 2 to 6 November
  were added as separate columns.
- The comparison workbook ran from v1 (19 October) to v13,
  `20261109_ModalPower_OM_Bid_Comparisons_v13.xlsx`, in
  `O&M Bids Comparisons\working_folder\`.  Hand edits were kept exactly as entered
  and listed on its Hand Edits tab.
- Built the Brookfield Request workbook,
  `20261109_Brookfield_Requested_Tables.xlsx`: year-1 base fee and year-1
  vegetation fee for each of the 19 projects, by bid, net of each bidder's
  portfolio discount.
- Built the GHL workbook, `20261109_OM_RFP_Comp_Matrix-GHL_v13.xlsx`: one row per
  bid option, giving year-1 base fee, vegetation fee, mobilization, total, fee
  against the current contract, escalator, dedicated headcount, availability
  warranty, installed base, and material exclusions.
- Copies of the comparison, Brookfield, and GHL workbooks in
  `K-Modal O&M RFP\RFP Docs\O&M Bids\` carry their own version numbers (v11, v9,
  and v9), which do not match the working folder.
- 7 December: Gill Howard-Larsen sent the two Porter agreements to draft from.
  The 2022 Pine Gate O&M agreement (PGR 2022 Fund 8, 26 October 2022), assigned to
  ACT Power Services out of the PGR bankruptcy and lender approved, is the template
  for the Term Sheet.  The 2023 ACT Power Services and Pine Gate O&M agreement
  (13 December 2023), no longer in place, is the template for the Scope of Work,
  with every 2022 scope item kept and the RFP scope added.
- Drafted the Term Sheet to follow the 2022 agreement section by section, and the
  Scope of Work to follow the 2023 Exhibit B-1 numbering and layout.  RFP and
  question-and-answer log data supersede the template text where they apply.  An
  INTERNAL Sources copy of the Term Sheet and an Internal Note recorded where each
  term came from.
- 9 December: first drafts sent to Gill (Term Sheet v5, Scope of Work v6, Internal
  Note v8).  15 December: the baseline set (Term Sheet v6 with its INTERNAL Sources
  copy, Scope of Work v7, Internal Note v10), held in
  `document_updates\1_current_versions\`.
- Drafted the two bidder notice emails, one for bidders not advancing and one for
  bidders advancing to the BAFO stage.  Circulated 10 December to Gill, Mark
  Reusser, and Tomas Hayes; Mark and Gill had no comments.
- 11 December: Garrett sent the not-advancing notice to CES, CAMS, Deriva, Pearce,
  RNWBL, and SOLV, with SOLV confirmed out by Gill that morning.  Garrett sent the
  shortlist notice to NovaSource, QE Solar, and RES.  Gill notified ACT (Kyle
  Cooper) the same day.
- Revised the Term Sheet with Appendix A (Energy-Based Availability Warranty)
  through v26, and Appendix B (Scope of Work) through v20, across review rounds
  from Gill Howard-Larsen and Tomas Hayes on 18, 20, 21, and 22 December.
- Kept a Conflicts and Decisions Log through v34.  It was not shared with Gill.
  Garrett stated on 21 December that it is no longer needed and stays as it is.
- Confirmed that Term Sheet Exhibit I and item 1.10 (prevailing wage) are adapted
  from Exhibit I of the Limewood Agreement (Pine Gate O&M and Limewood Bell
  Renewables, 26 March 2025).  Jennifer Simon Lento (Modal Power General Counsel)
  stated on 22 December that the prevailing wage remedy stays as is for the RFP.
- Changes stated by the client team and carried into the final documents:
  - Class 1 threshold in Tables A-1 and A-2 set to 10%, down from 16.5% (Gill,
    22 December).
  - Credit support in item 37 (7.01) reduced to a parent company guarantee only,
    to match the current O&M agreements (Gill and Jen, 22 December).
  - Availability warranty starts at the Services Commencement Date, not 60 days
    after (Gill, 21 December).
  - Performance bonus capped at 10% of the Project Fixed Fee (Gill's edit, kept by
    Garrett on 21 December).
- Drafted the bidder cover email to match the 11 December shortlist emails, with a
  paragraph stating that the package is not intended to increase prices, that any
  term that would increase price is to be marked up in tracked changes, and that
  all communications go to Garrett.
- 22 December: Garrett accepted the final redlines, removed the version and draft
  labels, and locked tracked changes with a password.  Claude removed the version
  numbers from the file title properties and confirmed by part-by-part comparison
  that nothing else changed.
- 22 December: Garrett sent the package to the shortlisted bidders.  The package
  holds the Term Sheet with Appendix A, the Scope of Work, Exhibit J (Contractor
  HSSE obligations), Exhibit K (ABC policy), and Exhibit L (six IT, OT, and
  cybersecurity policy PDFs).

**Tried and not kept.**

- Keeping the Instructions to Bidders and the Schedule 1 notes as tables in v26.
  Garrett asked for them back as paragraphs to match v25.  As tables, one row was
  too tall for a page and cut off text.
- A redline from the accepted Dec 21 files to the clean v26 and v20 that replaced
  whole strings.  Replaced with minimal diffs, so each change shows only the
  characters that changed.
- A "[Will Revert]" placeholder for credit support.  Not needed, because Asha
  answered through Jen before the package went out.
- Extra lines in the bidder email on the Schedules, a question deadline, and
  sharing answers.  Removed so the email matches the 11 December shortlist emails.
- Applying the title property fix to copies staged before Garrett's last save.
  Caught before anything was overwritten.  Re-stage files immediately before
  writing them back.

**Where it stands.**

- The package went to the shortlisted bidders on 22 December 2026.  The effort is
  paused until bidder responses or new client feedback arrive.
- On 22 December Garrett sent the package to NovaSource, QE Solar, and RES, and
  Gill sent it to ACT (Kyle Cooper).
- The sent emails ask for best and final offers by Friday, 15 January 2027.
- All nineteen projects are operating.  Read from the Term Sheet sent on
  22 December, item 1(d), which says "All nineteen Projects are operating," and
  from Schedule 1, where each of the nineteen per-project status entries reads
  "Operating."  Limewood, Rio Lago, and Old Hayneville reached commercial
  operation in the fourth quarter of 2026, which is why earlier records said
  sixteen.  `aevit.md`, Current state, was corrected to nineteen on 31 December
  2026.  Section 6.1 of the 19 December knowledge transfer document in the
  claude.ai project still says sixteen and is stale.
- Final files:
  `OneDrive\Documents\4_Aevit Solutions\202609_ModalO&M\document_updates\12_dec22_final_updated_versions\`.
  Earlier rounds are in folders 1 to 11 beside it.
- Open, with no decision recorded:
  - Gill asked that item 37 (7.01) match the Limewood guarantee language.  The
    comment was removed from the sent file, but the wording was not changed.
  - Item 31(ix) still refers to a letter of credit under Section 7.01, which no
    longer requires one.
  - Three points held for Gill: the Brookfield wording in the HSSE document, the
    internal title field of the Data Governance PDF, and the "which Owner will
    provide" wording in Exhibits J to L.
  - Square brackets remain: 8 in the Term Sheet and 1 in the Scope of Work.
  - The footers still read "Draft for discussion only."
- The build scripts used in this chat lived in a temporary cloud workspace and are
  not kept.
