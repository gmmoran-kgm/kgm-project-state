---
project: Hover Energy
effort: VAWT aerodynamic solver development
chats: [dmst and vortex model code revisit]
updated: 2027-01-01
---

# VAWT aerodynamic solver development

## 2027-01-01, dmst and vortex model code revisit

This file was created on this date.  It is the largest effort in the project by
chat count, and the twelve earlier chats wrote no section here because the file
did not exist until now.  Their record lives in the chats themselves, in the
repository's own documents, and in the archived source named below.  The earlier
chats are the two of 16 June 2026, "3D vortex model for vertical axis wind
turbine" and "Python code for wind turbine modeling"; "Reproducing thesis results
with Python code" of 24 April 2026; and nine of 13 March 2026 covering debugging,
code refinement, blade count optimization, chord direction and tangent
coordinates, model expansion, Darrieus application, physics stability, and
optimization.

**Done.**

- **Two solvers, in one repository at `C:\github\hover-vawt-aero`.**
  `dmst_code.py` is the double-multiple-streamtube solver and is the tool in use.
  `vortex_model.py` is the three-dimensional free-wake vortex solver and is
  retired.  Both filenames are stable and carry no version number; the version
  lives in the git tag.
- **Tags are prefixed by solver or module**, not by repository.  The prefixes in
  use are `dmst-v`, `vortex-v`, `biot_savart-v`, `comps-v`, `diagnostics-v`, and
  `wake_topology-v`.  A bare version number is therefore ambiguous and a tag must
  always be given with its prefix.
- **The written record is two documents in the project, and they are not
  restated here.**  `claude/DMST-solver-capability-register.md` is the short
  check to read before proposing a change: what is already implemented, which
  airfoil tables are actually loaded, what has been tested and failed, the
  measured bias and validity envelope, and the open questions.
  `claude/DMST_VALIDITY.md` is the authoritative long form behind it, including
  the tunnel comparison, the ruled-out candidates with their pre-registered
  criteria, and the numbered outstanding items.  Both are kept byte-identical to
  `docs/CAPABILITY_REGISTER.md` and `docs/DMST_VALIDITY.md` in the repository.
- **Settled conventions, not to be relitigated.**
  - *Chord direction and tangent coordinates.*  The blade chord is tangent to the
    rotation circle, so `chord_dir = tangent_dir = [-sin(theta), cos(theta), 0]`,
    and the normal is perpendicular to the chord rather than radial.  Angle of
    attack follows as `atan2(Vn, Vc)` in that frame.  This was settled on
    13 March 2026 in the chord direction chat, after the opposite assignment
    (`chord_dir = radial_dir`) produced a power coefficient of 1.44 and angles of
    attack near minus 62 degrees.  The error was a 90 degree rotation of the
    frame and the factor of three to four in power followed from it.
  - *Solidity.*  Solidity means `N*c/R` and equals 0.940 for this rotor.
    `N*c/(2*pi*R)` is circumference coverage and is 0.1496; `N*c/(2R)` is the
    frontal definition and is 0.470.  The solver parameter `solidity_def`
    defaults to `"coverage"`, and its own docstring states that this is not
    solidity.  Two attributes still hold coverage under the name solidity and
    have not been renamed.
  - *A terminology trap inside that.*  The word "arc" has changed meaning.  In
    the April 2026 source it named `N*c/(2*pi*R)`; in the capability register it
    names `N*c/R`.  A number quoted as "arc solidity" is ambiguous without its
    formula.
- **Validation cases the solvers reproduce, and those they do not.**
  - The only validation dataset is the CPP 1:4 wind tunnel.  Against it the DMST
    solver reads equilibrium tip speed ratio 14 to 22 per cent high and runaway
    45 to 54 per cent high.  It is usable for comparing designs inside a stated
    envelope and is not usable to warrant absolute power.
  - There is no independent validation case.  Whether the solver is biased or the
    tunnel data is wrong cannot be separated on the current evidence.
  - The vortex solver reproduces nothing.  It reports power coefficients between
    1.0 and 1.8 against a physical maximum of 0.593 and was retired on
    8 December 2026.  `docs/VORTEX_RETIRED.md` holds the reasoning.
  - *The thesis reproduction of 24 April 2026 did not produce a validation case.*
    The thesis is K. R. Dixon, MSc, TU Delft, April 2008, held in the Papers
    library as `KRDixon_MSc_TUDelft_200804.pdf`.  Full reproduction of its method
    was assessed in that chat as a multi-month software project and was not
    undertaken.  What the chat produced instead was `DMST_code_v12.py`, which is
    in the repository as `archive/DMST_code_v12_NO_USE.py` and is not in use.
    The thesis's only surviving mark on the live solver is the name of the
    coverage convention, which `dmst_code.py` still calls the circumferential or
    Dixon definition.
