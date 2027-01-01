---
project: Hover Energy
effort: CPP CFD and wind tunnel reconciliation
chats: [CPP question wording and effort record]
updated: 2027-01-01
---

# CPP CFD and wind tunnel reconciliation

## 2027-01-01, CPP question wording and effort record

This file was created on this date.  The four earlier chats in this effort wrote no
section, because the file did not exist until now.  Their record lives in the chats
themselves and in the documents they produced:

- **Hover VAWT rotor CFD vs wind tunnel, 30 November 2026.**  Doc "Hover H4.5 Rotor:
  Why the 2D CFD and 1:4 Wind Tunnel Results Differ", at
  `claude.ai/artifact/M1n9rYSymX7ErRLZ9GCKdB`.
- **CFD vs wind tunnel papers, 30 November 2026.**  Doc "2D CFD vs Wind Tunnel: Paper
  Review and Full-Scale Estimation Method", at
  `claude.ai/artifact/J1s4y1zHvtX5LRPRE3b7Tx`, and the Word file `20261130_v1_1`
  covering 22 papers, held in
  `01. Papers & Past Analyses\1_Technical_Papers\7_CFD_vs_WindTunnel`.
- **VAWT airfoil CFD extrapolation, 9 December 2026.**  No document produced by that
  chat has been established.  Its record appears to be the chat alone.
- **Synced CFD video comparison, 10 December 2026.**  The delivered file
  `CFD_synced_sidebyside_30fps.mp4`.  Its record is the chat alone.

The durable findings of those chats reached the project documents rather than this
file, principally `claude/HE4.5-technical-library-review-synthesis.md` and
`claude/HE4.5-design-decision-register.md`.

**Done.**

**Power coefficient figures in play.**  Recorded separately, with no range drawn
across them, because they sit on different reference areas, velocity bases, and
configurations.

- **0.206.  CPP 1:4 scale wind tunnel, 2026 campaign, CPP 21796.**  Reference area is
  the rectangular cross-section of the rotor, on the solidity convention Nc divided
  by pi D (Garrett, 23 December 2026).  Reference velocity was not taken near the
  turbine or the rotor (Garrett, 23 December 2026); the upstream distance is not
  established.  Configuration is the rotor with the diverter installed, so the figure
  is an augmented coefficient on rotor area.  Measured at tip speed ratio 2.26.  The
  campaign did not reach the peak, because CPP could not drive the rotor below tip
  speed ratio 2.0 before it dropped out of lift mode; a fit to the data puts the peak
  at tip speed ratio 2.14 to 2.20.  Lower values were measured in the same campaign
  on other configurations, reading down to about 0.165.  Blockage ratio was under 10
  percent with an open tunnel ceiling, and no blockage correction was applied
  (Garrett, 23 December 2026).  No parasitic torque was accounted for on the arms,
  struts, or bracing, so the figure is net of strut drag (Garrett, 23 December 2026).
- **0.690.  CPP two-dimensional CFD, 2026, design 4 series.**  NACA 0021 at 15 percent
  solidity, at tip speed ratio 2.00.  Configuration includes the diverter walls and
  diffuser flaps, which are visible in the runs (Garrett, 14 December 2026), so it is
  an augmented figure rather than a bare-rotor one.  Reference area is not
  established and is question 6 of the set below.  Reference velocity is the
  two-dimensional domain inlet; the inlet velocity and turbulence intensity are not
  stated anywhere in the CPP reports and are on the question list.  The 30 November
  reading of the same series recorded the peak as 0.686 at tip speed ratio 2.0, and
  the later figure is 0.690.  Both appear in the record, and which is correct has not
  been settled.
- **24 percent.  CPP 2021, predecessor rotor and enclosure, not the HE4.5.**
  Reference area is 7.1 square meters, which is the enclosure frontal area, for the
  enclosed rotor.  The companion bare figure in the same report is 28 percent on a
  3.0 square meter projected cross-section, so the two are not on one basis.  Power
  rose from 2.1 kW bare to 4.4 kW enclosed at 11 meters per second, a factor of 2.1.
  Peak efficiency fell across that pair because the reference area rose by more than
  the power did: 28 percent scaled by the power ratio of 2.095 over the area ratio of
  2.367 gives 24.8 percent, which is consistent with the recorded 24.  Reference
  velocity basis is not established.  The standing treatment below applies, because
  this is a pre-2026 CPP document.
