---
project: 3D Printing
effort: WorkspaceHero office desk shelf
chats: [WorkspaceHero office desk shelf]
updated: 2026-12-31
---

# WorkspaceHero office desk shelf

## 2026-12-31, WorkspaceHero office desk shelf

**Done.**

- `WorkspaceHero_DeskShelf_Build.3mf` built and written to
  `C:\Users\garre\OneDrive\Documents\999_Personal\0_3D_Printing\workspacehero`.
  Thirty-one plates, 101 parts, 13.2 MB.  Print order as Garrett set it: legs,
  corner legs, corner shelves, top covers, laptop stand, twist lock, tablet
  holder, drawers, drawer hardware last.
- Every part carries the designer's own print orientation, lifted from the vendor
  3mf projects rather than re-derived, so the top covers still stand on edge and
  the legs still lie flat.  Printed flat, the layer planes run parallel to the
  vertical load in use, so interlayer adhesion never enters the load path.
- The print profile is built on `0.20mm Standard @BBL X2D`, taken from Garrett's
  own `tests/Overhang.3mf`, rather than the vendor's `0.20mm Standard @BBL X1C`.
  All 233 vendor projects are authored for the X1 Carbon, so using one directly
  would have forced a printer swap on open.  Two keys deviate from stock: wall
  loops 4, and outer wall speed 100 mm/s in place of 200.  Infill is at the stock
  15 percent.
- Plate count is set by part size, not by packing skill.  Every leg and corner leg
  measures 208.3 by 137.5 by 19.0 mm printed flat.  Two will not share a plate in
  any rotation, since side by side needs 417 mm and stacked needs 275 mm against a
  256 mm bed.  That fixes ten single-part leg plates and no layout changes it.
- All fifteen corner shelf pairings tested by convex hull with a 3 mm gap.  30 Top
  with 30 Bottom fits at 244.5 by 228.8 mm and is the pairing used.  Either 30
  with either 45 also fits, at 250 by 247 mm.  45 with 45, and any pairing
  involving a 60, do not fit.
- The plate grid convention was derived from the vendor files and then confirmed: a
  pitch of 307.2 mm in both axes, three plates per row, rows advancing in negative
  Y.  A single leg placed by the packer lands at x 23.9, y 59.3, which is exactly
  where the vendor's own project puts it.
- Two parts on `deskshelf-build.csv` do not exist anywhere in the purchased packs:
  `22mm Rail Mount.stl`, quantity 6, and `22mm Rail Clip.stl`, quantity 12.
  Searched across 2,758 model files, 949 unique filenames, 233 vendor 3mf projects
  read by part name, and the directories of all 13 zip archives.  Garrett searched
  the vendor website and could not find them either.
- The drawer hardware on the build list is wrong, not merely incomplete.  The
  vendor ships five hardware parts per drawer folder, and its own
  `00-9W x 2H - Single.3mf` puts them on the cubby plate at 4 Drawer Screws, 4
  Screw Caps, 4 Top Clamps, and 1 Key per drawer unit.  The build list carries only
  the Lid Handle, plus the two parts that do not exist.  Plate 31 supplies the
  missing 39 pieces for three drawer units.
- PLA confirmed as the vendor's own material.  All 233 of their projects specify
  PLA, 222 of them Bambu PLA Basic.  None uses PETG or anything else.
- Structural check on the legs, computed from the mesh rather than estimated.
  Solid volume is 465 to 486 cm3 per leg.  Sliced at 31 heights, the governing
  minimum section across all five leg types is 1,367 mm2, at 88 percent of height
  where the part narrows to the dowel saddle.  Vertical compression there is 0.18
  MPa at 25 kg and 0.36 MPa at 50 kg, against a 35 MPa tensile yield, so 98 times
  margin at 50 kg.  Bearing at the 22 mm dowel saddle, 418 mm2 projected, is 1.17
  MPa at 50 kg.  PLA creep becomes a practical concern above roughly 10 to 20
  percent of yield under sustained load, which is 3.5 to 7 MPa, so these parts sit
  two orders of magnitude below it.
- The X2D has no bed exclusion zone.  `bed_exclude_area` is empty in the X2D
  profile, and `extruder_printable_area` gives extruder 1 the full 256 by 256 mm
  while limiting extruder 2 to x of 20.5 mm and above.  Printable height is 261 mm.
  Every object in the project is assigned to extruder 1.
