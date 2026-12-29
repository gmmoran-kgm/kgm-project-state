---
project: Home Lab
aliases: [Home Lab, home labbing, Home Labbing project, Personal - Home Lab]
keywords: [Proxmox, Home Assistant, Synology, eero, Xcel, solar, sump pump, mail automation, Uptime Kuma]
description: Garrett Moran's home lab, covering the network, the Proxmox host and its guests, the Synology network attached storage, Home Assistant monitoring and energy billing, and the mail automation service in container 102.
repositories:
  - C:\github\homelab-mail-automation
---

# Home Lab

## Purpose
Updated: 2026-12-28

- The home network, servers, storage, monitoring, and household equipment at
  Garrett Moran's house in Erie, Colorado, built from the ground up.
- Covers the physical infrastructure that other personal projects run on: the
  Proxmox host and its guests, the Synology network attached storage, the
  network itself, Home Assistant, and the monitoring instances.
- Covers the electricity, solar, heating and cooling, water, and sump pump
  monitoring built in Home Assistant, including the Xcel billing model.
- Owns the mail automation service for Kelly Moran as a running service: the
  container, the credentials, the scripts, and the delivery path.
- Covers the viewer for the daily personal newspaper, The Garrett Gazette.  The
  generator runs in the AI Stuff project and is not covered here.
- 3D printing was a workstream of this project and moved out into its own
  project on 23 December 2026.
- Does not hold company work.  This is a personal project, and no part of it is
  monetized.

## Current state
Updated: 2026-12-28

- The network is flat: one subnet, 192.168.4.x, with an eero Pro mesh providing
  both DHCP and DNS from the basement gateway at 192.168.4.1.  One compromised
  device can reach the network attached storage, Proxmox, and Home Assistant.
- There is no uninterruptible power supply on the basement rack, and an outage
  has taken the Proxmox host down before.
- The Proxmox host is an HP ProDesk 600 G6 Mini at 192.168.4.65, running
  Proxmox VE 9.2.21, with 16 GB of memory in total and no PCIe slot.  It
  carries CT 100 (Uptime Kuma), VM 101 (Home Assistant), and CT 102
  (`mail-summary`, the mail automation).
- The network attached storage is a Synology DS720+ at 192.168.4.54, two 4 TB
  drives in RAID 1, about 3.6 TB usable, 2.8 TB used as of 17 December 2026.  A
  replacement pair of 10 TB drives is planned and not bought.
- That one device holds the only copy of the Proxmox guest backups, the Home
  Assistant backups, the work laptop backup, the family photos, and the 260 GB
  open-weights model archive.  RAID 1 protects against one drive failing and is
  not a backup.  The second unit, a DS214play, is not set up.
- Home Assistant runs as a virtual machine at 192.168.4.39 on port 80, with
  working integrations for SmartThings, Tesla Fleet, the Tesla Wall Connector,
  both Xcel smart meters, Nest, Govee, Ring, Rachio, EyeOnWater, and Synology.
- Both Xcel meters are integrated: 910, the house net meter, and 911, the
  photovoltaic production meter.  A full time-of-use billing model is built in
  Home Assistant, covering the current price, the bill cycle, a bill estimate,
  electric vehicle charging cost, and heating and cooling cost per system.
- Xcel confirmed on 17 December 2026 that the account has moved from the
  time-of-use rate (RE-TOU) to the flat rate (R-OO).  The effective date is not
  known.  Home Assistant is still priced for time-of-use and must be switched.
- Solar is 7.44 kW direct current, 24 modules installed in 2018, owned outright
  rather than leased.  Production over twelve months was 10,448 kWh.
- Monitoring is two independent Uptime Kuma instances, one in CT 100 and one on
  a Raspberry Pi, each watching the other's host.  Grafana and Prometheus are
  not installed.  Every alert reaches the iPhone through the public ntfy.sh
  service.
- The Yahoo inbox cleanup for Kelly Moran has run nightly in CT 102 since 23
  November 2026.  The morning email summary is designed and not built.  CT 102
  is watched by neither Uptime Kuma instance and the cleanup has no failure
  alert.
- The mail automation source was placed under version control on 28 December
  2026.  The live files in CT 102 have not been imported yet, so the repository
  and the container are not yet proven identical.