- **1.4697.  Performance workbook Case B.**  Not a measured or computed rotor
  coefficient.  It is the product of the three factors carried in cell B33 of the
  performance workbook: 1.31 array, 1.3 spoiler, and 0.863 single unit.  Recomputed
  here, 1.31 times 1.3 times 0.863 is 1.469689, which rounds to the recorded 1.4697.
  The single-unit factor of 0.863 is itself 16 over 27 times B19 over B17 (confirmed
  by Garrett).  Because the value is a product of factors rather than a referenced
  coefficient, no single reference area or velocity basis sits behind it, and none has
  been established for the product.  Carried in the repository workbook at tag v21,
  commit 3a23543.  The figure exceeds the Betz limit of 0.593 and Newman's
  two-disks-in-tandem limit of 0.640, and the library review records that the array
  and spoiler factors are part of the reason.

The raw gap between the CFD figure and the tunnel measurement is 3.35, recomputed
here, and 2.38 after the McLaren two-dimensional to three-dimensional correction.
With the diverter present in both the tunnel runs and the two-dimensional domain, the
comparison is like for like rather than bare against diverted.

**Figures retired, and on what grounds.**

- **Augmented single-unit power coefficient of 0.90, retired 14 December 2026.**  The
  December 2026 review of the technical library put the bare rotor at 0.30 to 0.32
  and the augmented rotor at 0.60 to 0.67, from published measurements on similar
  rotors rather than any measurement of the HE4.5.  The 0.90 figure requires an
  augmentation of about 2.6 on a bare coefficient of 0.35, which is above every
  measured VAWT value in the library and above CPP's own measured 2.1 on the
  predecessor enclosure.  The workbook now carries 0.863 in the single-unit position.
  No replacement value has been decided.
- **CPP 2021 augmentation factor of 2.1 on the predecessor enclosure.**  Listed for
  provenance only in `claude/HE4.5-technical-library-review-synthesis.md` and marked
  superseded, on two grounds: it is pre-2026 CPP work, and the predecessor enclosure
  is not the HE4.5 diverter.  No power augmentation has been measured on the HE4.5
  geometry itself.  The 2024 campaign compared configurations by unloaded rotor speed
  and produced no usable power coefficient, and no bare-rotor case has been run or
  tested at matched settings in 2026.
- **Three-dimensional vortex model power coefficients of 1.0 to 1.8, retired with the
  model on 9 December 2026.**  They exceed the Betz limit of 0.593, and the model
  carries no augmentation mechanism that would justify exceeding it.  That retirement
  belongs to the VAWT aerodynamic solver effort rather than to this one, and is
  recorded here only because the figures are power coefficients.
- **Over-speed figures of 14 December 2026**, being arrest torques of 1871 newton
  meters at 15 meters per second rising to 5196 at 25, and free-running speeds of 415
  revolutions per minute at 12 meters per second rising to 864 at 25.  Retired
  because neither reproduces from the inputs recorded beside it.  Section 8.2 of
  `claude/HE4.5-design-decision-register.md` holds the recomputation.  These are not
  power coefficients and belong to the over-speed work, and are named here only
  because they were derived from a power coefficient basis.

**The question set to CPP, and its send status.**

Garrett's own five questions on the two-dimensional CFD design 4 results, set out on
23 December 2026: azimuthal increment in degrees per timestep; domain extents, being
inlet, outlet, and lateral distances and the rotating region diameter; torque
convergence threshold between revolutions and the number of revolutions completed
before sampling; turbulence model and whether a sensitivity check was run against a
second model; and near-wall mesh, being y plus range and boundary layer treatment.

Six tunnel-side items were proposed to sit alongside them, because the draft was
heavy on the CFD side: blockage ratio of the test section with the model installed;
whether a blockage correction was applied and by which method; where the reference
wind speed was measured, in turbine diameters upstream; chord Reynolds number of the
1:4 model at the test condition; freestream turbulence intensity, and whether any
grid or roughness was used; and whether the diverter was installed for the tunnel
runs, and if so its scale and clearance to the rotor.

