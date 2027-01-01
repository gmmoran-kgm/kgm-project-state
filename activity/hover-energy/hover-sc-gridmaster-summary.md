---
project: Hover Energy
effort: Hover S&C GridMaster summary
chats: [GridMaster capability review and MMS fit assessment]
updated: 2026-12-31
---

# Hover S&C GridMaster summary

## 2026-12-31, GridMaster capability review and MMS fit assessment

**Done.**

- Reviewed the three items S&C Electric supplied on 17 December 2026, held in the
  Engineering SharePoint folder `32. S&C Grid Master`: the Grid Enablement and
  GridMaster overview presentation of April 2026, the Path to Resilience microgrids
  handout of 20 March 2026, and the transmittal message.
- Reviewed S&C's published product literature alongside them, which carries most of
  the technical content the supplied material does not: Specification Bulletin
  1025-31, Descriptive Bulletin 1025-30, Instruction Sheet 1025-530, Educational
  Material 180-4502, Case Study 180-1076, and the GridMaster product page.
- Produced the assessment document, version 1.0 of 17 December 2026, seventeen
  pages in eleven sections, classified Hover Energy internal.  It is written to
  `32. S&C Grid Master` as `20261217_v1_0_SC_GridMaster_MMS_Assessment.docx`.
- Scope was agreed with Garrett before writing: a Word file into that folder, an
  internal Hover evaluation rather than anything shareable with S&C, architecture
  level rather than a register mapping, and GridMaster alone with no comparison
  against other controller paths.
- The document records nine findings, twenty-three questions for S&C grouped for
  sending, and seven recommended next steps in the order they should be carried
  out.
- On 19 December 2026 the Hover mailbox and the Granola meeting record were
  searched for specifics on how GridMaster's control logic is accessed and updated.
  The 14 December 2026 call with S&C answered most of what the published literature
  could not, and the Granola note for it carries forty-two screen captures of the
  live demonstration.
- Four open questions in the assessment document closed as a result, two became
  sharper rather than closing, and one was untouched.

**Tried and not kept.**

- Reading the April overview presentation by text extraction alone.  The slides
  that carry the configuration model are images, so the relevant pages were
  rendered and read as images instead.  Anyone returning to that deck should do the
  same rather than trusting extracted text.
- Treating S&C's published figure of more than two thousand control points
  processed every two seconds as a scan rate.  It is an aggregate across their
  whole project portfolio and establishes nothing about a single system.  The
  document says so rather than quoting the figure as a specification.
- Recording the Ameren Illinois reference capacities as given.  Three S&C documents
  state three different figures for that site, so the document carries a caution
  about reusing their published reference capacities rather than a number.
- Writing the assessment as a comparison against the other controller paths already
  in play.  Garrett scoped it to GridMaster only.
- Mapping the MMS Controls Scenario Register against the GridMaster configuration
  model in this effort.  Deliberately deferred: Garrett wants it done next, as its
  own piece of work.

**Where it stands.**

- Version 1.0 is delivered and sits in `32. S&C Grid Master` on the laptop.  No
  version 1.1 has been written.
- A version 1.1 was offered on 19 December 2026 to fold in what the 14 December
  call answered.  Not yet taken up.
- The decisive next step is unchanged and is step one of the document's own list:
  map the MMS Controls Scenario Register against GridMaster's configuration model,
  and do it before any commercial discussion.  That needs the register repository
  in reach, which this chat did not have.
- The sharpest unresolved item with S&C is whether a documented schema exists that
  Hover could author against.  Without one there is no automated path from the
  register into GridMaster.
- Three technical matters remain open and none can be settled from published
  material: how a vertical axis wind turbine is represented in the device model
  beyond the element existing, whether an island formed by the battery storage
  alone with no rotating generation is supported, and the supervisory decision loop
  period as distinct from the device polling interval.
- Hands-on training is on offer from S&C and has been discussed but not scheduled.
- No decision has been made on whether GridMaster is adopted as the supervisory
  layer of MMS 2.0.  That line in `hover-energy.md` is still correct.

**Held outside this file.**

- The substance of the 14 December 2026 call is covered by the mutual
  nondisclosure agreement between Hover Energy and S&C Electric, and
  `hover-energy.md` records that GridMaster content stays out of git.  The
  commercial terms, the ownership position, and the internals of the configuration
  model shown in that demonstration are therefore deliberately not written here.
- They are in the Granola note for that meeting, in the assessment document, and in
  `32. S&C Grid Master`.  A later chat picking this effort up should read the
  document first and the Granola note second.
