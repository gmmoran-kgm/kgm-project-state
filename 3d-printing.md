---
project: 3D Printing
aliases: [Personal - 3D Printing, 3D printing]
keywords: [3D printing, Bambu Lab X2D, AMS 2 Pro, PETG, PLA, Gridfinity, openGrid, print queue, Ender V2 NEO]
description: Garrett Moran's 3D printing, covering the Bambu Lab X2D and the Creality Ender V2 NEO, the commissioning sequence, the material rules, the measured fit numbers, and the print queue.
repositories: []
---

# 3D Printing

## Purpose
Updated: 2026-12-28

- Covers 3D printing itself: the printers, print quality, optimization, and
  running prints well and efficiently.
- Holds the print queue, the sourced models, the material rules, and the fit
  numbers measured on this machine.
- Owns the fabrication decision for any printed part.  The project that owns the
  device decides whether the part is wanted and where it goes.
- Does not gather equipment or inventory details from other projects' records.
  Garrett supplies any outside detail directly.
- Split out of the Home Lab project on 23 December 2026.

## Current state
Updated: 2026-12-31

- The Bambu Lab X2D with AMS 2 Pro is in hand, confirmed 25 December 2026, and
  stands on a heavy dresser in Garrett's office.
- Phase 0, machine acceptance, is complete.  Full machine calibration, a Benchy,
  and a 20 mm calibration cube all passed.  The cube measures 20 mm, so no scale
  correction is applied.
- Phase 1, PLA characterization, is complete.  The clearance gauge, the bridge and
  overhang plate, and the PLA color chip have all printed.
- Phase 2, PETG characterization, is complete for dimensional and fit work.  The
  PETG calibration cube measures 20 mm, and the PETG clearance gauge ran on 30
  December 2026.
- Phase 3, printer accessories, is complete as of 31 December 2026.  The desiccant
  boxes, the Z-axis lead screw covers, the auxiliary fan deflectors, the AMS
  riser, the AMS cable organizer, and the purge bin are all printed.
- The riser clips fitted.  That is the strongest dimensional evidence this machine
  has produced, because it is a third-party part whose tolerances its designer
  calls tight, in fixed geometry that no measurement here could have adjusted.
- The AMS sits on the riser above the printer.
- PLA and PETG fit numbers are both measured and recorded, so a part with a real
  fit is no longer blocked.
- The square-to-circle clearance offset is not the same in both materials: 0.01 mm
  in PLA and 0.04 mm in PETG.  A square feature designed to the PLA numbers fits
  the same in PETG.  A round one does not.
- The overhang threshold, the bridging limit, and the stringing baseline were all
  measured in PLA before the auxiliary fan deflectors were fitted, so they
  describe a machine configuration that no longer exists.  The PETG equivalents
  were moved to the bottom of the queue and are not planned.
- Everything remaining in the queue is a part for the house rather than for the
  machine, and each remaining item is blocked on a decision or a measurement from
  Garrett rather than on the printer.
- The Creality Ender V2 NEO has no plan, queue, or settings recorded.
- The AMS 2 Pro switching adapter is not purchased.  The X2D powers one AMS 2 Pro
  for drying while the printer is idle, so the adapter buys only drying that
  overlaps with printing.
- Exhaust ducting and the window plate are parked, because no high-temperature
  material is planned.

## Decisions made and their dates
Updated: 2026-12-31

- 2026-12-30.  The three outstanding PETG behavior tests, overhang, bridging, and
  stringing, move to the bottom of the queue.  They gate nothing in the remaining
  work.
- 2026-12-30.  The PETG press fit circle clearance of 0.04 mm is carried from the
  trend set by the slip and free readings rather than read off the gauge.
- 2026-12-28.  The PETG clearance gauge runs next, before any remaining phase 3
  item.
- 2026-12-28.  Phase 3 run order: the PETG clearance gauge, the Z-axis lead screw
  covers, the auxiliary fan deflectors, the riser coupon, the full riser with the
  AMS cable organizer on the same plate, then the purge bin.
- 2026-12-27.  The desiccant box set is the Full set with hygrometer profile,
  because a hygrometer is on hand.
- 2026-12-25.  Bambu PETG Basic is the PETG variant, and no other variant is mixed
  into a single assembly.
- 2026-12-19.  The desiccant boxes, the AMS riser, and the RF equipment shelves are
  printed in PETG.
- 2026-12-19.  The AMS sits on top of the printer, which makes the riser necessary
  and the PETG requirement for it binding rather than cautionary.
- 2026-12-19.  The printer stands on a heavy dresser, whose drawers hold the
  printer tooling.
- 2026-12-19.  Print time is not a constraint.  A better finished part is always
  worth a longer print.
- 2026-12-19.  Bambu filament is used almost exclusively, which removes the
  per-brand flow calibration and the temperature tower from the plan.
- 2026-12-19.  No ABS, ASA, or polycarbonate is planned in the near term, which
  parks the exhaust duct and the window plate.

## Open questions
Updated: 2026-12-31

- Whether openGrid or Multiboard is adopted for vertical surfaces and cable
  management.  openGrid is the standing recommendation as of 19 December 2026,
  because TinyRack carries an official openGrid adapter and the two Underware
  channel systems are not cross-compatible.  No decision has been stated.
- What role the Creality Ender V2 NEO plays now that the X2D is in hand: kept in
  service, retired, or reassigned to a class of work.
