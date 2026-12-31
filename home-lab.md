---
project: Home Lab
aliases: [Home Lab, home labbing, Home Labbing project, Personal - Home Lab]
keywords: [Proxmox, Home Assistant, Synology, eero, Xcel, solar, sump pump, backups, mail automation, Uptime Kuma, SmartThings]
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
- Covers the smart home equipment, the media services on the network attached
  storage, and the laptops and single-board computers on the network.
- Owns the mail automation service for Kelly Moran as a running service: the
  container, the credentials, the scripts, the schedule, and the delivery path.
- Covers the viewer for the daily personal newspaper, The Garrett Gazette.  The
  generator runs in the AI Stuff project and is not covered here.
- 3D printing was a workstream of this project and moved out into its own
  project on 23 December 2026.
- Does not hold company work.  This is a personal project, and no part of it is
  monetized.
- Which project owns each AI workstream is not settled.  See Open questions.

## Current state
Updated: 2026-12-31

- The network is flat: one subnet, 192.168.4.x, with an eero Pro mesh providing
  both DHCP and DNS from the basement gateway at 192.168.4.1.  One compromised
  device can reach the network attached storage, Proxmox, and Home Assistant.
- The wired path is an ARRIS SURFboard S33 modem, the basement eero, an Araknis
  24-port switch, and a TP-Link 16-port switch.  Three eero Pro 6 units run on
  wired backhaul and one garage extender runs wireless.
- Switch port assignments are deliberately not recorded anywhere.
- There is no uninterruptible power supply on the basement rack.  An outage has
  taken the Proxmox host down before, and the Raspberry Pi shares rack power, so
  a single outage takes both monitoring instances with it.
- The Proxmox host is an HP ProDesk 600 G6 Mini at 192.168.4.65, running
  Proxmox VE 9.2.21, with 16 GB of memory in total and no PCIe slot.  It
  carries CT 100 (Uptime Kuma and the Dell check scripts), VM 101 (Home
  Assistant), and CT 102 (`mail-summary`, the mail automation).
- The host suffered a network adapter transmit hang in October 2026 and was
  recovered by turning off TCP segmentation offload, made persistent in the
  interfaces file and confirmed to survive a restart.  The root cause was never
  proven and Garrett closed the investigation.
- The network attached storage is a Synology DS720+ at 192.168.4.54, two 4 TB
  drives in RAID 1, about 3.6 TB usable, 2.8 TB used as of 17 December 2026.  A
  replacement pair of 10 TB drives is planned and not bought.
- That one device holds the only copy of the Proxmox guest backups, the Home
  Assistant backups, the work laptop backup, the family photos, and the 260 GB
  open-weights model archive.  RAID 1 protects against one drive failing and is
  not a backup.  The second unit, a DS214play, is not set up.
- Backups that exist: weekly Proxmox jobs for CT 100 and VM 101, a separate
  weekly job for CT 102, and encrypted daily Home Assistant backups.  No restore
  of any kind has ever been tested.
- The work laptop is backed up by the Synology Drive client, one direction, at
  three retained versions.  Those versions occupy 333.4 GB.  The task's file
  filters have never been read, so what it excludes is unknown.
- Family photos are copied from iPhones by hand and are not synchronized.
- Home Assistant runs as a virtual machine at 192.168.4.39 on port 80, with
  working integrations for SmartThings, Tesla Fleet, the Tesla Wall Connector,
  both Xcel smart meters, Nest, Govee, Ring, Rachio, EyeOnWater, and Synology.
  Its own configuration is almost entirely user interface helpers held in
  `.storage` rather than YAML.
- Both Xcel meters are integrated: 910, the house net meter, and 911, the
  photovoltaic production meter.  A full time-of-use billing model is built in
  Home Assistant, covering the current price, the bill cycle, a bill estimate, a
  projected bill, electric vehicle charging cost, and heating and cooling cost
  for each of the two systems.
- Xcel confirmed on 17 December 2026 that the account has moved from the
  time-of-use rate (RE-TOU) to the flat rate (R-OO).  The effective date is not
  known.  Home Assistant is still priced for time-of-use and must be switched.