- The daily newspaper is published to a private Claude artifact and read on the
  iPhone, republished unattended each morning.  The Kindle path is paused
  indefinitely.
- No language model runs anywhere in the lab.  Ollama and two small models
  remain installed on the 2011 MacBook Pro from the November 2026 test, and
  nothing uses them.
- Security posture: nothing appears exposed to the Internet, and the entries
  checked carry no port forwards.  The inside of the network is weaker.  Many
  logins reuse the same password, there is no second factor on the Proxmox,
  Home Assistant, Synology, or eero logins, and secure shell on the network
  attached storage should be disabled but is unverified.

## Decisions made and their dates
Updated: 2026-12-28

- 2026-12-28.  The mail automation source is version controlled in
  `homelab-mail-automation`.  The repository is canonical and container 102 is
  a deployed copy, so the source is edited in the repository and deployed,
  never edited in the container.  Claude never pushes it.
- 2026-12-25.  The newspaper is named The Garrett Gazette, renamed from The KGM
  Chronicle.  The slug and the address did not change.
- 2026-12-25.  Sump pump backup takes two separate approaches: a spare pump on
  the basement shelf for mechanical failure, and an inverter-type backup
  running the existing pump from a sealed absorbed glass mat deep-cycle battery
  for power failure.  A second pit pump, a water-powered backup, a generator,
  and a home battery were all ruled out.
- 2026-12-23.  The newspaper viewer is a Claude artifact read on the iPhone,
  refreshed by republishing the page rather than by an artifact database.
- 2026-12-23.  The Kindle e-ink path for the newspaper is paused indefinitely.
- 2026-12-23.  3D printing moves out of this project into its own project.
- 2026-12-17.  Home Assistant stays priced for time-of-use until the
  late-December bill shows the flat rate in effect.
- 2026-11-21.  Kelly Moran's email automation runs in container 102 on the
  Proxmox host, not on a Windows machine, and does not use pay-per-use billing.
- 2026-11-21.  The morning summary is delivered as an ntfy push to Kelly
  Moran's iPhone, not sent from her Gmail account.
- 2026-11-09.  Move the Xcel electric account from the time-of-use rate to the
  flat rate.
- 2026-11-07.  The MacBooks are not used for general-purpose local AI.
- 2026-11-07.  Records are kept as separate documents with one job each:
  current fact, open work, and history.  The earlier files, which embedded
  every previous version inside themselves, were retired.
- Recorded 2026-12-28.  The eero stays as DHCP and DNS.
- Recorded 2026-12-28.  Home Assistant runs as a virtual machine, not in
  Docker.
- Recorded 2026-12-28.  Home Assistant never switches the sump pump's power.
  Sump monitoring is read-only.
- Recorded 2026-12-28.  The two Uptime Kuma instances stay independent.
  Grafana, if added, does not replace them.
- Recorded 2026-12-28.  Existing equipment is used first.  No purchases without
  a clear need.
- Recorded 2026-12-28.  No password, token, private key, full serial number,
  application password, ntfy topic name, or correspondent address is recorded
  in any project document.
- Recorded 2026-12-28.  Two tests Garrett removed stay removed unless he asks
  again: the Govee leak-event notification test and the Nest setpoint write
  test.

## Open questions
Updated: 2026-12-28

- The full list of open work is `claude/HomeLab_ToDo.md` in the Home Labbing
  Claude project and is not restated here.
- Which project owns each AI workstream has not been decided.  A suggested split
  is recorded as a suggestion in `claude/HomeLab_AIStuff_Handoff.md`, section 8.
- Whether the open-weights model archive gets a second copy on the DS214play.
  It exists today on one RAID 1 pair only.
- What to do about 333.4 GB of file versions on the network attached storage.
  Those versions are the point-in-time recovery on the primary laptop backup, so
  the choice is not a disk-space question alone.
- Whether secure shell on the network attached storage is currently disabled.
  Unverified since 17 December 2026.
- The Xcel flat rate effective date, and whether net metering and the Rollover
  Bank work the same way on it.  Neither has been confirmed by Xcel.
- Whether an uninterruptible power supply goes in, and at what size.  The rack
  load has never been measured.
- Whether the eero has universal plug and play enabled, and whether Synology
  QuickConnect is enabled.  Both are unchecked, and both gate any remote access
  path.