- Which drawer serves as the Gridfinity pilot.  The dresser under the printer will
  use Gridfinity, but it is not automatically the pilot.
- Whether the RF equipment shelves are wall mounted or free standing, and which
  devices actually move out of the basement rack.
- Which shelf system wins for the RF equipment: the open vented shelf stack, or
  TinyRack and the KWS Rack, which are already on disk but heavier than the brief.
- What the magnetic stackable vented rack files on disk are, sliced in Cura for an
  Ender 3, and whether they are still wanted.
- Whether the AMS 2 Pro switching adapter is purchased, which is the only way to
  dry filament while a print runs.
- The threshold overhang angle for the machine as it now stands.  PLA measured
  clean through 75 and breaking down at 60 on 28 December 2026, but that reading
  was taken before the auxiliary fan deflectors were fitted, and no PETG figure
  was ever taken.
- Why the PETG circle clearance sits three steps below the PLA equivalent, at
  0.04, 0.05, and 0.06 against 0.07, 0.08, and 0.09.  The direction runs against
  the usual behavior, because PETG ooze on small internal perimeters normally
  shrinks a hole and demands more clearance rather than less.
- The hole diameter compensation for this machine, which is not measured.
- The quality profile behind the recorded fit numbers.  The PLA run is recorded
  only as the stock 0.2 mm layer height, and the PETG run is not recorded at all,
  which limits how far the two sets of numbers can be compared and leaves the
  PETG circle result unexplained.
- Which wood treatment suits the 7/8 inch dowels the WorkspaceHero desk system is
  built around.  The treatment must not swell the stock past the printed clamps and
  caps.
- Which system organizes the file folders on the black office desk shelves.  None
  is chosen.
- How the Govee H5058 leak sensor brackets are made, since no published model was
  found.

## Where the work lives
Updated: 2026-12-28

- This project has no repository.  The repositories list in the front matter is
  empty.
- `claude/3DPrinting_Plan.md` in the Claude project "Personal - 3D Printing" is the
  document of truth.  It holds the print queue, the sourced models with their
  links, the material rules, the commissioning sequence, and the measured values.
- That document was written in the Home Lab project between 16 and 19 December 2026
  and moved here on 23 December 2026.  Its cross-references were resolved in place,
  so nothing in it depends on a document in another project.
- `C:\Users\garre\OneDrive\Documents\999_Personal\0_3D_Printing` holds the model
  library on disk: the X2D riser, the purge bin, the scraper, the rack candidates,
  the WorkspaceHero packs, the filament color chip, and the calibration prints
  carried over from the Ender era.
- That folder sits inside the OneDrive tree and is backed up by OneDrive.  No
  Synology Drive Client task is involved.
- Measured fit numbers and dimensional baselines are recorded in section 10 of the
  plan document.
- Models are sourced from MakerWorld and Printables.  Every link is recorded in the
  plan document rather than restated elsewhere.

## What other projects need to know about this one
Updated: 2026-12-31

- The fabrication decision for a printed part is made here.  Whether the part is
  wanted, and where it ends up, is decided by the project that owns the device.
- The full 256 by 256 mm bed is usable on extruder 1.  The X2D has no bed
  exclusion zone: bed_exclude_area is empty in its profile.  Printable height is
  261 mm.  Extruder 2 is limited to x of 20.5 mm and above, so a part placed
  nearer the left edge than that cannot be assigned to it.
- Anything mounted inside the printer chamber is PETG at minimum, because the
  chamber runs to 65 C and the glass transition of PLA is 55 to 60 C.
- Anything that holds or sheds water, and anything under sustained load, is PETG
  rather than PLA.  PLA creeps under constant load, and faster when warm.
- Parts can be requested now in either material.  Both clearance gauges have run,
  so nothing waits on characterization.  A part with a round fitted feature in
  PETG takes its clearance from the PETG circle figures rather than the PLA ones,
  which differ by 0.03 mm per side.
- Several queued items serve the Home Lab project: the RF equipment shelves, the
  patch field cable labels, the external drive tray, the leak sensor brackets, and
  the tablet mount for the Home Assistant dashboard.
- Whether any of that changes the basement rack layout is the Home Lab project's
  call, not this one's.
- Gridfinity and openGrid are defined below as local terms.  If the Home Lab
  project uses either, they belong in `GLOSSARY.md` instead, which this project
  does not write.

## Terms used only in this project
Updated: 2026-12-28

- AMS: Automatic Material System, Bambu Lab's multi-material filament changer.  The
  AMS 2 Pro is the model in use, and it dries filament as well as feeding it.
- Riser: the printed frame carrying the AMS above the printer rather than beside it.
- Coupon: a single clip or corner of a multi-plate part, printed first and fitted to
  the real machine before the full part is committed to.
- Purge bin: the container catching filament purged at each material change.  Called
  a poop bin on the model sites.
- Clearance per side: the gap between two mating features measured on one side,
  which is the figure that goes into CAD without halving.  The gauge in use labels
  its steps this way.
- Press fit, slip fit, and free fit: the three fit levels the clearance gauge
  reports, reading tightest to loosest.
- Gridfinity: the 42 mm grid system for drawer and shelf bins.
- openGrid: the wall and desk mounting framework, and the ecosystem of Underware
  cable channels and panels built on it.
- WorkspaceHero, also DeskSpaceHero: the purchased modular desk shelf system built
  around 7/8 inch, or 22 mm, dowels.