- The Home Assistant bill cycle does not match the one Xcel bills.  The meter
  read period ends about five days before the printed read date.
- Solar is 7.44 kW direct current, 24 modules installed in 2018, owned outright
  rather than leased or on a power purchase agreement.  Production over twelve
  months was 10,448 kWh.  Nobody but Garrett watches it for faults, and he
  cannot service it himself.
- Heating and cooling is two gas furnaces with humidifiers, two central air
  conditioners, and two 49 gallon gas water heaters, all nine years old as of
  December 2026.  Furnace electricity is measured; air conditioner draw is a
  placeholder awaiting a summer measurement.
- The electrical service is a 200 A Eaton main panel with two subpanels.  The
  vehicle is a 2022 Model Y on a 240 V, 60 A Tesla Wall Connector, set to charge
  off-peak only.
- Smart home equipment is a SmartThings Zigbee hub, two Nest thermostats, a Ring
  doorbell and three wired cameras, two myQ openers, two Schlage locks, Lutron
  Caseta with a Smart Bridge Pro 2, Govee leak sensors, an EyeOnWater meter,
  Rachio irrigation, Nest Protect and First Alert alarms, and Third Reality
  plugs, one of which meters the sump pump.
- The sump pump has no battery backup and no secondary pump.  Monitoring is a
  48-hour no-run alert and a Govee high-water sensor.  A real no-run alert has
  never fired, and a SmartThings outage would silently block it.
- Monitoring is two independent Uptime Kuma instances, one in CT 100 and one on
  the Raspberry Pi, each watching the other's host.  Grafana and Prometheus are
  not installed.  Every alert reaches the iPhone through the public ntfy.sh
  service, so every alert path depends on the Internet.
- There is no outside dead man's switch, so a power, Internet, or gateway outage
  is the one class of failure nothing can report.
- The Yahoo inbox cleanup for Kelly Moran has run nightly in CT 102 since 23
  November 2026, moving junk to Trash and never deleting permanently.  The
  morning email summary is designed and not built.  CT 102 is watched by neither
  Uptime Kuma instance and the cleanup has no failure alert.
- The mail automation source was placed under version control on 28 December
  2026.  The live files in CT 102 have not been imported, so the repository and
  the container are not yet proven identical, and the archived service and timer
  files predate the current configuration.
- The daily newspaper viewer is complete.  The edition is published to a private
  Claude artifact and read on the iPhone from a Home Screen icon, republished
  unattended each morning.  The Kindle path is paused indefinitely, and the
  device cannot reach any secure address at all.
- Nothing in this project now watches the newspaper generator, which runs in the
  AI Stuff project.  A generator change that dropped the viewport or safe-area
  template changes would not be caught here.
- Media is Plex running natively with no Plex Pass, plus Sonarr and Radarr as
  containers, left running continuously.  Prowlarr is not set up, so there is no
  automatic path from an indexer to a download.
- Other machines: a Dell XPS 13 for torrents behind a virtual private network,
  powered on by hand only; a 2011 MacBook Pro kept for experimentation; a 2012
  MacBook Pro with no permanent workload; a Raspberry Pi 3 running the secondary
  monitoring instance; three external USB drives; and an old tower whose
  specifications have never been recorded.
- No language model runs anywhere in the lab.  Ollama and two small models
  remain installed on the 2011 MacBook Pro from the November 2026 test, and
  nothing uses them.
- Security posture: nothing appears exposed to the Internet, and the entries
  checked carry no port forwards.  The inside of the network is weaker.  Many
  logins reuse the same password, there is no second factor on the Proxmox,
  Home Assistant, Synology, or eero logins, and secure shell on the network
  attached storage should be disabled but is unverified.
- Documentation: the three-page network diagram is at version 1.2, has not been
  reviewed as final, and predates container 102.
- The work laptop is expected to be replaced in about a year to eighteen months,
  after which it becomes available for home lab use.

## Decisions made and their dates
Updated: 2026-12-31

- 2026-12-28.  Only the mail automation code gets a repository.  It is the one
  body of hand-written source in the lab carrying a real revision history.
- 2026-12-28.  The project documents are deliberately not version controlled.  A
  Git working copy would become a second place recording current state, which is
  the failure the three-document split exists to prevent.