Garrett answered six of those points himself on 23 December 2026, which settled
blockage ratio, reference velocity location, freestream turbulence, diverter presence
in the tunnel, reference area, and parasitic torque accounting.  Three further items
were added after those answers: whether the diverter geometry was included in the
2026 two-dimensional runs, and if so at what scale and clearance; what reference area
and reference velocity sit behind each quoted power coefficient, and where the
velocity was sampled relative to the diverter inlet; and whether any parasitic torque
correction was applied for struts, arms, or bracing.  Garrett closed the first of
those three himself, confirming that the diverter walls and diffuser flaps are
visible in the two-dimensional runs.

Two items were settled in this chat on 31 December 2026, as wording rather than as
new subjects, both already present as items 3 and 4 of the five above: how many rotor
revolutions were completed before the sampling window and over how many revolutions
the reported torque was averaged, together with the convergence threshold applied to
torque between successive revolutions and the value the final revolutions reached;
and which turbulence model was used, and whether the results were checked for
sensitivity against a second model.

The ten-item data request is a separate document from the question set above.  Its
subject line is "CPP 21796, Hover H4.5: ten data requests", and its items are:
blades-off torque as two separate runs, wind off then wind on, explicitly not
combined; dimensioned drawings of the three support plates and nine brackets,
including chordwise attachment and the pitch point; whether a blockage correction was
applied, by which method and factor, with test section dimensions and reference speed
location; raw per-point logs for the yaw sweep and the three-vane test; brake-to-speed
holds near tip speed ratio 1.0, 1.2, 1.4, and 1.6; a torque sweep at one fixed wind
speed tracing both sides of the maximum; whether loaded runs above tip speed ratio
2.2 exist that were not supplied; the torque zero offset per sheet and which segments
CPP considers steady; the basis of the reported peak power coefficients, since the
supplied data never reaches a peak; and full-resolution timestamps, since sheets 3
through 9 truncate to whole seconds at 10 Hz logging.  It closes by asking CPP to
quote items 1, 5, 6, and 7 separately if new tunnel time is required.

**Send status.**  It cannot be established that the ten-item request was ever sent.
The last recorded status is drafted and unsent, as of 9 December 2026, and no record
of it being sent has been found in the project's conversations or documents.  A
separate and earlier request for the data behind the CPP wind tunnel report was made
on or before 30 November 2026 and was still recorded as outstanding in the microgrid
risk register entry of 15 December 2026; Garrett has since closed that topic, which is
recorded below.  That closure overlaps items 3, 4, 8, and 10 of the ten-item request,
so whether the request stands, is amended, or is dropped is an open decision rather
than a settled one.

**Literature benchmarks held for reading CPP's replies.**

- **Revolutions before sampling.**  Rezaeiha requires 20 to 30 revolutions regardless
  of tip speed ratio and solidity.  A separate sensitivity study found that sampling
  before 20 revolutions greatly overestimates performance, with the power coefficient
  still moving 2.41 percent between 20 and 100.  Bangga ran 10 revolutions and
  averaged the last 3, and defended that specifically for low tip speed ratio,
  high solidity rotors.  Ten therefore has a defense in the literature and three does
  not.
- **Applicability of the CFD guidelines.**  The Rezaeiha, Kalkman, and Blocken
  guidelines in the papers folder come from a low-solidity, high tip speed ratio case,
  so settings that are converged there are not necessarily converged for the HE4.5.
- **Blockage.**  Jeong, Lee, and Kwon measured the same Darrieus rotor at 3.5, 13.4,
  and 24.7 percent blockage and recorded power coefficients 1.3 and 2 times higher at
  the two larger values, with the optimum tip speed ratio shifted as well.  Their
  recommendation is a reference speed at least 3.5 rotor diameters upstream.
  Speed-based corrections after Pope and Harper underestimate the power coefficient,
  and drag-based corrections after Maskell overestimate it.
- **Reynolds number.**  Bachant and Wosnik found high-solidity cross-flow turbine
  performance becomes Reynolds-independent only above a chord Reynolds number of
  about 2 times 10 to the fifth, and that below it the low tip speed ratio side of the
  curve is suppressed more than the high side.

