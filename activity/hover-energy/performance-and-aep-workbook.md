---
project: Hover Energy
effort: Performance and annual energy production workbook
chats: [weibull wind 8760 generator, weibull v21 release and alxion alternative workbook]
updated: 2027-01-01
---

# Performance and annual energy production workbook

## 2027-01-01, weibull v21 release and alxion alternative workbook

This file did not exist until now, so the earlier chat in this effort, "Weibull
wind 8760 generator" of 28 October 2026, wrote no section of its own.  Its
decisions are recorded under "Where it stands" below rather than as a section,
because a chat never writes another chat's section and that chat is closed.

**Done.**

- Ported the v20 Weibull work forward into Garrett's v18 rebuild and released it
  as v21.  652 cells and 1,303 occurrences were converted from the Rayleigh form
  `EXP(-PI()/4*(x)^2)` to the Weibull form `EXP(-1*((x*$C$42)^$B$42))`, with k at
  `B42` read from the 8760 tab and the gamma factor at `C42` as
  `EXP(GAMMALN(1+1/B42))`.  Row 42 columns B and C were used rather than
  inserting rows, because row 43 begins the drivetrain loss block.
- Verified the port three ways.  Excel recalculated with zero error cells; `B41`
  agreed with an independent Python Weibull integration to 14 significant
  figures; and the `<f>` element count was identical before and after Excel's
  save, which is the signature that no repair occurred.  At k = 2 the Rayleigh
  and Weibull forms coincide exactly, because the square of the gamma function at
  1.5 is pi over 4.
- Corrected roughly fifty cell references that the rebuild had moved, and
  corrected three cell notes that stated falsehoods, including one that claimed a
  Weibull basis while the formula was still Rayleigh.
- Updated the two measured reference values from the corrected quasi-steady
  reduction: `B124` to 0.2004, and `B125` to 0.2215.
- Retargeted `tools/check_workbook.py`, the pre-commit guard, which had
  hard-coded the pre-rebuild layout and failed with a TypeError.  Every address
  it depends on now comes from one named map at the top of the file.  Verified in
  both directions: it reports 641 recomputed values in agreement on the real
  workbook and exits zero, and on a copy with three cells perturbed it fails on
  exactly those three and exits one.
- Committed ec85f1d and 3a23543, and tagged v21.
- Built a second Alternative workbook for the Alxion 800STK4M direct-drive
  machine, alongside the existing Siemens 1FW3208 Alternative.  Its generator
  loss table is fitted to Alxion's published operating points rather than modeled
  from a nameplate, and its rated hold was raised to 47.5 kW, the point at which
  the flat 1,962 Nm torque limit meets the duty.
- Produced the direct-drive generator RFI covering duty, cogging torque in
  newton meters, the efficiency map from 5 to 100 percent torque across 50 to
  250 rpm, and natural-convection rating conditions.
