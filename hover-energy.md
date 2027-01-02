---
project: Hover Energy
aliases: [Hover, Hover Energy LLC, HE4.5 program]
keywords: [VAWT, HE4.5, MMS, microgrid, scenario register, CHEWE, Solo, risk register, CPP, direct drive, DMST, AEP]
description: Hover Energy's HE4.5 rooftop vertical axis wind turbine and the microgrid around it, covering controls, the scenario register, rotor aerodynamics, performance prediction, engineering documentation, and the two document review efforts.
repositories:
  - C:\github\hover-controls-scenario-db
  - C:\github\hover-digital-twin
  - C:\github\hover-engineering-index
  - C:\github\hover-microgrid-risk-register
  - C:\github\hover-performance-workbook
  - C:\github\hover-technical-library
  - C:\github\hover-vawt-aero
---

# Hover Energy

## Purpose
Updated: 2026-12-28

- Engineering work on Hover Energy's HE4.5 rooftop vertical axis wind turbine and
  the integrated commercial and industrial microgrid built around it.
- The microgrid integrates roof-mounted turbines, solar photovoltaic, battery
  storage with its own battery management system and power conversion system, and
  an optional genset, all under a Microgrid Management System.
- Scope covers controls architecture and the MMS Controls Scenario Register, drive
  and generator integration, rotor aerodynamics and performance prediction, system
  requirements documents and statements of work, the microgrid risk register, the
  Engineering SharePoint and technical library reviews, patent drafting support,
  and brand and marketing artifacts.
- Garrett Moran does this work as a consultant engaged through KGM Consultants
  rather than as a Hover employee.  Hover Energy owns every file and result Hover
  pays to have developed.
- Does not hold the machine-wide agent rules or the cross-project state mechanism.
  Those belong to the AI Stuff project.

## Current state
Updated: 2026-12-30

- Committed platform: a three-blade NACA 0021 H-rotor of 18.8 in chord, 1.524 m
  radius, 119 in height, 9.2129 m2 swept area, and 0.470 frontal solidity, driven
  through a Siemens SINAMICS S120 with an Active Line Module.
- A design update effort has run since 17 December 2026, covering the updated
  rotor, the generator change, a mechanical brake, a blade safety system, and cold
  weather capability.  Its index is the project document
  `claude/HE4.5-design-decision-register.md`, items numbered from D-001, which
  carries the status of every option and the analysis recorded against it.
- The drivetrain is moving from the 1FT7136 with a gearbox toward direct drive.
  Two candidates remain live, the Siemens SIMOTICS T-1FW3208 and the Alxion
  800STK4M.  Neither has been selected.
- The augmented power coefficient basis is unresolved and currently spans 0.206
  measured at 1:4 scale to 0.690 from CPP two-dimensional computational fluid
  dynamics.  Everything downstream of it is held until the next CPP wind tunnel
  campaign.
- Because of that, three efforts are deliberately on hold: both performance
  workbook builds since 14 December 2026, and the DMST solver and 3D vortex model
  since 22 December 2026.
- MMS Controls Scenario Register: the SQLite database has been authoritative since
  v14.0 and has been tracked in git since 21 December 2026.  As of 22 December
  2026 it holds 610 scenarios, 30 configurations, and 175 signals.  Workbook v14.5
  of 18 December 2026 is the most recent export; the next is v14.6.
- A full category-by-category review of the register is in progress.  The question
  behind it was answered on 22 December 2026: the register was not yet consistent and
  correct, existing scenarios needed added logic, and three new scenarios are
  recommended.  Three rounds of corrections are applied and seven decisions wait on
  Garrett.
- The microgrid risk register is an integrated register covering the turbine, OEM
  solar, storage, genset, and the MMS, scored 5 by 5 on six independent
  consequence categories at inherent, residual, and target positions.
- Two document review efforts are running in parallel with one writer each: the
  Engineering SharePoint review, and a full review of the HE4.5 technical library
  holding 250 papers read in full as of 25 December 2026.  The open item list for
  both is `claude/open-items-sharepoint-and-library.md`.
- Nonprovisional patent draft v12.20 is with patent counsel, who is to direct next
  steps.
- The Hover Digital Twin is an internal sales-engineering siting tool.  It stores
  no power curve of its own and reads the performance workbook as the source of
  truth for turbine performance.