**Agreed with CPP for the next campaign, 22 December 2026.**  Yaw sweeps to plus and
minus 90 degrees, and free-wheeling speed against wind speed, are planned and agreed
(Garrett, 22 December 2026).  The draft proposal of 17 December 2026 does not list
either, and neither appears in the recordings of the CPP calls of 4 and 18 December
2026.  Section 9 of `claude/HE4.5-design-decision-register.md` holds the full list of
what the campaign must return, and is not copied here.  One gap between the two
records: section 9 carries the yaw sweep at D-022, but it does not carry free-wheeling
speed against wind speed, so the agreed pair is not fully represented there.

**Standing treatment of CPP material.**  CPP documents predating 2026 are suspect and
their results are treated as questionable.  CPP work of 2026 is treated as accurate.
The same position is recorded in the microgrid risk register as CPP material
predating 2026 being treated as superseded.

**Tried and not kept.**

- **Timestamp-based video stacking, 10 December 2026.**  Retiming the 25 frames per
  second stream with the ffmpeg `setpts` filter and stacking the two streams on
  presentation timestamps with `hstack` produced a one-frame slip through the middle
  of the run, the left panel reading flow time 0.246 while the right read 0.248.  The
  muxer kept the original 25 frames per second spacing and the rate conversion
  dropped frames without reporting it.  That version was discarded.  The delivered
  file was built by frame index instead: each source decoded to a numbered frame
  sequence, frame n paired with frame n, and encoded at a common 30 frames per
  second, so the pairing cannot drift.  Sync was verified at nine checkpoints against
  the burned-in flow time stamps and by a per-frame comparison across all 500 frames,
  giving a minimum of 49.1 dB on the left panel and 48.7 dB on the right, which is
  compression loss only.
- **The request to CPP for the raw wind tunnel data is closed** (Garrett, 31 December
  2026).  Do not reopen it, and do not raise it in an end-of-effort reminder.
- **The root cause of the old HMS Eaglet turbine failures is closed** (Garrett, 23
  December 2026, in the Engineering SharePoint review).  His words were that the root
  cause failure details from years ago are not being tracked down and the topic stays
  as it is.  Do not search for the reports, do not ask about them, and do not raise
  the topic in an end-of-effort reminder.  The same closure is recorded in
  `claude/updates-needed-from-sharepoint-review.md`.

**Where it stands.**

- **This effort is the blocker on the augmented power coefficient basis.**  That item
  is D-007 in `claude/HE4.5-design-decision-register.md`, status Blocked, awaiting
  the next CPP wind tunnel campaign.  D-035, the rated power hold point, follows it,
  and D-030, the direct drive decision, has its decision point after the next CPP
  results.
- **The performance workbook builds are on hold behind it.**  The repository workbook
  stands at tag v21, commit 3a23543, and the Alternative workbook at v17.  Both are
  held until the CPP results arrive, on Garrett's instruction of 14 December 2026.
  The Digital Twin takes the repository workbook as its source of truth, so the hold
  propagates to the siting tool.
- **The solver work is on hold behind it.**  That effort closed on 9 December 2026
  with the DMST solver usable for design comparison and the three-dimensional vortex
  model retired, and is to be picked up after the next wind tunnel campaign.  Its
  only validation dataset is the CPP 1:4 tunnel, which carries a missing blockage
  correction, torque zeros never applied, and a downstream probe at 3.5 rotor
  diameters, so whether the solver is biased or the tunnel data is wrong cannot be
  separated on the current evidence.

**Decisions left open, awaiting Garrett.**

- Whether the ten-item data request is sent as drafted, amended, or dropped, now that
  the raw tunnel data topic is closed.
- What value the augmented power coefficient basis takes in place of the retired 0.90.
  The workbook carries 0.863 and no replacement has been stated.
- Whether the leading clause naming three revolutions is removed from the revolutions
  question before the email goes out.  Removing it was recommended in this chat, so
  that CPP's answer is not anchored to a figure Hover supplied, but no instruction has
  been given.
- Whether free-wheeling speed against wind speed is added to section 9 of the design
  decision register, and whether both agreed tests are put to CPP in writing.
