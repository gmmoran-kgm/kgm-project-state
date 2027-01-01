---
project: Hover Energy
effort: Hover Digital Twin siting tool
chats: [hover digital twin marketing tool, dashboard and workbook curve integration]
updated: 2027-01-01
---

# Hover Digital Twin siting tool

## 2027-01-01, dashboard and workbook curve integration

This effort spans two chats.  The earlier one, "Hover digital twin marketing
tool" of 2 December 2026, wrote no section, because this file did not exist
until now.  Its work is visible only in the repository's own history and in
`CHANGELOG.md` there.  Nothing below should be read as a record of that chat.

**Done.**

- **What the tool is.**  An internal sales-engineering siting tool that places
  Hover HE4.5 vertical axis wind turbines and photovoltaic modules on a
  building roof, then estimates annual energy, the share of the building load
  covered, and the effect of a battery energy storage system and an optional
  genset.  The intended user is a Hover salesperson or sales engineer scoping a
  prospect's rooftop, not a customer and not an analyst.  It is a screening
  tool and says so on its own face.

- **Architecture decision, 5 December 2026: the tool stores no power curve of
  its own.**  It carries the Performance Curves workbook's own electrical
  column, Perf Curves column P, as `M.HE45_ELEC`, and reads it as the source of
  truth for turbine performance.  The decision replaced a three-stage
  parametric reconstruction built from the aero column and editable loss
  coefficients.  That reconstruction was wrong in three ways the workbook found
  rather than the tool: a two-parameter fit cannot represent the generator's
  two-dimensional torque and speed lookup, the workbook's column J had ignored
  the generator torque envelope above rated, and the tool held its curve flat
  above rated where the machine does not.  The parametric chain survives for
  one purpose only, which is that an operator editing a drivetrain loss in the
  Engineering view leaves nothing else to rebuild from, and that path states in
  the report that it is a reconstruction.

- **Consequence of that decision, recorded as a consequence and not as a
  separate choice.**  Reading the workbook means inheriting whatever basis the
  workbook carries, including the unresolved one.  The workbook's single-unit
  rotor power coefficient, cell B25, is 0.90, described in the workbook's own
  build-up as a theoretical ceiling at the exit plane rather than a measurement
  or a CFD result.  The only measurements of this machine, CPP 21796 Phase II,
  put the peak near 0.20 on the same reference, which is shaft power over
  0.5 x rho x D x H x U^3 at free stream.  The workbook holds both values with
  a basis selector and has left the selector on the legacy basis pending
  review.  The tool therefore publishes yields resting on 0.90 and has no say
  in the matter, because it reads rather than decides.  The gap is 4.4 to 1 on
  the coefficient and roughly 10 to 1 on annual energy at a 5.31 m/s site,
  since the drivetrain's parasitic floor does not scale down with aero power
  and the electrical cut-in moves from 5.0 to 8.5 m/s.

- **Wind work in this chat: roughness class selection from the pack.**  The
  method selected was selection rather than rescaling.  The pipeline now writes
  `wind.byClass` into every site pack, one entry per Global Wind Atlas
  roughness class, being 0.0, 0.03, 0.1, 0.4, and 3.0 metres, each carrying the
  same per-height table of twelve-sector Weibull A, k, and frequency that
  `wind.byHeight` carries for the selected class alone.
  - `usableByClass(byClass)` takes the array from the pack and returns only
    those classes whose every level is complete at twelve sectors with positive
    A and k and a frequency rose that sums above zero, or null when none
    qualifies.  A half-usable class is dropped rather than half-applied,
    because a roughness switch that partly worked would move the headline yield
    for a reason nobody could trace.
  - `selectRoughness(z0)` takes a roughness length matching one of those
    classes.  It restates the loaded climate at that class directly from the
    pack, with no rebuild of the pack and no API call.  It returns true when
    the class was found and applied, and false otherwise, leaving the climate
    untouched so that the caller falls back to the previous behaviour.  On
    success it replaces the reference climate with that class's normalised
    frequency rose, A, and k at the reference height, carries that class's full
    per-height table through for hub interpolation, and moves `packZ0` to the
    selected class so that the roughness mismatch warning correctly stops
    firing.
  - Measured effect at Nestle Dunkirk: 3.70 m/s at 10 metres on the 0.4 m
    urban class against 5.31 m/s on the 0.03 m open-country class.
  - Before this, the roughness control moved only the log-law fallback shear,
    so a pack built at 0.4 m stayed a 3.70 m/s site however the terrain was
    described, and all the tool could do was warn.

