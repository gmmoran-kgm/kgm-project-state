---
project: 3D Printing
effort: X2D commissioning and print queue
chats: [X2D commissioning and print queue]
updated: 2026-12-31
---

# X2D commissioning and print queue

## 2026-12-31, X2D commissioning and print queue

**Done.**

- Phase 0, machine acceptance, complete.  Full machine calibration, a Benchy, and
  a 20 mm PLA cube measuring 20 mm.  The separate bed level test was skipped
  because the Benchy hull underside came out clean and uniform.
- Phase 1, PLA characterization, complete: the clearance gauge, the Bridge and
  Overhang plate, and the filament color chip.
- Phase 2, PETG characterization, complete for dimensional and fit work.  The PETG
  cube measures 20 mm.  The PETG clearance gauge ran on 30 December 2026.
- Clearance results, per side.  PLA: 0.08, 0.09, and 0.10 square, and 0.07, 0.08,
  and 0.09 circle.  PETG: 0.08, 0.09, and 0.10 square, and 0.04, 0.05, and 0.06
  circle.  The PETG press fit circle figure of 0.04 was carried from the trend at
  Garrett's instruction rather than read off the gauge.
- Three PLA behavior tests run on 28 December 2026.  Overhang clean through the
  band marked 75 and breaking down at 60.  Bridging clean on short spans and
  failing at 100 mm.  Stringing effectively nil, one wisp across six cones.
- Phase 3, printer accessories, complete on 31 December 2026.  The desiccant
  boxes, the Z-axis lead screw covers, the auxiliary fan deflectors, the AMS
  riser, the AMS cable organizer, and the purge bin are all printed, and the riser
  clips fitted.
- Two desiccant pod filling funnels designed from measurements taken out of the
  pod model geometry and delivered as 3D Builds artifacts: a central-pod funnel,
  and a dedicated small-pod funnel at 13.0 by 14.4 mm after the first failed on
  the small pods.
- The square-versus-circle clearance rule in the plan document corrected.  It had
  been written from PLA data alone, where squares need 0.01 mm more clearance than
  circles at every fit level, and stated as a general rule.  PETG shows 0.04 mm.
  The direction holds in both materials; the magnitude does not transfer.
- The overhang and bridging plates printed with tree supports enabled.  The cause
  was traced to the MakerWorld project profiles rather than to any setting
  Garrett chose, because Bambu Studio's stock profiles have supports off.  Both
  readings were then confirmed valid from the photographs: the degradation follows
  a smooth angular gradient and the failed 100 mm span sagged into separated
  strands, neither of which occurs on a surface a support was holding up.

**Tried and not kept.**

- An all-in-one calibration test in place of dedicated tests.  Every candidate
  examined steps its clearance ladder at 0.05 mm, while the useful band on this
  machine is 0.07 to 0.10, so a combined test would have reported less than was
  already known.  Dedicated tests also proved faster, at about two hours across
  both materials against roughly three and a half for an all-in-one run twice.
- The Bridge and Overhang plate, MakerWorld 2828278, as a source of a threshold
  overhang angle.  It carries one bridge and a single continuous ramp rather than
  a graduated ladder.  Garrett caught the error.  A dedicated overhang test
  replaced it.
- The Dry Pod desiccant system, MakerWorld 1321169.  Its page recommends ABS
  rather than PETG, does not address the AMS 2 Pro specifically, and ships 18
  plates at 146 hours or more.
- A single stepped funnel serving both desiccant pod sizes.  It fitted the central
  pods and not the small ones.  Re-slicing the pod geometry found a continuous
  snap bead about 1 mm below the mouth that pinches both pods to roughly 15.2 mm
  before opening back out.  The 42 mm central pod walls bow enough to let a
  16.4 mm spout spring past that bead; the 14 mm small pod walls do not.
- Combining the test prints into one multi-plate project.  It saves no bed clears,
  because every plate still needs its own start and its own bed clear, and
  importing geometry only discards each designer's tuned profile, which for the
  bridging test is the test condition itself.  Combining several parts onto a
  single plate is a different thing and does save bed clears.
- The riser coupon, item 3.4 of the plan.  Superseded rather than printed: the
  full riser went together and its clips fitted, leaving the coupon nothing to
  prove.
- The three PETG behavior tests.  Moved to the bottom of the queue by Garrett on
  30 December 2026.  The supporting argument, which still holds if they are ever
  run, is that the deflectors reduce part cooling, so figures taken before the
  deflectors were fitted describe a machine that no longer exists.

**Where it stands.**

- Phases 0 through 3 are complete.  The printer is fully accessorized, and every
  remaining queue item is a part for the house rather than for the machine.
- Each remaining item is blocked on a decision or a measurement that only Garrett
  can supply.  The RF equipment shelves need the wall-mounted or free-standing
  decision and the list of devices that actually move.  The Gridfinity seating
  check needs the pilot drawer named.  The outer plant pots need three
  measurements off a clear nursery pot.  The exhaust duct stays parked.
- The three PLA behavior figures describe a machine configuration that no longer
  exists, because the auxiliary fan deflectors were fitted after they were taken.
  No replacement is planned.  If a large flat part warps or an unsupported span
  sags from here on, the deflector change is the first suspect.
- The PETG circle clearance result is unexplained.  It sits three steps below the
  PLA equivalent, against the usual direction, because PETG ooze on small internal
  perimeters normally shrinks a hole and demands more clearance rather than less.
- The quality profile behind both clearance gauge runs was never recorded, so a
  material effect and a possible profile effect cannot be separated.
- `claude/3DPrinting_Plan.md` in the Claude project "Personal - 3D Printing" is
  current as of 31 December 2026 and remains the document of truth.
