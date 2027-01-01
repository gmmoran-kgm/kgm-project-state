---
project: Hover Energy
effort: Controls scenario register
chats: [microgrid controls register scenario review]
updated: 2026-12-30
---

# Controls scenario register

## 2026-12-30, microgrid controls register scenario review

This chat started with the review of register v10.0 and predates this repository, so
this first section covers the December 2026 work.  The document of truth is
`mms_register.db` at the root of `hover-controls-scenario-db`.

**Done.**

- A category-by-category review of the database, requested by Garrett as every data
  point.  Each finding is reported, Garrett decides, a backup is taken, the change
  is applied, `check_integrity.py` is run, and the batch is committed.
- The database moved into the repository root on 21 December 2026 and is tracked in
  git with a text dump in `fingerprint/`.
- Round 1 of 22 December, `bb32600`: a success path out of state S5 added to 415
  scenarios that could only exit to fallback, wrong equipment corrected, and
  command wording removed from 136 scenarios that do not issue commands.
- Round 2, `9adc9de`: 13 emergency scenarios raised to involvement level 3, seven
  logic corrections, and the resource scope of 095, 103, 105, and 495.
- Round 3, `0f7983b`: the grid-forming basis, controlled equipment completed on 41
  scenarios, lead logic patterns corrected on 35, and recovery criteria replaced on
  25 MMS scenarios.
- Tags `toolkit-v19` and `toolkit-v20`: eight register rules now run in
  `check_integrity.py`, and the Design Basis tab carries the new grid-forming basis.
- Two rules from Garrett recorded in the register as assumptions: MMS command
  authority (V16-A05) and grid-forming sources (V16-A06).  Two open items added:
  wind hardware confirmation (OI-012) and the scope of genset-formed and
  wind-formed islands (OI-013).
- The original question was answered on 22 December.  The register was not yet
  consistent and correct, existing scenarios needed added logic, and three new
  scenarios are recommended.
- `check_integrity.py` reported 610 scenarios and no structural problems after
  round 3.

**Tried and not kept.**

- Reviewing truncated state text against scenario titles.  It passed text that a
  full reading showed to be wrong.  Read the full text of every field.
- Trusting keyword matches.  Many wrong equipment lists and lead patterns came from
  word matches, such as "generator" read as genset and "cloud" read as solar.
  Every match is confirmed by hand.
- Working in the old SharePoint folder under `25. Controls`.  It is retired and
  holds a stale database.
- Rebuilding from the workbook with `migration/run_all.py`.  It erases content that
  exists only in the database.  It is never run.
- Adding S&C GridMaster content to the tracked database.  It stays out of git under
  the mutual nondisclosure agreement.  A separate internal copy is planned after the
  audit.

**Where it stands.**

- `hover-controls-scenario-db` is at `7db3e24` on branch `main`, pushed and clean.
- The review files are in the `out` folder of that repository, which git ignores:
  `20261222_register_drafts_for_review.xlsx` and three `register_fix*_review` files.
- Seven decisions wait on Garrett.  Nothing below is applied, and each proposal is a
  suggestion.
  - A.  Wording of the first action on nine scenarios (059, 073, 087, 090, 105, 106,
    349, 371, 491), plus five found later (116, 117, 252, 351, 500).  The most
    serious is 351, which isolates the battery that is holding up the island.
    Tab 1 of the drafts file.
  - B.  Three new scenarios, provisionally MG-SCN-611 to 613: loss of the
    grid-forming source while islanded, emergency stop rejected or not confirmed,
    and grid return during a black start.  Tab 2.
  - C.  Island scope, OI-013.  Scenarios 501 to 526 all require a battery, so CFG-03,
    07, 11, and 15 have no island logic.  Proposal: widen 13 scenarios to battery or
    genset, and add seven genset scenarios.  Tab 3.
  - D.  28 MMS scenarios still led by the cybersecurity pattern LRP-20.  Proposal:
    430, 437, 438, 440, 441, 450, 451, and 452 to LRP-15; 442 and 443 to LRP-16;
    432, 433, 435, 436, 459, and 460 to LRP-17; and 426, 427, 428, 429, 431, 434,
    444, 453, 455, 456, 457, and 458 to a new pattern, LRP-24, MMS platform fault.
  - E.  432, 434, 435, 436, 444, and 459 allow automatic recovery although their
    recovery criteria call for an approval.  Proposal: manual reset on all six.
  - F.  30 more lead patterns.  Proposal: 179, 180, 223, 224, 226, 227, 228, 263,
    266, 283, 290, 291, 292, 326, 328, 330, 366, 367, 368, 388, 407, 424, and 532 to
    LRP-17; and 045, 211, 246, 306, 307, 369, and 597 to LRP-13.
  - G.  531 and 536 are set to notification only, but their text commands a stop or a
    derate.  Proposal: involvement level 3.
- "BMS" is ambiguous.  The register uses it for the battery management system, as in
  "BESS BMS/PCS", and for the building management system, as in CFG-16 to 30 and
  states S10 to S18.  Garrett decided on 30 December 2026 to write "battery BMS" and
  "building BMS".  The register change is approved and not yet applied.  It covers
  1,275 distinct text values and the exported column headers that carry the term.
- Smaller open items are listed in the project memory file `tab-audit-progress.md`.
- Workbook v14.5 of 18 December 2026 is the latest export and lacks all changes made
  after that date.  At the end of the audit, v14.6 is exported and tagged
  `register-v14_6`.