- **The hub-height interpolation is older than this chat and was not its
  work.**  `M.climateAtHub(refClimate, byHeight, zHub, z0, refHeightM)` came in
  with the repository's initial commit.  It interpolates Weibull A and k
  log-linearly in ln(height) between the two Global Wind Atlas levels either
  side of hub height, sector by sector, does not interpolate the frequency rose
  but carries the reference-height rose up, and returns the hub climate plus
  the method used, which is one of interpolated, logLaw, or held, the bracketing
  heights, and a note naming them.  It is recorded here only because the
  roughness work sits on top of it and the two are easily confused.

- **Commit authorship.**  Commits in `C:\github\hover-digital-twin` are now
  authored as `garrett.moran@kgmconsultants.com`, set in the repository's local
  git config on 20 December 2026 per Garrett.  Thirty-two commits carry the
  older `garrett@kgmconsultants.com` and were deliberately left under it.  One
  detail of that statement does not match the history and is recorded here
  rather than smoothed over: the two addresses are interleaved rather than
  split at a date.  The older address appears on commits dated 3, 4, 5, 7, and
  20 December, and the newer address appears on commits dated 3 and 4 December
  as well as 27 and 30 December.  The cause is that chat-side commits were made
  with explicit `-c user.email=garrett@kgmconsultants.com` flags, because the
  Linux side had no git identity at the time, while commits made on Windows
  used whatever the config held.  The local config now resolves on the chat
  side as well, so a chat-side commit that passes no `-c` flags picks up the
  new address by itself.  Any future session that copies the old `-c` incantation
  will keep writing the old address regardless of the config.

- **Repository state at the time of writing.**  Branch `main`, latest commit
  `ed3d399 docs: say who pushes, and when`, dated 30 December 2026.  Three
  commits are unpushed: `ed3d399`, `f89f381 docs: replace the staged-files
  check with a command that works`, and `9c2c71b docs: close the broken code
  fence and add a Push policy section`, all dated 30 December 2026.  Working
  tree clean.

**Tried and not kept.**

- Building the electrical curve in the tool from the aero column and a
  parametric three-stage loss chain.  Carried from the start of the tool until
  5 December 2026, then replaced by reading column P, for the three reasons
  above.  A later chat should not reintroduce a locally computed curve.
- Fitting the generator loss to the workbook's two-dimensional table by least
  squares on the loss itself.  That fit read 3.8 per cent high on annual energy
  at a 6 m/s site, because the loss error that matters is concentrated at low
  power where most of the energy sits.  The workbook's energy-weighted refit was
  taken instead, and then superseded entirely by reading column P.
- Treating the declining branch above rated as real machine behaviour.  Adopted
  on 5 December and retracted the same day on the workbook's own correction:
  the rotor makes more torque than the generator can absorb at every point on
  that branch and accelerates away rather than settling, so the machine has no
  stable operating point above roughly 13.5 m/s.
- Dropping the energy above 13.5 m/s from the total.  Offered and declined.
  Garrett's decision on 5 December 2026 was to keep it in the total and label
  it unresolved, because dropping it before a high-wind strategy exists would
  understate a machine that may yet have one.

**Where it stands.**

- The tool is at v0.41 and is published as a private Claude artifact, visible
  to Garrett alone.  Nothing has been shared with a colleague.
- Two suites pass: 224 model checks and 171 browser checks, zero failures.
- Garrett is reviewing the dashboard and has not yet returned comments.  That
  review is the next input this effort is waiting on.
- The unresolved power coefficient basis is the largest open exposure in the
  tool and is not disclosed anywhere in its output.  An interim disclosure was
  drafted and deliberately not added, on Garrett's instruction of 5 December
  2026 that the question belongs to the workbook effort and the tool should
  follow whatever B25 becomes.
- `AGENTS.md` in the tool repository carries a stale entry.  Decision 1 under
  "Decisions already made" still describes the power curve as column M of the
  May workbook, rated 31.4 kW, cut-in 3 m/s.  The current values are column P
  of workbook v11, rated 26.92 kW at 13 m/s, and cut-in 5 m/s.  Garrett is
  revising that file in another chat as of 26 December 2026 and asked that it be
  left alone here.

**Open questions.**

- Does the chat "Digital twins for EV batteries" of 8 December 2026 belong to
  this effort, or is it a separate one-off?  It summarized Samson Bienstock's
  2023 literature review on digital twins for electric vehicle systems, and it
  has no obvious tie to the siting tool beyond the shared term "digital twin".
  Put to Garrett on 1 January 2027 UTC and not yet answered.  No chats entry and
  no section has been created for it either way.
