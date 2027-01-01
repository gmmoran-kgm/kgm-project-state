---
project: Home Lab
effort: X2D dashboard and printing handoff
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# X2D dashboard and printing handoff

Two pieces of work at the boundary with the 3D Printing project: moving the
printing record out of this project on 23 December 2026, and the Home Assistant
dashboard for the printer, which stays here because it is a Home Assistant item.
The printing work itself is recorded in the 3D Printing project and in
`activity/3d-printing/x2d-commissioning-print-queue.md`.  The dashboard step list
is in the Home Assistant section of `claude/HomeLab_ToDo.md`.

## 2026-12-31, activity file audit and backfill

Work ran 23 and 28 December 2026 across two chats, "3D printing records extract"
(23 December) and "Bambu X2D dashboard" (28 December).  This section was written
on 31 December 2026 from `claude/HomeLab_ChangeLog.md` and
`claude/HomeLab_ToDo.md`, after an audit found neither piece had an activity file
in this project.

**Done.**

- Produced a seven-part factual extract on 23 December for transfer to the new
  project, covering the devices with radios and their switches, reserved
  addresses and locations, the basement rack, the two patch fields, the unmounted
  hardware, the printing-related to-do entries, and the 19 December change log
  entries quoted verbatim.
- Worked to Garrett's stated rules for that extract, which are the reason it is
  usable: report only what the documents record, write "not recorded" rather than
  infer, give no advice, and preserve the detail a fabricator would need.
- Recorded what the extract established by its absence, which is as useful as
  what it found: no to-do entry names a printed part, switch port numbers are
  intentionally undocumented, rack free space and the leak sensor dimensions are
  not recorded, and no change log entry postdates 19 December 2026.
- Removed both pointers to `claude/HomeLab_3DPrinting.md` from
  `claude/HomeLab_State.md` at Garrett's request, the one in the documentation
  section and then the one in the file's own explanatory header, and logged both
  removals.  No reference to that file now remains anywhere in the state file.
- Left `claude/HomeLab_3DPrinting.md` in place as a 19 December snapshot rather
  than deleting it, which was Garrett's choice on 28 December.  A header block was
  added and the last-updated line replaced with a frozen date.  Where it disagrees
  with the version in the 3D Printing project, that project is correct.
- Corrected two assumptions behind the dashboard request on 28 December.  The
  model is the X2D, and the screenshot Garrett worked from shows a different
  machine with a nine-tray material system and a nine-position tool changer, so
  the X2D's two nozzles and four-slot system mean the layout cannot match tile
  for tile.
- Recorded the dashboard as a Medium item with twelve sub-items, covering the
  connection mode, the address reservation, the integration, the entities to
  confirm, the optional camera, the five cards the integration ships, whether
  controls belong on the view at all, notifications, and optional energy
  metering.
- Recorded the central decision the item turns on, and recorded it as undecided.
  Bambu Cloud gives all the sensor readings but makes only the chamber light
  controllable, while local mode with developer access gives sensors and controls
  but stops remote monitoring from the phone application.  Firmware enforces the
  split, so it cannot be worked around.
- Confirmed with Garrett that the printer is physically installed and working as
  of 28 December and that the Home Assistant integration is not yet installed, so
  the item is unstarted but unblocked.

**Tried and not kept.**

- Matching the screenshot tile for tile.  It is a layout reference rather than a
  target, for the reasons above.
- Deleting `claude/HomeLab_3DPrinting.md` when the workstream moved.  Garrett
  chose to mark it superseded instead.
- One edit that failed on a text mismatch, recorded because it cost a retry: the
  file read "the house and the home lab" without the Oxford comma the edit
  assumed.  Re-read a file and copy its text exactly before editing it.

**Where it stands.**

- The connection mode is undecided, and it is the one decision worth settling
  before anything is installed, because it governs what the dashboard can do.  It
  is carried as an open question in `home-lab.md`.
- The dashboard is unstarted.  Nothing has been reserved, installed, or built.
- Two sub-items still cite `claude/HomeLab_3DPrinting.md` and await Garrett's
  go-ahead to repoint them at the 3D Printing project.
- Three decisions within the item are open and are Garrett's: whether print
  controls belong on the view or whether it stays read-only, which notifications
  are wanted, and whether the printer goes on a metering plug for energy and cost
  per print.  Of the notifications, the material humidity alert is the one with
  lasting value, given the storage requirement recorded on the printing side.
- A Claude session in this project cannot read the 3D Printing project's files,
  so anything needed from there crosses as a message Garrett forwards, or through
  this repository.
