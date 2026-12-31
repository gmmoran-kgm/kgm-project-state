---
project: Aevit
effort: Dark fiber and FiberLight research
chats: [Dark fiber and FiberLight research]
updated: 2026-12-31
---

# Dark fiber and FiberLight research

## 2026-12-31, Chat 1

**Done.**

- Work in this chat ran from 11 to 15 December 2026, researching dark fiber and
  FiberLight for the Eldora communications path, following the 8 December Austin
  Energy coordination call.  This section was written on 31 December.
- Produced the memo "Dark Fiber and FiberLight: Eldora Communications Path
  Research" as a Claude Doc at
  https://claude.ai/artifact/LqdKnmrbfUVRdy8DHFEvmf, carried from revision 10 to
  revision 75.
- Researched and recorded dark fiber against lit service, the indefeasible right
  of use against an operating lease with published rate ranges, optical ground
  wire (OPGW) against all-dielectric self-supporting cable (ADSS), and the
  latency and asymmetry limits that protection schemes impose.
- Built the FiberLight company profile, and a list of other dark fiber providers
  to approach for estimates.
- Established the route from the dataroom.  Existing circuit 3124 runs 19.31
  miles between CenterPoint Energy's Hillje Substation and STP Substation.  The
  Hickl Road switchyard cuts in 12.81 miles from Hillje, creating circuit 3138 at
  12.81 miles to Hillje and circuit 3124 at 6.89 miles to STP.
- Resolved the coordinates of all three terminals on 15 December.  Hillje at
  29.0273 N, 96.2354 W.  Hickl Road 3140 bay at 28.880926 N, 96.114628 W, and
  3124 bay at 28.880651 N, 96.114627 W.  STP at 28.8019 N, 96.0510 W.  Taken
  from the 2 October 2026 PLS-CADD model and the project Power Lines GIS layer,
  cross-checked against the Facility Study segment lengths and agreeing within a
  quarter mile on every segment.
- Confirmed from the Facility Study that the scheme to be upgraded at Hillje and
  STP is a communication assisted tripping scheme, which is pilot protection and
  not line current differential.
- Confirmed from the PLS-CADD model that the existing shield wires are 7 No. 8
  alumoweld, so no OPGW is in place today.
- Recorded the grounding gap raised by Nestor Castillo.  OPGW serves as both the
  communications path and the shield wire, while dark fiber and ADSS carry
  communications only.
- Recorded the cost allocation tension between SGIA Section 8.2 and Section 5.5.F
  with Exhibit C 6.F, and the 12 December Jackson Walker counsel packet position
  that the cost terms keep the fiber with Austin Energy under Sections 4.1.A and
  8.2.
- Computed route cost benchmarks of 200,000 to 250,000 USD per route mile from
  the West Texas and Austin SH 130 comparables, giving 3.94 to 4.93 million USD
  for 19.70 miles against Austin Energy's 3,041,422 USD transmission portion.
- Swept the Aevit Google Mail account and the Granola meeting record back beyond
  the recent week, and folded the findings in, including the 14 December internal
  call.
- Delivered the memo as a Word file, a redline against the original version, and
  a PDF of that redline, rebuilt at each revision.  The final redline carries 500
  tracked changes.

**Tried and not kept.**

- Searching the connected Microsoft 365 mailbox for Eldora correspondence.  It is
  bound to gmoran@hoverenergy.com and holds no Eldora mail.  Aevit mail is in
  Google Mail.
- OR syntax in the Outlook search, which returned irrelevant results.  Single
  term searches were used instead.
- Attributing the rejection of power line carrier to AEP.  The 8 December email
  attributes the OPGW-primary preference to CenterPoint, so the guess was
  withdrawn and the options table corrected.
- Treating line current differential, at roughly 5 ms latency and under 0.5 ms
  asymmetry, as the governing constraint.  The Facility Study specifies
  communication assisted tripping, whose allowances are looser, which materially
  weakens the asymmetry and reroute objections.
- The pure build-to-suit reading of Austin Energy's proposal.  Superseded on 14
  December by the hybrid, under which FiberLight leases what it already holds on
  the route and builds only the gaps, at roughly one mile at each of three gaps.
- British English throughout the first version of the memo.  Nineteen instances
  were corrected, and a spelling scan was added to every export check.
- Hand transcribing the first Word export as base64.  One character was wrong and
  the file failed its CRC check.  Later exports returned the binary directly.
- Parsing the PLS-CADD KML with an XML parser.  The file is not well formed, and
  text parsing was used instead.

**Where it stands.**

- The memo is at revision 75.  The clean Word file, the redline, and the redline
  PDF were delivered from that revision.
- The terminal coordinates found on 15 December were not folded into the memo's
  route table, and the redline was not rebuilt afterward.  That remains open and
  is already recorded in `aevit.md`.
- The grounding question gates the whole dark fiber option, and had not gone to
  Austin Energy as of 14 December.  Nestor Castillo said on that date that from a
  technical standpoint the dark fiber may not be feasible.
- A call to FiberLight was planned for the morning of 15 December, with a
  non-disclosure agreement expected first.  Its outcome is not recorded in this
  chat.
- The question to put to FiberLight is a gap build estimate rather than a full
  route build, with right of way and permitting separated from construction.
- The redline generator written for this work, which produces true
  WordprocessingML tracked changes by diffing two Word files at block and word
  level, was built in the session's cloud container and does not persist.  It
  would have to be rebuilt, or moved into a repository, to be reused.