- Whether the Bambu Lab X2D printer is read through Bambu Cloud or LAN mode.
  The choice is exclusive: cloud gives sensor readings with no control, LAN mode
  gives control but stops remote monitoring from the phone application.
- Whether Claude is connected to Home Assistant at all.  Garrett is hesitant,
  and the plan stops at read-only unless he states otherwise.

## Where the work lives
Updated: 2026-12-28

- `C:\github\homelab-mail-automation` holds the source for the two mail jobs in
  container 102.  Its own `AGENTS.md` carries the ground rules, the deployment
  steps, and the push policy.
- The Claude project "Personal - Home Lab" holds the working documents:
  `claude/HomeLab_State.md` for current fact, `claude/HomeLab_ToDo.md` for open
  work, `claude/HomeLab_ChangeLog.md` for history,
  `claude/HomeLab_EmailAutomation.md` for the mail automation,
  `claude/HomeLab_NewspaperViewer.md` for the newspaper viewer,
  `claude/HomeLab_LocalAI_DecisionRecord.md` for the local AI hardware
  decision, and `claude/HomeLab_AIStuff_Handoff.md` for the transfer to the AI
  Stuff project.
- `claude/HomeLab_State.md` is the document of truth for every current fact
  about the lab.  Where the change log or the handoff disagrees with it, it is
  correct.
- `claude/HomeLab_3DPrinting.md` is a 19 December 2026 snapshot and is no longer
  maintained.  The live document is in the 3D Printing project.
- `claude/HomeLab_AIStuff_Handoff.md` is a point-in-time copy prepared on 19
  December 2026, not a maintained state file.
- The open-weights model archive is the `ai_models` share on the Synology
  DS720+, with thirteen SHA-256 manifests at the share root and a second copy of
  those manifests on the work laptop.
- Kelly Moran's application passwords live only in container 102, readable by
  root alone, and are never copied anywhere else.
- The network diagram `Home_Lab_Network_Architecture_v1.2_2026-11-07.drawio` is
  held by Garrett outside any project.  It is not final and predates container
  102.
- Home Assistant's own configuration is not under version control.
- This project has no SharePoint folder and no company document set.  It is
  personal work.

## What other projects need to know about this one
Updated: 2026-12-28

- Hardware facts are recorded once, in `claude/HomeLab_State.md`.  Read them
  from there rather than copying them into another project.
- The Proxmox host has 16 GB of memory in total and no PCIe slot.  Any workload
  proposed for it competes with Home Assistant and two containers, and no
  discrete graphics card can be added without replacing the whole machine.
- Nothing in the lab can run a large language model.  The archived generation
  models are held for hardware that has not been purchased.
- There is no uninterruptible power supply, and every alert path runs over the
  Internet.  A power or Internet outage silences every alarm the lab has, at the
  moment the alarms are most needed.
- The network attached storage holds the only copy of everything it backs up.
  Treat anything stored there as having no second copy until the DS214play is
  set up.
- The work laptop is backed up to that same device, including the Hover Energy
  SharePoint sync root and the document tree holding the Hover Energy, Northern
  Lights, and Aevit folders.  Work material therefore sits on home lab storage.
- Claude never pushes `homelab-mail-automation`.  Garrett pushes.
- The daily newspaper is generated in the AI Stuff project.  Where this project
  and AI Stuff disagree about how an edition is produced, AI Stuff is correct.
- No password, token, private key, full serial number, application password,
  ntfy topic name, or correspondent address belongs in any project document.
- Written down is not the same as proven.  This project's documents mark the
  difference deliberately; see Terms.

## Terms used only in this project
Updated: 2026-12-28

- Confirmed: reported by Garrett, or shown in a screenshot or command output.
- Unverified: believed true, but not checked.
- Not tested: configured, but never proven by a real or simulated failure.
- CT 100, VM 101, CT 102: the three Proxmox guests.  CT 102 is also called
  `mail-summary`.
- Meter 910 and meter 911: the Xcel house net meter and the photovoltaic
  production meter.
- Rider multiplier: the factor by which Xcel's riders multiply the base energy
  charge on a bill, computed as the subtotal less the monthly service charge,
  divided by the energy charge.
- Backfill helper: a Home Assistant number helper holding the energy counted in
  a billing cycle before the live counters started.