- 2026-12-28.  The Home Assistant configuration is deliberately not version
  controlled yet.  Nearly all of that work is user interface helpers held in
  `.storage`, so a repository of the configuration directory would capture the
  automations and miss the whole time-of-use and heating and cooling sensor
  chain.  Migrating those helpers into YAML packages is the prerequisite.
- 2026-12-28.  The mail automation repository is canonical and container 102 is
  a deployed copy, so the source is edited in the repository and deployed, never
  edited in the container.
- 2026-12-28.  Claude never pushes that repository.  Garrett pushes.  The reason
  is that a credential committed locally can be amended out of history, while one
  already pushed has to be treated as exposed, and the passwords at stake are
  Kelly Moran's.
- 2026-12-28.  The newspaper viewer is done and the effort is closed.  The
  Kindle path stays paused rather than cancelled.
- 2026-12-25.  The newspaper is named The Garrett Gazette, renamed from The KGM
  Chronicle.  The slug and the address did not change.
- 2026-12-25.  Sump pump backup takes two separate approaches: a spare pump on
  the basement shelf for mechanical failure, and an inverter-type backup
  running the existing pump from a sealed absorbed glass mat deep-cycle battery
  for power failure.  A second pit pump, a water-powered backup, a generator,
  and a home battery were all ruled out, the first two for want of pit space and
  a water hookup and the last two on cost.
- 2026-12-23.  The newspaper viewer is a Claude artifact read on the iPhone,
  refreshed by republishing the page rather than by an artifact database.
- 2026-12-23.  The Kindle e-ink path for the newspaper is paused indefinitely.
- 2026-12-23.  No morning notification for the newspaper for now.
- 2026-12-23.  3D printing moves out of this project into its own project, and
  every pointer to the 3D printing file is removed from the state file.
- 2026-12-17.  Home Assistant stays priced for time-of-use until the
  late-December bill shows the flat rate in effect.
- 2026-12-15.  No AI hardware purchase, because the market is inflated by the AI
  memory shortage.  A price recheck is scheduled for 5 April 2027.
- 2026-12-15.  Archive only the open-weights models that current or planned
  hardware can run.  Frontier-class models wait for the storage expansion.
- 2026-11-10.  No solar forecast integration.  The two roof faces would need two
  planes, and a forecast has little use on a flat rate.
- 2026-11-10.  A low daily production alert rather than a midday power-threshold
  alert, because Garrett owns the array and nobody else watches it.
- 2026-11-10.  Meter 911 replaces the Tesla-calculated figure as the Energy
  dashboard solar source, because the Tesla figure loses production whenever its
  readings stall.
- 2026-11-09.  Move the Xcel electric account from the time-of-use rate to the
  flat rate.
- 2026-11-07.  The MacBooks are not used for general-purpose local AI.
- 2026-11-07.  Records are kept as separate documents with one job each:
  current fact, open work, and history.  The earlier files, which embedded
  every previous version inside themselves, were retired.
- 2026-11-07.  The old Transmission and OpenVPN torrent stack is removed from
  the network attached storage.  Sonarr and Radarr stay running continuously.
- 2026-11-07.  The storage upgrade is two 10 TB drives at about $460 each or
  less.  That price is the ceiling, not an estimate.
- 2026-11-01.  Tailscale is deferred, and the preferred design remains a
  travel-only exit node on an existing MacBook rather than new always-on
  hardware.
- Recorded 2026-12-28.  The eero stays as DHCP and DNS.
- Recorded 2026-12-28.  Home Assistant runs as a virtual machine, not in
  Docker.
- Recorded 2026-12-28.  Home Assistant never switches the sump pump's power.
  Sump monitoring is read-only, and the existing scheduled plug restart stays.
- Recorded 2026-12-28.  The two Uptime Kuma instances stay independent.
  Grafana, if added, does not replace them.
- Recorded 2026-12-28.  Existing equipment is used first.  No purchases without
  a clear need.
- Recorded 2026-12-28.  The Dell runs only when manually turned on.  No
  unattended torrenting, and any link from the download client to Sonarr or
  Radarr keeps a manual approval gate.