- Hover's redlines on the EMerge Alliance Analog Power Link standard were
  incorporated into the updated draft, and each revision is reviewed on Hover's
  behalf.
- Smaller efforts in progress: the public website turbine imagery refresh, the
  PowerPoint master template, and a 1:20 scale display model of the rotor.

## Decisions made and their dates
Updated: 2027-01-02

- 2026-12-30.  Naming: write "battery BMS" for the battery management system and
  "building BMS" for the building management system, in the scenario register and in
  the state files.  The register text has not been changed yet.
- 2026-12-22.  Grid-forming intent: the battery storage and the genset can
  grid-form, island, and black start.  The turbines are intended to do all three as
  well, but the hardware capability is still being confirmed.  This replaces the
  earlier battery-only basis.
- 2026-12-22.  Command authority: the MMS sends suggestions to the DER primary
  controls, and where they do not violate the primary controls' prescribed logic
  they become commands.  The MMS sends stop and restart-inhibit commands in
  emergencies.  Recorded as register assumption V16-A05.
- 2026-12-22.  Yaw sweeps to plus and minus 90 degrees and free-wheeling speed
  against wind speed are agreed with CPP for the next wind tunnel test.
- 2026-12-21.  In every Hover repository the repository holds the document of
  truth, and SharePoint holds time-specific snapshots, flowing one direction only.
- 2026-12-21.  The scenario register database moves into its repository root as the
  tracked document of truth, with a lossless SQL dump regenerated by a pre-commit
  hook.  The exported workbook is derived and is not tracked.
- 2026-12-18.  Standing repository conventions for every Hover repository, recorded
  in `claude/github-repo-conventions.md` in the Personal - AI Stuff project: one
  canonical filename inside a repository with no date and no version, the version
  carried in the git tag, and date-prefixed snapshots on SharePoint and OneDrive
  only.
- 2026-12-18.  The risk register workbook is the source of truth and is edited
  directly in Excel.  The text source it was generated from is the historical
  record of v1.0 to v1.3 only.
- 2026-12-18.  The turbine controller is named CHEWE, standing for Controls for
  Hover Energy Wind Equipment, and the MMS is named Solo.  This supersedes the
  earlier rename candidates, which were evaluated and not taken.
- 2026-12-17.  A mechanical brake is committed, required to slow the rotor safely
  in a runaway fault.  With the brake committed, the generator is selected on power
  across the wind spectrum weighed against cost, cooling, and mass, rather than on
  braking authority.
- 2026-12-17.  The diverter changes for the HE4.5, with the central shaft extended
  upward to meet the diverter roof through a bearing.  This supersedes the earlier
  position that the diverter carries over unchanged from the HE4.3.
- 2026-12-15.  Risk register framing: one integrated register categorized by risk
  type rather than separate safety, development, and bankability documents, with
  scope extended past the five subsystems to site and delivery.  Inherent scores
  stand as assessed, and consequence bands are not widened to reduce the appearance
  of risk.
- 2026-12-14.  Over-speed protection must be independent of the generator, because
  no candidate generator can arrest a runaway rotor.  Both candidates stay; neither
  was dropped on over-speed grounds.
- 2026-12-07.  Division of labor on workbook releases: Claude builds the file and
  runs add, commit, and tag; Garrett opens the file in Excel, saves it, and pushes.
- 2026-12-03.  Solidity convention: solidity means N\*c/R, which is 0.940 for this
  rotor.  N\*c/(2\*pi\*R) is circumference coverage and is never called solidity.