- **Codex runs alongside Claude Code, and the two do different jobs.**  The split
  was set up on 3 December 2026.  Claude Code executes the runs and the code
  changes on the Windows machine.  Codex is a second-model cross-check of the
  resulting diffs.  Eleven commits record a Codex review in their messages, the
  newest being `5432002` of 7 December 2026.  Automatic Codex checking of each
  Claude Code run was turned on by Garrett on 22 December 2026.  Codex draws on
  the ChatGPT plan allowance rather than the Claude plan, which is why the split
  exists.  On the one full audit, 9 of 52 findings were wrong or needed
  judgement, and two otherwise valid findings carried a wrong sub-claim, so its
  output is input and not instruction.  Nothing about the arrangement is recorded
  in the repository itself.
- **Repository state at the time of writing.**  Branch `main`, latest commit
  `d14071a`, "docs: state that pushing from this repository is allowed".  The
  working tree is clean.  **One commit is unpushed**: `d14071a` sits ahead of
  `origin/main`, which is at `9049d19`.

**Tried and not kept.**

- **The Oye dynamic stall model.**  Added in April 2026 as
  `DynamicStallParams.model_type="oye"`, a separation-fraction model intended to
  be simpler and more stable than the Leishman-Beddoes variant.  It reproduces
  the static polar in steady flow but produces unstable or negative power
  coefficients in the full solver at tip speed ratio 3 and above.  The suspected
  cause recorded at the time was that the separation-fraction filter cannot
  settle within one revolution against the large azimuthal angle sweeps of a
  VAWT.  Two untried remedies were named: initializing the filter at
  `f_st(alpha0)` rather than 1.0, and a much smaller `tau_oye_coeff`, nearer 0.5
  than 4.0.  The default reverted to `"legacy"` and the whole file was archived.
- **The vortex-lattice cascade solver.**  Added in the same April 2026 work as
  `cascade_method="vlm"`, to replace the empirical Strickland and Paraschivoiu
  corrections with a three-blade linear cascade panel method.  It ran and was
  self-consistent, but produced only about a 3 per cent reduction in angle of
  attack at coverage 0.25 against roughly 25 per cent for the empirical pair.
  The finding recorded at the time was that this is the correct answer rather
  than a defect: blades 120 degrees apart are far enough apart in the unwrapped
  frame that direct blade-to-blade interference is genuinely small, and the
  empirical corrections had been calibrated for dense turbomachinery cascades.
  Archived with the rest of v12.
- **The empirical corrections those two were meant to replace were themselves
  later set aside.**  `DMSTOptions.interference_multipliers`, called
  `cascade_correction` until v11.17, is off by default since v11.16, and
  `DMST_VALIDITY.md` records that their citations do not support them.  The
  April cascade work and the December documentation reached the same conclusion
  by different routes.
- **Power coefficient clamps in the vortex solver.**  The 13 March 2026 physics
  stability chat found the model returning power coefficients of 100 to 1000 and
  above, traced the largest part to a double negation of torque sign between
  `compute_panel_forces()` and `run_simulation()`, and alongside that fix
  recommended a set of empirical limits: capping high-tip-speed-ratio drag
  augmentation, gentler solidity and tip-speed-ratio damping, an induced velocity
  limit at half the freestream, and enabling `CP_LOCAL_CAP_ENABLE` at 0.50 and
  `CP_CLAMP_ENABLE` at 0.60.  Those knobs are all still present in
  `vortex_model.py`, but **both power coefficient clamps are now set to
  `False`**, and the unclamped model is the one that reported 1.0 to 1.8 and was
  retired.  A later chat should not re-enable the clamps and treat the problem as
  solved: a clamp hides the symptom that retirement was based on.  Whether
  turning them off caused the figures that led to retirement has not been
  established here, and the record does not settle it.
- **What could not be established.**  The outcomes of four of the nine
  13 March 2026 chats are not recoverable from the repository or from what was
  read here: blade count optimization, the Darrieus application chat, the model
  expansion chat, and the general optimization chat.  The two chats of
  16 June 2026 were also not traced beyond their discussion of the chord and
  normal directions, which restates the convention settled in March rather than
  changing it.  No approach is recorded as rejected on the strength of a guess.
  Anyone needing those outcomes should read those chats directly.

**Where it stands.**

- **On hold since 22 December 2026.**  The hold is not on anything in the code.
  It is on the unresolved augmented power coefficient basis, which the CPP CFD
  and wind tunnel reconciliation effort owns and which is recorded as spanning
  0.206 upward in `hover-energy.md`.  The solver cannot be judged right or wrong
  until the basis its output is compared against is settled.
- The review phase of this effort closed on 9 December 2026, which is the date
  the sibling file `activity/hover-energy/cpp-cfd-wind-tunnel-reconciliation.md`
  records.  Work continued after that date on documentation and release
  tagging through `dmst-v11_29`, and the hold dates from 22 December 2026.
- The code needs nothing.  Three defects are recorded as outstanding items, and
  none of them moves a number anyone quotes, because the deliverable power
  coefficient is derived from the measured bias against tunnel data rather than
  from the solver's own output.
- **Decisions left open, awaiting Garrett.**  Whether an independent
  straight-bladed validation case is run, and which one.  No choice has been
  stated and none is recorded here as made.