- Recorded 2026-12-28.  Media naming keeps the full quality tag, omits the
  codec, and gives every film its own folder.
- Recorded 2026-12-28.  Notifications are plain text with no emoji characters.
- Recorded 2026-12-28.  No password, token, private key, full serial number,
  application password, ntfy topic name, or correspondent address is recorded
  in any project document.
- Recorded 2026-12-28.  Two tests Garrett removed stay removed unless he asks
  again: the Govee leak-event notification test and the Nest setpoint write
  test.

## Open questions
Updated: 2026-12-28

- The full list of open work is `claude/HomeLab_ToDo.md` in the Home Labbing
  Claude project and is not restated here.  What follows is only the questions a
  decision has to answer.
- Which project owns each AI workstream has not been decided.  A suggested split
  is recorded as a suggestion in `claude/HomeLab_AIStuff_Handoff.md`, section 8.
- Whether an uninterruptible power supply goes in, and at what size.  The rack
  load has never been measured.
- Whether the rack power distribution unit has surge suppression.  If it does, it
  cannot sit on a UPS output and has to be replaced first, so this gates the UPS.
- Whether the open-weights model archive gets a second copy on the DS214play,
  and whether the DS214play receives the 4 TB drives after the upgrade.
- What to do about 333.4 GB of file versions on the network attached storage.
  Those versions are the point-in-time recovery on the primary laptop backup, so
  the choice is not a disk-space question alone.
- What the Synology Drive backup task's file filters exclude.  They have never
  been read, and a filter skips files silently with no error.
- Whether secure shell on the network attached storage is currently disabled.
  Unverified since 17 December 2026.
- The Xcel flat rate effective date, whether net metering and the Rollover Bank
  work the same way on it, and the minimum time before switching back.  None has
  been confirmed by Xcel.
- How to handle the read-date offset: keep resetting on the printed date and
  compare at the real read date each month, or reset on an estimated real read
  date.
- Whether the eero has universal plug and play enabled, and whether Synology
  QuickConnect is enabled.  Both are unchecked, and both gate any remote access
  path.
- Whether a Proxmox backup restore actually works.  Never tested, and there is no
  written recovery procedure.
- Whether container 102's hostname survives a restart, and whether its address
  reservation exists on the eero.  Both unverified.
- Where meter 911's long-form device identifier is registered on the Xcel
  account.  Not recorded at the time.
- Whether Claude is connected to Home Assistant at all.  Garrett is hesitant,
  and the plan stops at read-only unless he states otherwise.
- Whether the Bambu Lab X2D printer is read through Bambu Cloud or LAN mode.
  The choice is exclusive: cloud gives sensor readings with no control, LAN mode
  gives control but stops remote monitoring from the phone application.
- Whether the version 1.2 network diagrams are final.  They have not been
  reviewed and they predate container 102.
- Whether Prowlarr is set up, and whether the download client's remote-add fault
  still occurs.
- Whether a basement temperature and humidity sensor is bought, after checking
  whether any existing device already reports it.
- Whether a second photovoltaic array or a home battery is worth it.  Both studies
  are deliberately deferred until several months of measured interval data exist.

## Where the work lives
Updated: 2026-12-28

- `C:\github\homelab-mail-automation` holds the source for the two mail jobs in
  container 102.  Its own `AGENTS.md` carries the ground rules, the deployment
  steps, the Yahoo limits, and the push policy.
- The Claude project "Personal - Home Lab" holds the working documents:
  `claude/HomeLab_State.md` for current fact, `claude/HomeLab_ToDo.md` for open
  work, `claude/HomeLab_ChangeLog.md` for history,
  `claude/HomeLab_EmailAutomation.md` for the mail automation,
  `claude/HomeLab_NewspaperViewer.md` for the newspaper viewer,
  `claude/HomeLab_LocalAI_DecisionRecord.md` for the local AI hardware
  decision, and `claude/HomeLab_AIStuff_Handoff.md` for the transfer to the AI
  Stuff project.
- `claude/HomeLab_State.md` is the document of truth for every current fact
  about the lab, and it carries the detail this file deliberately omits:
  addresses, specifications, entity identifiers, rate tables, and measured
  figures.  Where the change log or the handoff disagrees with it, it is
  correct.