- 2026-12-03.  Hover code moves to Git and GitHub, with working copies under
  `C:\github\` deliberately outside OneDrive, SharePoint, and Synology sync.
- Committed in the design register without a single recorded date: minimum
  operating temperature of minus 30 degrees Celsius, failure containment as an
  explicit structural requirement, and three blades of NACA 0021 section at 3
  degrees preset pitch nose out from the shaft.
- 2026-10.  All current patent claims stay together in one nonprovisional filing,
  with trimming decided later if needed.
- 2026-05-30.  U.S. provisional patent application filed, Hover reference 899,
  naming Chris Griffin, Garrett Moran, and Samson Bienstock, assignee Hover Energy
  LLC.
- Direction rather than commitment, each with its status in the design register:
  blade construction as two aluminum extrusions split chordwise, the blade safety
  tether, internal blade heating, diverter yaw as an aerodynamic brake, a
  spring-applied fail-safe brake action, and a brake torque class.
- No decision has been made on whether S&C Electric GridMaster is adopted as the
  supervisory layer of MMS 2.0.

## Open questions
Updated: 2026-12-30

- The next CPP wind tunnel campaign is the single largest blocker.  Section 9 of
  `claude/HE4.5-design-decision-register.md` lists what it must return: the
  full-scale power coefficient on a stated reference area and configuration, where
  the peak sits against tip speed ratio, the yaw sweep, torque below tip speed
  ratio 2.0, a bare-rotor run to measure the diverter's augmentation, and a
  Reynolds sweep to measure the scaling slope rather than assume it.
- Six design questions wait on Garrett, listed in section 10 of the same document.
  The three that block the most other work are which of three duties the mechanical
  brake must perform, what sets the structural rotor speed limit in place of the
  329 rpm placeholder, and blade wall thickness.
- Generator selection carries two unresolved supplier questions: the Siemens
  1FW3208 is documented as unsuitable for outdoor operation, calls for water
  cooling, and rates its bearings to minus 15 degrees Celsius against the minus 30
  requirement; and Alxion does not publish peak torque for the alternator variant.
- The analysis behind the 133 mph survival wind rating leaves out wind load on the
  rotor, and no other analysis is known.
- Whether turbine fault code families reference Siemens S120 and 1FT7136 fault
  group nomenclature or remain generic.
- Whether the diverter roof shaft connection is co-located with the existing
  shroud-top bearing assembly or is a separate structural interface point.  Flagged
  in the VAWT SRD and awaiting confirmation.
- Seven register decisions, A to G, wait on Garrett, including three drafted
  scenarios and the scope of islands formed by a genset.  They are listed in
  `activity/hover-energy/controls-scenario-register.md`.
- Formal USPTO and state trademark searches and domain and handle availability
  checks on CHEWE and Solo have not been done, and are to be kept open and tracked
  rather than treated as closed.
- Whether the Engineering SharePoint review should repeat the technical library
  review as an independent check.  Raised 24 December 2026 and undecided.
- A Google API key printed in SharePoint folder 05 has not yet been revoked.

## Where the work lives
Updated: 2026-12-30

- Seven private repositories on the `gmmoran-kgm` GitHub account, which is
  Garrett's KGM consultancy account.  Hover Energy has no GitHub organization
  available, so the repositories start there with a possible shift to a company
  organization later.  Commits are authored as garrett.moran@kgmconsultants.com.
- `hover-vawt-aero` holds the DMST solver and the 3D vortex model at the stable
  filenames `dmst_code.py` and `vortex_model.py`, with tags prefixed by solver.
- `hover-performance-workbook` holds the performance and annual energy production
  workbook.  It is the reference implementation for the repository conventions, and
  where the written conventions and that repository disagree, the repository wins.
- `hover-controls-scenario-db` holds the toolkit and `mms_register.db` at its root,
  which is the document of truth, with `fingerprint/mms_register.sql` as its
  derived text dump.
- All seven repositories are on branch `main`.
- `hover-microgrid-risk-register` holds the risk register workbook, which is the
  source of truth and is edited directly in Excel.
- `hover-digital-twin` holds the siting and marketing tool.
- `hover-engineering-index` holds the Engineering SharePoint review.  Only
  `scripts/` and the register are tracked; the manifest and text mirror sit in
  gitignored directories inside the repository folder.
- `hover-technical-library` holds the technical library review: the paper records,
  the per-paper summaries, the extracted text mirror, and the gathered questions.
- One writer per repository across the two review efforts.  The library review
  writes only to `hover-technical-library`, the SharePoint review only to
  `hover-engineering-index`, and each may read the other.
- The Engineering SharePoint syncs locally to
  `C:\Users\garre\Hover Energy\Hover - Engineering`.
- SharePoint and OneDrive hold date-prefixed snapshots exported at release points.
  These remain the official company copies and are never edited.
- Two SharePoint locations are retired and must not be worked in: the old scenario
  register folder under `25. Controls`, where an edit would change a stale
  database, and `08. Python Modeling Tools`, which keeps run outputs and the
  original dated snapshots only.
- The Claude project "Work - Hover" holds the working documents, including the
  design decision register, the repository conventions, the SharePoint index and
  contradiction list, the open item list for both reviews, the library synthesis,
  and the solver capability register.

## What other projects need to know about this one
Updated: 2027-01-02

- Hover Energy owns every file and result Hover pays to have developed.  The
  repositories are private on the KGM consultancy account because Hover has no
  GitHub organization, not because the work is Garrett's.
- Garrett is bound by a nondisclosure agreement with Hover and through it is
  covered by Hover's own agreements for all material Hover holds.  That question is
  settled and is not to be reopened.
- S&C Electric GridMaster content stays internal to Hover under a mutual
  nondisclosure agreement, out of git and out of the default register export.
- The rule that a repository holds the document of truth and SharePoint holds dated
  snapshots was set here and governs every Hover repository.  The Hover-specific
  conventions are in `claude/github-repo-conventions.md` in the Personal - AI Stuff
  project, which owns machine-wide repository convention.
- Solidity is quoted in three conventions that reconcile exactly for this rotor, so
  check which convention a quoted number uses before comparing it.  The definitions
  are in `GLOSSARY.md`.
- CHEWE and Solo have no trademark or domain clearance, so neither name is cleared
  for external use.
- No HE4.5 performance figure should be reused without its basis, its
  configuration, and its date.  The power coefficient basis is unresolved, several
  earlier figures have been retired, and values from different configurations or
  runs are not to be combined into a single range.
- CPP documents predating 2026 are treated as suspect and their results as
  questionable.  CPP work from 2026 is treated as accurate.
- The design basis is standard sea-level air, not the Erie, Colorado site where
  Garrett is based.  The turbines will not operate there.
- The 1:20 scale display model of the rotor is printed on hardware owned by the 3D
  Printing project.
- Two topics are closed by Garrett's instruction and are not to be raised unless he
  raises them first: the request to CPP for the raw wind tunnel data, and the root
  cause of the old HMS Eaglet turbine failures.

## Terms used only in this project
Updated: 2027-01-01

- CHEWE: Controls for Hover Energy Wind Equipment, the primary turbine controller.
- Solo: the name of the Microgrid Management System.
- CPP: the consultant that performs Hover's computational fluid dynamics and scale
  wind tunnel work on the rotor.
- CFD: computational fluid dynamics.  The CPP results quoted in this project are
  two-dimensional.
- Diverter: the shroud structure around the rotor.  Diffuser flaps are the vanes at
  its outlet.  The HE4.5 has only ever been tested with the diverter fitted.
- HE4.0, HE4.3, HE4.4: earlier turbine models.  HE4.4 is the immediate predecessor,
  and its drawings are being updated into the HE4.5.
- HMS Eaglet: an earlier installation, both of whose turbines had failures.
- ALM: Active Line Module, the regenerative front end of the SINAMICS S120.
- MG-SCN-nnn: a scenario identifier in the MMS Controls Scenario Register.
- CFG-01 to CFG-30: the register's site configurations.  CFG-01 to 15 are the base
  combinations of wind, photovoltaic, battery, and genset; CFG-16 to 30 repeat them
  with building management system integration.
- S1 to S9: the register's scenario states.  S6 is fallback or degraded, S7 is
  emergency safe-state lockout, S8 is stable hold, and S9 is closeout.  S10 to S18
  are building management system substates and are a reference menu.
- Battery BMS and building BMS: the battery management system and the building
  management system.  BMS is never written alone, because it can mean either one.
- Involvement level: how far the MMS acts in a scenario.  Level 1 is none, level 2
  is notification only, and level 3 is active command.
- RSK-nnn: a risk identifier in the microgrid risk register.
- D-nnn: an item in the HE4.5 design decision register.
- SRD and SOW: system requirements document and statement of work, the two
  document types in the HE4.5 and MMS documentation set.
- Library item and SharePoint item: item numbers repeat across the two review
  registers, so the register must always be named.
- GridMaster: S&C Electric's multi-DER controller, under evaluation as the
  supervisory layer of MMS 2.0.
- APL: Analog Power Link, the EMerge Alliance Grid of Grids standard Hover comments
  on.
- ETB: Energy Toolbase, whose Helioscope tool Hover uses for photovoltaic layouts.
