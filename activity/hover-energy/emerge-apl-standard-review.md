---
project: Hover Energy
effort: EMerge Alliance Analog Power Link standard review
chats: [mga redline and v0.2 review comments]
updated: 2027-01-01
---

# EMerge Alliance Analog Power Link standard review

## 2027-01-01, mga redline and v0.2 review comments

Written 1 January 2027 UTC.  The work it records ran from 10 to 18 December 2026
in a single chat.

A separate chat titled "Microgrid Gateway Adapter review", of 18 December 2026,
belongs to this effort but produced no review work.  It only located this chat,
so it has nothing to record and is not listed in `chats:`.

**Done.**

- Naming history, which is the trap for a later chat.  The document began as
  "Microgrid Gateway Adapter, MGA", authored by Gene Krzywinski of EiQ Energy and
  retitled by Jena Coffie of EMerge Alliance.  It then became the Analog Power
  Link (APL) standard.  Clause 4 of the first draft still carried both names, and
  one recommendation returned to the committee was to settle on a single name.
  Searching for either name alone will miss half the record.
- Whether the naming is settled: not settled, on this record.  Version 0.2 carries
  the question as addendum item U-1, with the editor proposing that APL is the
  standard and the dc link while the MGA is the port device at each microgrid.
  Hover's returned comments supported that proposal.  Nothing in the mailbox
  records what the committee decided at the 18 December meeting.
- First draft reviewed: `Microgrid_Gateway_Adapter___MGA_20261016.docx`, four
  pages, authored by Gene Krzywinski, last modified by Jena Coffie on 4 December
  2026.  A scoping outline rather than a standard, carrying about ten unresolved
  questions marked inline.
- Redline deliverable for that first draft, attributed to Garrett Moran, P.E.:
  123 tracked insertions, 30 tracked deletions, one fully deleted bullet, and 11
  new margin comments.  The document grew from 112 to 160 paragraphs.  Filename
  exactly as written:
  `20261210_v1_Microgrid_Gateway_Adapter_MGA_GMoran_Redline.docx`.
- That redline corrected five standards citations, deleted ANSI C84.1 as
  inapplicable to a dc bus, added seven standards, and introduced new clause
  content on source classes, auxiliary loads, voltage-setting eligibility,
  rooftop installation, bus stability, an MGA state model, and conformance.
- Version 0.2 reviewed: `APL Standard Rev 0.2 Merge Draft (APL + MGA)
  2026-12-18.pdf`, 46 pages, edited by Brian Patterson, Chairman of EMerge
  Alliance, circulated the morning of 18 December 2026 for the committee meeting
  at 2:00 pm Eastern that day.  It merges the APL Rev 0.1 draft, the MGA
  document, Bruce Nordman's comments, and Hover's 10 December redline, and ends
  with an addendum of 33 unresolved items, U-1 to U-33.
- Hover's redline was incorporated in full into version 0.2.  All 11 comments and
  every substantive edit were accepted, several becoming new clauses: 6.3 to 6.5,
  8.2, 8.4, 9.3, 12.9, 14.4, and Clause 17.  No item was omitted or reversed.
- Substantive findings raised against version 0.2, returned as proposed new
  addendum items:
  - U-5 grounding, the sharpest of them.  Version 0.2 favors an unearthed (IT)
    architecture at 9.6.3 and again in the stray-current corrosion note at
    9.13.5.  If unearthed is adopted, IEC 62053-41 falls outside its own scope,
    which covers two-pole networks with one pole connected to earth.  That leaves
    ANSI C12.32-2021 as the only normative dc revenue metering standard in Clause
    3, and its applicability to unearthed systems has not been confirmed by
    anyone.  The standard would then have chosen a grounding architecture with no
    confirmed revenue metering standard, and metering is the commercial basis of
    the whole transaction model.  Proposed as U-34, to be confirmed before the
    grounding vote closes.
  - U-2 and U-3 voltage class.  The 3 percent voltage drop limit of 7.4, the
    capacity to 350 kW of 7.5.1, and the 3000 foot distance of 10.1 cannot be met
    together at the lower voltage class.  At 800 Vdc and 3000 feet, 350 kW needs
    conductor larger than 500 kcmil; at 1400 Vdc it needs 500 kcmil.  Computed
    from those clause limits using a copper resistivity of 1.724 x 10^-8
    ohm-meter at 20 degrees C.  Proposed as U-35, against the suggestion to drop
    the top voltage class.
  - Sixteen requirements written in normative voice but addressed to the
    committee rather than to an implementer, which no product can be tested
    against under the newly added Clause 17: 2.3.3, 7.2.8.1 to 7.2.8.4, 8.3.3,
    8.4.2, 8.5.1, 8.6.3, 8.6.4, 9.3.1, 10.3.1, 10.4.2, 10.8.2, 10.9.4, and
    11.6.1.  Several originated in Hover's own 10 December redline, which the
    returned comments acknowledge.  Proposed as U-36.
  - Responsibility for absorbing resource variability.  Clause 6.3.1 as drafted
    requires every variable-source MGA to self-firm with storage or curtailment,
    which puts a battery or curtailment at every wind or solar MGA.  Proposed as
    U-37.
  - APL segment rated power and capacity enforcement.  The draft states no
    segment power rating and assigns enforcement to no party.  Proposed as U-38,
    from a comment by Chris Moller of Evonet Energy.
  - Whether Layer 2 carries a management entity of its own or is solely a
    communications medium, which decides where capacity enforcement, scheduling,
    and routing reside.  Proposed as U-39, from Chris Moller.
  - Participation by generation-only and load-only entities, since autonomy is
    not a binary condition and a rooftop wind array with little local load is
    close to a pure generator.  Proposed as U-40, from Chris Moller.
  - Cost recovery, apportionment, transport between segments, and least-cost
    routing, recorded as outside the scope of this edition rather than answered.
    Proposed as U-41, from Chris Moller.
  - Splitting U-7 on transactions per bus into U-7a, concurrent transactions
    between separate ownership domains, retained in scope, and U-7b, a
    single-owner shared backbone with a central energy management system and
    droop, tabled as a separate architecture.  This followed Gene Krzywinski's
    emailed request that the multi-transaction case be tabled.
  - Amending U-10 so that the maximum time to reach zero bus current of 8.6.5,
    the overvoltage band and trip timing of 7.2.8, and the declared bus-port
    capacitance of 6.2.5 are treated as one engineering problem under one owner
    rather than three.
  - Clause 8.3.2 ties voltage-setting eligibility to resource type, barring an
    MGA whose only resource is wind or solar.  The returned comments propose
    tying it instead to the declared source class of 10.9.1, because a microgrid
    combining wind, photovoltaic generation, and storage behind one MGA declares
    a firm source class.  This matters commercially: as drafted, and as
    illustrated by the campus example in Annex C, a wind MGA reads as permanently
    power-mode only.