- The finished file was validated rather than assumed: component indirection
  resolved, every object file declared in `3D/_rels/3dmodel.model.rels`, every
  triangle index in range, no convex hull overlap between any two parts on any
  plate, every part inside the bed and sitting at Z zero, tallest part the 9.5 inch
  cover at 241.3 mm against the 261 mm limit, tightest edge margin 5.8 mm on plate
  11, and part quantities matching the build list line for line.  Mass reconciles
  at 4,436.4 g computed two independent ways.

**Tried and not kept.**

- A plain 3MF with meshes inline in `3dmodel.model` and no production extension.
  It validated structurally, but it could not be tested in Bambu Studio from here,
  and the vendor files are known to load.  Replaced by their exact layout: one
  `3D/Objects/object_N.model` per mesh, wrapper objects holding components,
  `requiredextensions="p"`, and the matching relationships file.
- Infill at 25 percent.  Set and delivered, then reverted to the stock 15 percent
  the same day at Garrett's instruction, once the stress numbers showed it was
  buying nothing structural.  Wall loops stayed at 4, which is where the value
  actually is, because perimeters are what wrap the dowel saddle and the clamp
  screw bosses.
- Holding the drawers until the two missing parts turn up.  The vendor's own
  project for this exact drawer shows no rail part of any kind, so the drawers were
  never blocked on them.  They stay last in the order for a different and better
  reason: the three cubbies are the longest prints in the job at 215.6 g and 186.9
  mm tall each.
- Pairing 30 Top with 45 Top, and 30 Bottom with 45 Bottom, to save one plate.  It
  fits at 250 by 247 mm, which leaves no margin for a brim, and these wedges have
  thin tips that may want one.
- An exhaustive nesting search over all rotations and translations.  Intractable at
  roughly 118 million intersection tests, and it had to be killed.  A two-stage
  search, coarse at 15 degrees and 8 mm then refined at 4 degrees and 2 mm, solves
  the same plate in 16 seconds and found a tighter layout than the coarse grid
  alone.
- Packing to the 250 mm working limit.  It produced plates with 4.4 mm of edge
  margin.  Re-packed against 244 mm to leave a brim allowance, which reflowed three
  plates and cost nothing.
- Computing the leg cross-section by polygonizing raw slice segments.  The rings
  failed to close and it reported 293 mm2, an artifact that would have overstated
  the stress by a factor of five.  Rounding segment endpoints to four decimals
  before the union fixed it.  Worth knowing for any future section work on these
  meshes.
- Editing `outer_wall_speed` beyond its first element.  The key is a six-element
  vector whose index mapping is not documented, and index 0 is the value that
  applies to the 0.4 mm nozzle on extruder 1.  Only that element was changed.
- A full rebuild for the infill change.  The profile was edited in place inside the
  zip instead, so all 101 parts stayed byte-identical to the validated version.

**Where it stands.**

- The project is built and validated.  Nothing has been printed from it yet.
- Plates 1 through 4 are the legs and nothing upstream gates them, so that is the
  clean place to start.
- The two rail parts are treated as non-existent rather than missing.  No further
  searching is planned.  If the vendor ever supplies them, they would be additive.
- The drawers are not blocked.  Plate 31 carries the real mounting hardware.
- Estimated mass is 4,436 g at the vendor's own 2 wall and 15 percent figures.  At
  4 walls and the same infill the real figure is modestly higher, and only slicing
  a plate will say by how much.  Eight PLA rolls are on hand.
- Plate 11 is the only plate with no slack, at 244.5 by 228.8 mm and 5.8 mm of edge
  margin.  If Bambu Studio flags a collision there once a brim is added, splitting
  it costs one extra bed clear.
- The wood treatment for the 7/8 inch dowels is still unresolved and is still
  required before assembly.  It must not swell the stock past the printed clamps
  and caps.
- The desk carries no direct sun at any part of the day, confirmed by Garrett on 31
  December 2026, which removes the only real argument for PETG on these parts.
- `3d-printing.md` stated that the practical flat print area is roughly 250 mm
  square once exclusion zones apply.  That is not accurate for this machine: the
  X2D has no exclusion zone, extruder 1 reaches the full 256 by 256 mm, and
  printable height is 261 mm.  Corrected in the cross-project section of that file
  on 31 December 2026 at Garrett's instruction, commit 9377502.