- `claude/HomeLab_3DPrinting.md` is a 19 December 2026 snapshot and is no longer
  maintained.  The live document is in the 3D Printing project.
- `claude/HomeLab_AIStuff_Handoff.md` is a point-in-time copy prepared on 19
  December 2026, not a maintained state file.
- The Proxmox web interface, Home Assistant, the Synology interface, and both
  monitoring instances are reached at the addresses recorded in the state file.
  Container 102 is entered from the Proxmox host shell, not over the network.
- Shares on the network attached storage: the work laptop backup, the Proxmox
  guest backups, the Home Assistant backups, the media application settings, and
  `ai_models` for the open-weights archive.  Garrett's home folder on that device
  is also mapped as a drive on the work laptop.
- The open-weights model archive carries thirteen SHA-256 manifests at the share
  root, with a second copy of those manifests on the work laptop, held off the
  storage device on purpose.
- Kelly Moran's application passwords live only in container 102, readable by
  root alone, and are never copied anywhere else.  The run reports and the rules
  file stay there too, because they name her correspondents.
- The one-off history import script and the two earlier migration scripts sit in
  `C:\github`.  The six archived script versions remain as zip files on the work
  laptop.
- The evidence from the December 2026 duplicate-file cleanup is kept on the
  network attached storage under Garrett's home folder, with its scripts.
- The remote control scripts for the download client are in the personal folder
  tree on the work laptop.
- The network diagram `Home_Lab_Network_Architecture_v1.2_2026-11-07.drawio` is
  held by Garrett outside any project.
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
  Internet through one public service.  A power or Internet outage silences
  every alarm the lab has, at the moment the alarms are most needed.
- The network attached storage holds the only copy of everything it backs up,
  and no restore has ever been tested.  Treat anything stored there as having no
  proven recovery path until both change.
- The work laptop is backed up to that same device, including the Hover Energy
  SharePoint sync root and the document tree holding the Hover Energy, Northern
  Lights, and Aevit folders.  Work material therefore sits on home lab storage,
  under a backup whose exclusion filters have never been read.
- Claude never pushes `homelab-mail-automation`.  Garrett pushes.
- Only hand-written source is version controlled here.  The absence of a
  repository for the project documents or the Home Assistant configuration is a
  decision, not an omission.
- The daily newspaper is generated in the AI Stuff project.  Where this project
  and AI Stuff disagree about how an edition is produced, AI Stuff is correct.
- Anything touching Kelly Moran's mail is subject to one rule above all others:
  no credential, topic name, or correspondent address leaves container 102.
- Much of the household equipment reached nine years old in December 2026, so
  replacement of the furnaces, air conditioners, and water heaters is
  foreseeable rather than hypothetical.
- Written down is not the same as proven.  This project marks the difference
  with three status words; see Terms.

## Terms used only in this project
Updated: 2026-12-28

- Confirmed: reported by Garrett, or shown in a screenshot or command output.
- Unverified: believed true, but not checked.
- Not tested: configured, but never proven by a real or simulated failure.
- The three-document system: the split of the record into current fact, open
  work, and history, adopted 7 November 2026.
- CT 100, VM 101, CT 102: the three Proxmox guests.  CT 102 is also called
  `mail-summary`.
- Meter 910 and meter 911: the Xcel house net meter and the photovoltaic
  production meter.
- Rider multiplier: the factor by which Xcel's riders multiply the base energy
  charge on a bill, computed as the subtotal less the monthly service charge,
  divided by the energy charge.
- Backfill helper: a Home Assistant number helper holding the energy counted in
  a billing cycle before the live counters started.
- Launchpad: the page on the Xcel account where a meter is registered as a
  client device.  One exists per billing account.
- The export server: Yahoo's alternative mail server, which exposes far more of
  a mailbox than the regular one and is used only for bulk operations.
- Survey round: one pass of reading Kelly Moran's inbox senders so she can mark
  junk, which then becomes a numbered rules version.
- Protected sender and junk sender: the two rule classes in the cleanup
  configuration, where an exact address always beats a domain.
- G_WORK folders: four manual-copy folders of work material in Garrett's home
  folder on the network attached storage, cleaned up in December 2026.
