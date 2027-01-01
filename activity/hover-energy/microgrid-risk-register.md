---
project: Hover Energy
effort: Microgrid risk register
chats: [risk register build, Samson merge, and repository restructure]
updated: 2026-12-30
---

# Microgrid risk register

## 2026-12-30, risk register build, Samson merge, and repository restructure

**Done.**

- The register was built from nothing on 15 December 2026 and released as v1.0:
  127 risks across 17 categories, seven tabs, 1,426 formulas, zero formula errors.
  Scope covers the HE4.5 turbine, OEM solar photovoltaic, battery storage, the
  genset, and the MMS, plus the site and delivery scope around them.
- Framing settled before any content was written: one integrated register
  categorized by risk type rather than three parallel documents, scope extended
  through site and delivery, 5 by 5 scoring, Excel in the Hover naming convention,
  inherent and residual and target scored separately, a Hover owner plus a separate
  external party column, RSK-nnn identifiers with category as its own column, and
  scoring against the full build rather than per configuration.
- v1.1, the same day, added regulatory and permitting as a sixth consequence
  category.  It became the governing consequence on 11 risks, all in the
  permitting, authority having jurisdiction, certification, and interconnection
  cluster that the first five categories had understated.
- The risk level is read from the published 5 by 5 matrix by lookup, not from the
  numeric product, so a consequence of 5 at a probability of 2 is not treated the
  same as a consequence of 2 at a probability of 5.  The numeric score is carried
  separately for sorting only.
- `gmmoran-kgm/hover-microgrid-risk-register` was created and pushed on
  17 December 2026.
- v1.2, 18 December 2026, merged the Samson Bienstock risk review
  (`SB_Risk_Register.xlsx`).  Ten of his thirteen rows were not already covered and
  were added as RSK-128 to RSK-137, taking the register to 137 risks.  Four of his
  rows were already covered by RSK-001, RSK-002, RSK-007, and RSK-020 and were not
  duplicated.
- v1.3, 18 December 2026, narrowed RSK-082 from the control system naming decision,
  which is made, to the formal trademark and domain clearance that remains.  The
  selected names are deliberately absent from the register until clearance, so no
  entry needs reworking if a name changes.
- The repository was restructured on 18 December 2026 to the standing Hover
  convention: one canonical filename at the root, the workbook committed, a text
  fingerprint regenerated on every commit, `tools/check_workbook.py`,
  `tools/fingerprint.py`, a `pre-commit` hook, `.gitattributes`, `AGENTS.md`, and
  `CLAUDE.md`.  Tagged `v1.3`, the first tag that can export a dated copy.
- The source of truth was then switched from the text content files to the workbook
  itself, at Garrett's direction, because the remaining work is editing rather than
  building.  `build_register.py` gained a refuse-to-overwrite guard,
  `tools/check_workbook.py` was rewritten to verify the workbook against itself,
  and `content/` was marked historical.
- The rewritten checker was proved against a copy with five deliberate faults
  injected: a wrong consequence score, a level contradicting the matrix, an owner
  absent from the taxonomy tab, a residual raised above inherent, and an em dash.
  All five were caught with precise messages.
- The repository conventions were written up as the project document
  `claude/github-repo-conventions.md`, and the procedure was saved as the
  `hover-workbook-repo` skill.

**Tried and not kept.**

- Having the checker compare every workbook text field against `content/`.  It was
  proposed and accepted, then dropped the same day once Garrett said he would edit
  the workbook by hand.  Every legitimate hand edit would disagree with `content/`,
  so the guard would have refused every commit.  The checker verifies the workbook
  against itself instead.
- Widening the consequence bands to bring the inherent distribution down.  Rejected
  by Garrett: a 4 before mitigation is a 4, and the bands are not adjusted to make
  the register look better.  Recorded as assumption A-11.
- Carrying Samson's probability and severity scores, and his nine-item Tech
  Categories scheme.  His risks were captured; his structure was not.
- Using the energy model figures his file quoted, being a 1.4 building multiplier
  on wind speed, a 1.9 to 2 times shroud boon, 1.6 or 1.3 for arrays, 1.3 for the
  spoiler, and an unshrouded power coefficient of 0.5.  Where they conflicted with
  the current engineering position, the current position was kept, and the risk
  descriptions were written from the technical library review and the CPP
  measurement instead.
- Renumbering the version tags to plain integers to match the performance workbook.
  Rejected because three dated copies were already issued to SharePoint and
  renumbering would orphan them.  The decimal series continues.
- Deleting or moving the three date-prefixed tags.  They are kept, and the README
  records that they cannot export a workbook because it was gitignored at those
  commits.
- Moving the register into a database like the MMS Controls Scenario Register.
  Assessed and rejected on size: 137 rows on one tab of real content against 610
  scenarios across 21 tabs, and a database would reintroduce the generate and
  overwrite machinery just stepped away from.
- Applying the CHEWE and Solo names inside the register.  Garrett confirmed that
  message was informational only, so neither name appears in any entry.
- Inserting the ten new risks thematically.  They were appended instead, so every
  existing identifier stayed stable and the copies already on SharePoint remain
  valid references.
- Bundling template files with the `hover-workbook-repo` skill.  The generic two
  are copied from a reference repository instead, because a half-generic
  `check_workbook.py` or `fingerprint.py` would drift from the repositories that
  define the convention.

**Where it stands.**

- v1.3, 137 risks.  Inherent 21 Extreme, 99 High, 17 Medium.  Residual 39 High,
  84 Medium, 14 Low.  Target 6 High, 91 Medium, 40 Low.
- Governing consequence: energy delivery 37, personnel safety 28, schedule 25,
  cost 18, asset and property 18, regulatory and permitting 11.
- The repository is at `8b33a0e`, pushed and level with origin.  Tags are the three
  date-prefixed ones plus `v1.3`.
- The workbook is the source of truth and is edited in Excel.  The build script
  refuses to overwrite it without `--force`.  The pre-commit hook is installed on
  this clone only, because `.git/hooks/` is not tracked.
- The SharePoint folder `31. Risk Register` holds the dated copies of v1.1, v1.2,
  and v1.3, alongside `SB_Risk_Register.xlsx`.
- Three content questions are open and are flagged inside the entries themselves:
  what the spoiler actually is (RSK-129), and whether a specific concern sits
  behind the drivetrain and active line module entries (RSK-134 and RSK-135).
- The dollar and duration bands in the consequence scale are unconfirmed against
  Hover thresholds (assumption A-02).  Garrett is reviewing them.  When they are
  set, the cost, asset, and schedule scores across all 137 rows need a pass against
  the revised bands.
- Owners are discipline and function names rather than named individuals
  (assumption A-05), and need mapping to the real organization before the register
  is issued for action.
- No component-level failure mode and effects analysis has been performed
  (exclusion E-02).
- Garrett is reviewing the register offline and will return with edits and
  comments.  Nothing is blocked on this chat.
