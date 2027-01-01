---
project: Home Lab
effort: Records system and network diagram
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Records system and network diagram

How the lab's record is kept, and the drawing of the network it describes: the
consolidation of the earlier layered state files, the adoption of the
three-document system on 7 November 2026, and the three-page network diagram at
version 1.2.

## 2026-12-31, activity file audit and backfill

Work ran 20 October to 8 November 2026 across three chats, "Project status
updates" (20 October), "Local AI on 2011 MacBook" (7 November), and "Ollama vs AI
models" (8 November).  This section was written on 31 December 2026, from
`claude/HomeLab_ChangeLog.md` for the November work and from the 20 October chat
itself for the consolidation, after an audit found the effort had no activity
file.

**Done.**

- Consolidated the record on 20 October.  A separate audit process had produced
  documentation that conflicted with the project's own state file.  Seven
  specific conflicts were identified, covering the two MacBooks, the Raspberry Pi
  and its earlier name-filtering install, the Dell workstream, the Dell firmware
  version, the Proxmox host address reservation, and one ambiguous file
  reference.  Garrett answered all seven directly, and a single consolidated
  state file was written from his answers.
- Raised three technical concerns at the same time, before anything was built on
  the earlier documentation: a Home Assistant port discrepancy, a possible Energy
  dashboard misconfiguration using power sensors where cumulative energy sensors
  belong, and the absence of an uninterruptible power supply ahead of a planned
  drive swap and array rebuild.
- Restructured the record on 7 November into three project documents with one job
  each: current fact, open work, and history.  This replaced the layered files,
  which embedded every earlier version inside themselves and therefore
  contradicted current facts.
- Merged the last external state and to-do export on 7 November.  Its only new
  content was the deferred private-network decision.  From that point the three
  project documents are the only working records.
- Confirmed three facts during that merge: the 2011 MacBook's address is reserved
  on the mesh router, the metering device at .78 is meter 910, and the sump pump
  alerts when the pump has not run once in 24 hours.
- Revised the network diagram to version 1.2 on 7 November, replacing the
  externally produced version 1.1.  Corrected: the mesh unit model, an unrecorded
  backhaul label, the amplifier placement, which hosts the primary monitor
  actually checks, and the Dell connection check, which is a scheduled timer and
  not a monitor.  Added: wireless clients, missing addresses, the services on the
  storage device, which Home Assistant integrations are local and which are
  cloud, the power distribution dependency, the sump pump alert paths, a failure
  scenario table, and the monitoring gaps.
- Recorded the finding that the failure analysis produced, which is the part of
  this effort with lasting consequences: a power outage stops the monitoring and
  the sump pump at the same time, because there is no uninterruptible power
  supply and the Raspberry Pi shares rack power.  That finding is what the rack
  power supply item rests on.
- Confirmed, while drawing it, which devices are wired and which are wireless:
  the Dell, both MacBooks, and the hub are wireless, the Raspberry Pi is on the
  rack power distribution unit, and the notification path is the public service.
- Removed a phantom six-port switch from all records between 26 and 28 October,
  and recorded the physical backbone and the mesh addresses.
- Established and recorded the usage discipline on 7 November: update at
  milestones rather than after every reply, and start a fresh chat in the project
  for each work session, because reprocessing the documents on every turn is what
  consumes the budget.

**Tried and not kept.**

- The layered version 1.8 state and to-do files, retired.  They embedded every
  previous version, so the current fact could not be told from the history.
- A custom HTML topology viewer, explored on 7 November and paused.
- The earlier external state and to-do files, versions 1.0 through 1.9, which are
  kept by Garrett and deliberately not stored in the project, because their
  embedded history contradicts current facts.
- Claude editing the project's own instructions field.  That field cannot be
  written from a session, so it was left for Garrett to paste in by hand.

**Where it stands.**

- The three-document system is in force and has held since 7 November.  The
  current-fact document is the document of truth; where the history or a handoff
  disagrees with it, it is correct.
- The version 1.2 diagrams have not been reviewed and marked final, and they
  predate container 102, so they do not show the mail automation container at
  all.  That review is a High item.
- The service failure relationships and monitoring gaps drafted on page 3 of
  version 1.2, being the failure scenario table, the sump pump alert paths, and
  five named gaps, have not been reviewed, and no decision has been taken on
  which gaps to act on.
- The diagram file is held by Garrett outside any project.
- Switch port assignments are deliberately not recorded anywhere, and that is a
  choice rather than an omission.