- Deliverables for version 0.2, both attributed to Garrett Moran, P.E.:
  `20261218_v1_APL_Rev0_2_GMoran_Redline_Comments.docx`, six pages, and
  `20261218_v2_APL_Rev0_2_GMoran_Redline_Comments.docx`, ten pages, which
  supersedes v1.  Version 2 revised the position on U-7 and added four clause
  edits and four addendum items after the emails from Gene Krzywinski and Chris
  Moller arrived that morning.
- The standing obligation, which is the durable part of this effort: Hover's
  redlines are being taken into the standard, and each revision is reviewed on
  Hover's behalf.  That is a recurring commitment, not a one-time task, and it
  continues for as long as Hover sits on the Grid of Grids Interconnection
  Technical Standards Committee.

**Tried and not kept.**

- Converting the version 0.2 PDF to Word so that real tracked changes could be
  applied to it.  Rejected.  The conversion would not match Brian Patterson's
  master document in numbering, tables, or the cyan and yellow highlighting, so
  he could not accept changes into his own file and would have had to re-key
  everything.  A standalone markup document keyed to his clause and U-item
  numbers was produced instead, using his own marking convention of underlined
  and highlighted insertions, red strikethrough deletions, and a [GM] tag on each
  item.  A later chat facing the same problem should not repeat the conversion
  attempt unless the Word source has arrived.
- The sentence "Variability of the local primary resource shall not be presented
  to the bus", written into clause 6.3.1 by Hover's own 10 December redline.
  Withdrawn in the version 0.2 comments as absolute, unverifiable by any test,
  and impossible to fully comply with.  The declared ramp rate in the preceding
  sentence already carries the obligation and is testable.
- Supporting adoption of both deployment profiles as drafted, which was the
  position in the v1 comments document.  Revised in v2 after Gene Krzywinski's
  email, to the U-7a and U-7b split described above.
- Naming Hover hardware in the returned comments.  The bus stability argument was
  written generically, describing the constant-power-load condition without
  naming the Siemens drive architecture.  Hover rotor swept area and nameplate
  figures were also kept out.  Both were raised for decision and no decision was
  given.

**Where it stands.**

- Next revision: a further revision is expected, because version 0.2 was
  circulated for discussion with nothing in it final until the committee agrees.
  No version number and no date have been stated, and no later draft has arrived.
- Next committee date: not known.  The meeting of 18 December 2026 was announced
  as the last committee meeting of 2026.  The committee meets monthly, but no
  invitation for the next meeting is in the mailbox as of 1 January 2027.
- Garrett emailed Brian Patterson on 19 December 2026 asking for the Word version
  of version 0.2.  No reply is in the mailbox.  Until that arrives, a review of
  the next revision faces the same PDF limitation described above.
- There is no record in the mailbox of the version 0.2 comments document having
  been returned to Brian Patterson.  Whether it was sent is not established here.
- The acknowledged weakness of the first pass: roughly a dozen new requirements
  were written as "shall be specified" or "shall be defined" without values,
  including ramp rate, tolerance band, auxiliary allowance, voltage-setting
  handover time, time to zero bus current, impedance masks and stability margin,
  surge withstand, meter accuracy class, time synchronization accuracy, and
  rooftop derating.  They convert open questions into assigned work without
  closing it.  A second pass was offered, to propose a value for each with its
  basis named and marked for confirmation.  That second pass was never run.
- The three deliverable files were produced in the chat session and delivered to
  Garrett there.  They are not held in any repository, and whether they were
  saved into a Hover folder is not recorded here.

**Open decisions, none of them stated by Garrett.**

- Whether to run the second pass at all, and if so whether for every value-free
  item or only for those that do not depend on the grounding and nominal voltage
  decisions.
- Whether the rotor swept area and nameplate figures, and the Siemens drive
  architecture, may be named in material that leaves Hover.
- Which matters more for Hover deployments under U-2: the simpler conversion
  ratio from the turbine drive and storage dc voltages to an 800 V bus, or the
  longer campus runs that the higher voltage class supports.
- Whether to keep or remove the two passages in the returned comments that speak
  in Garrett's voice against his own earlier redline, being the withdrawal of the
  6.3.1 sentence and the acknowledgment that several of the sixteen normative
  voice statements came from Hover.
- Whether to argue that cost recovery and wheeling belong in this edition rather
  than being recorded as out of scope.