- Cleaned up the v4.4 workbook directory on OneDrive.  Thirty-eight superseded
  files were moved into `0_OLD\`, and nothing was deleted.

**Tried and not kept.**

- Overwriting the repository workbook on an inference about its contents.  On
  14 December the file was judged, from markers in it, to have been replaced with
  a copy of the Alternative workbook, and it was then overwritten with a build of
  its own.  A safety copy had been taken first, so the bytes were restored
  identically, but the judgment was asserted twice more before a cell-by-cell
  comparison settled it.  The lesson recorded here is that a file-identity claim
  is established by comparing cells, not by reading markers.
- The 0.90 single-unit power coefficient, carried from v4.4 through the v17
  lineage.  The rebuild dropped the rounding up to 0.90 and the cell note at
  `B118` records why.
- 48.9 kW as the Alxion rated hold.  The figure was self-referential: it came
  from multiplying 1,962 Nm by a rotor speed that the 31.4 kW schedule produced,
  and raising the rating moves that speed.  At 48.9 kW peak torque reaches
  1,999 Nm, above the 1,962 Nm rating, and annual energy falls rather than rises
  because converter standing loss scales with the rating and is paid in every
  low-wind hour.  47.5 kW was taken instead.
- Dropping the Alxion on over-speed grounds.  The conclusion was drawn that the
  Alxion was the unsafe option; the data showed the Siemens is weaker in the
  speed band where excursions occur, and both candidates stayed.
- The arrest torques and free-running speeds computed on 14 December.  Neither
  reproduces from the inputs recorded beside it.  The arrest torques of 1,871 Nm
  at 15 m/s rising to 5,196 at 25 imply a tip speed ratio of 1.52 rather than the
  2.3 recorded, and the free-running speeds of 415 rpm at 12 m/s rising to 864 at
  25 correspond to a zero-power tip speed ratio of 5.52 rather than the 4.485
  recorded.  Both are retired.
- Adopting 0.60 to 0.67 for the augmented power coefficient.  The case for it
  applied the two-dimensional to three-dimensional correction when comparing
  against the tunnel and omitted it when claiming agreement with the literature,
  which cannot hold both ways.  No replacement value has been adopted.

**Where it stands.**

- Both workbook builds have been on hold since 14 December 2026.  The reason is
  the unresolved augmented power coefficient basis, which sits upstream of the
  workbook.  Nothing in either file is known to be wrong.  The hold lifts when
  the next CPP wind tunnel campaign reports.
- Workbook structure by tab.  `Cover` carries the title, the summary, and the
  change log, whose file version column matches the `_v` suffix used on an
  exported copy.  `Perf Curves UPDATED` carries the inputs, the drivetrain loss
  coefficients, the power curve at rows 51 to 101, the lookup tables below row
  104, the Weibull block, and the AEP table; it produces the power curve and the
  annual energy estimate at `B41`, which reads 33,535.3 kWh for one turbine at a
  6 m/s annual average.  `8760 Calc UPDATED` carries the hourly Weibull series
  and its own independent AEP path; it produces 33,093.0 kWh against the same
  inputs, a difference of 442 kWh, or 1.3 percent, which is the binning
  difference between an hourly series and a binned power curve.
  `Generator_Loss_Table` carries the vendor efficiency data and the derived
  two-dimensional loss table indexed by torque and speed.
- The performance cases the workbook carries, each separately.
  - Case B, the live basis.  Power coefficient at the rotor 1.469689, at cell
    `B33`, marked "DO NOT RE-APPLY".  It is the product of a single-unit rotor
    coefficient of 0.863, the rooftop spoiler factor of 1.3, and the array
    multiplier of 1.31 for six turbines.  Configuration: diverted and arrayed,
    design tip speed ratio 2.3 at `B127`.  This is the value the power curve and
    both AEP paths use, and it is current as of the v21 release of 10 December
    2026.
  - Legacy basis, the Betz limit at the exit plane.  0.863, at `B118`, which is
    16/27 times the exit area over the rotor area.  A theoretical ceiling, not a
    measurement and not a CFD result.  It is 1.3 times the most optimistic CPP
    CFD case and 4.3 times the measured base.  It was carried as 0.90 from v4.4
    through the v17 lineage and the rebuild dropped the rounding up.
  - CPP two-dimensional CFD, fourth design, NACA 0021 at 15 percent solidity.
    0.690 at tip speed ratio 2.00, at `B122`.  Configuration: diverter walls and
    diffuser flaps included in the domain, confirmed 15 December 2026.  Two
    dimensional, so no blade end effects on an aspect ratio of 6.4, no support
    plates, no central shaft, and no vertical pressure relief around the
    diffuser.  No grid-independence study or measurement validation is reported
    in any of the five CPP documents.  From CPP 21796, 4th Simulation Summary,
    30 June 2026.
  - DMST solver, full scale, bare rotor.  0.294, at `B123`.  Configuration:
    full-scale Reynolds number with no enclosure modeled.  Recorded as a bound
    rather than a target, since an enclosed machine should sit above a bare-rotor
    prediction at the same Reynolds number.
  - Measured, 29 in rotor with the larger sidewall gap.  0.2004 at tip speed
    ratio 2.26, at `B124`.  From CPP 21796 Phase II sheet 6, 861 quasi-steady
    samples over 86.1 s of dwell, the longest hold in the campaign, and the best
    result among the production-chord runs.  Value from the corrected
    quasi-steady reduction, entered in this chat.
  - Measured, 88 mm chord at lower solidity.  0.2215 at tip speed ratio 2.55, at
    `B125`.  From CPP 21796 Phase II sheet 9, 163 quasi-steady samples over
    16.3 s of dwell.  The highest power coefficient measured anywhere in the
    campaign, on a chord the production rotor does not use.
  - Bare rotor from published measurements on geometrically similar rotors.  0.30
    as built and 0.32 at optimum pitch, from a review of the technical library
    completed in December 2026.  Not a cell in the workbook.  Offered as a
    replacement basis and not adopted.
- The generic Weibull wind 8760 decisions, settled 28 October 2026.  The
  generator is a Python script that produces a normalized hourly series for one
  non-leap year with an annual mean of exactly 1.0, written to
  `generic_wind_8760_normalized.csv`, plus a scaled series for any named site
  mean.  Multiplying the normalized series by a site average leaves the shape
  factor unchanged and scales the Weibull scale factor in proportion, so one
  normalized series serves every site.  What it assumes: an annual shape factor
  of k = 2, which is Rayleigh; monthly and diurnal shape taken from the original
  project 8760 and normalized to an annual mean of 1.0; hourly persistence
  modeled as an AR(1) Gaussian process so that calm and windy spells last a
  realistic time; and a rank transform to uniform applied within each calendar
  month rather than across the year, so that every month receives the full
  distribution and its mean follows the seasonal shape.  Ranking across the whole
  year was rejected because multi-day weather persistence then shifts whole
  months by 20 percent or more, which a generic template should not do.  Garrett
  then implemented an Excel-native equivalent using `GAMMALN` and a fixed random
  backbone column, so that a future user without Python can retarget the 8760 by
  editing only the monthly and hourly shape tables and the site mean.  The
  workbook carries k at `C12` on the 8760 tab, the building multiplier of 1.23 at
  `C8`, six units at `C9`, a production cushion of zero at `C11`, monthly factors
  at `B14:B25`, and hourly factors at `B29:B52`.
- `hover-performance-workbook` is the reference implementation for the standing
  repository conventions, and its tag series v10 through v21 is the clean case
  that the written conventions describe.  Where the written conventions and this
  repository disagree, the repository wins.
- Division of labor, agreed 7 December 2026.  Garrett opens the file in Excel,
  saves it, and pushes.  The chat builds the file and runs add, commit, and tag.
  The reason for the Excel step is that Excel must recalculate and rewrite the
  package before the result can be trusted, and the reason for the push step is
  the standing policy that a session never pushes.
- The Hover Digital Twin reads this workbook as the source of truth for turbine
  performance and holds no power curve of its own.  A change to the power
  coefficient basis here therefore propagates into the Digital Twin, and into
  whatever figures are in front of customers, so the sequencing of any change has
  to be decided rather than left to follow.
- Repository state as of this section.  Branch `main`.  Latest tag `v21`, at
  commit 3a23543.  HEAD is d1ea1dd, one commit past that tag, "docs: adopt global
  standing rules and state push policy".  `origin/main` is recorded at the same
  commit as HEAD, so nothing is unpushed by the local record.  The remote could
  not be contacted from this session, so whether tag `v21` itself reached the
  remote was not verified here; a plain `git push` does not push tags.
- Open, and not decided.  The augmented power coefficient has no adopted value.
  Analysis in this chat put it below 0.49 and nearer 0.45 to 0.50, derived by
  correcting the CPP two-dimensional figure to three dimensions and reading the
  implied augmentation against measured bare-rotor values, but that is analysis
  offered and not a decision Garrett has stated.
- Open, and not decided.  The design tip speed ratio at `B127` remains 2.3.  The
  evidence at this solidity now spans 1.63 measured by Fiedler, 1.85 from the
  Rezaeiha correlation, 2.00 from CPP two-dimensional CFD, 2.30 in the workbook,
  2.50 from the December DMST sweep, and 2.26 to 2.55 from the tunnel load line.
  No change has been made.
- Open.  `B14`, Max RPM, is 329 rpm and is a placeholder.  It traces to a v4.3
  power-coefficient trend assumption rather than to any structural or drivetrain
  limit, and it is an operational cap rather than a survival speed.  It is
  currently slack: the peak rotor speed needed to hold rated is 237.8 rpm, at
  cut-out rather than at the rated knee, so the cap never binds in normal
  running.  The 47.5 kW Alxion build reaches 266 rpm.  The drivetrain ceiling on
  the geared build is 342.9 rotor rpm.
- Found and not fixed.  The repository's own `AGENTS.md` still describes the
  pre-rebuild sheet layout.  It names `B32` as Cp max at the rotor and `B30` as
  the array multiplier, where the live workbook carries them at `B33` and `B31`,
  and it gives the power curve as `A48:W99` where the live curve runs rows 51 to
  101.  The row references were not updated when the rebuild moved them.
