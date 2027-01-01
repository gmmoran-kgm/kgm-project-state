---
project: Home Lab
effort: Rack UPS and sump pump backup
chats: [activity file audit and backfill]
updated: 2026-12-31
---

# Rack UPS and sump pump backup

The two highest-priority open items in the lab, both arising from the same
weakness: there is no uninterruptible power supply on the basement rack, and a
power outage silences every alert the lab has at the moment the alerts are most
needed.  The full step lists are in the Infrastructure and monitoring section of
`claude/HomeLab_ToDo.md`.

## 2026-12-31, activity file audit and backfill

Work ran 25 and 26 December 2026 in one chat, "Home lab feedback review".  This
section was written on 31 December 2026 from `claude/HomeLab_ToDo.md`, after an
audit found the effort had no activity file.  The chat began as a review of
another person's cluster build and turned into these two items.

**Done.**

- Established the case for the power supply: three outages in nine years, and the
  October outage took the Proxmox host down.  Home Assistant on that host carries
  the sump pump, solar, and billing alerts, and every alert path runs through a
  public notification service over the Internet.
- Settled the load question.  The 1U power distribution unit is the single load
  on the supply, and Garrett confirmed that the Lutron bridge, the solar
  communications receiver, and the remote receiver are powered from it.
- Raised and recorded the gate that is easy to miss: if the power distribution
  unit has surge suppression it must not be plugged into the supply output, so it
  has to be replaced with a plain rack unit first.
- Recorded the requirements: pure sine wave output, because the storage device
  and the Proxmox host use active power factor correction supplies;
  line-interactive topology with automatic voltage regulation; USB
  communication; and a user-replaceable battery.
- Recorded the shutdown architecture.  Only one machine can hold the USB cable,
  so the cable goes to the storage device, which runs as a network power server,
  and the Proxmox host runs the Network UPS Tools client pointing at it.
- Split the sump pump problem into two failure modes with separate approaches,
  which is what made it tractable.  Garrett chose a spare pump on the basement
  shelf for mechanical failure, and an inverter-type backup running the existing
  pump from a sealed absorbed glass mat deep-cycle battery for power failure.
- Recorded the battery reasoning: a sealed deep-cycle battery rather than a
  dual-purpose marine battery, which is built for engine cranking, and not
  flooded lead-acid, which off-gasses hydrogen and needs watering, both wrong
  next to the rack.
- Recorded the charging reasoning: a multi-stage charger with a true float stage
  around 13.0 to 13.2 V rather than a constant-current trickle charger, which
  pushes current regardless of battery state and can ruin a battery held at full
  charge within months.
- Recorded that the sump pump stays off the rack supply, on motor inrush, and
  that the battery charger does not go on it either.

**Tried and not kept.**

- Four approaches to the sump pump ruled out by Garrett on 25 December: a
  dedicated direct-current backup pump and a water-powered backup, because the pit
  has no room for a second pump and there is no water hookup near the sump hole;
  and a generator and a home battery, on cost.
- A three-node cluster with distributed storage, and a separate dashboard page,
  both advised against in the review that started the chat.
- Network segmentation, flagged as in conflict with the standing decision to keep
  the mesh router as the address and name server.  It stays in the Ideas section.
- A second Proxmox node.  Garrett explicitly declined to record a decision on it.

**Where it stands.**

- Neither item has started, and both begin with a measurement that has not been
  taken.  Both measurements use a spare metering plug read in Home Assistant.
- For the power supply the measurement is the rack load, idle and peak, over a
  day.  The working estimate is about 110 to 120 W for everything on the power
  distribution unit, but that figure comes from published typical draws rather
  than from measurement, so nothing can be sized yet.
- For the sump pump the measurement is the steady-state running current, taken
  from the existing metering plug's watt reading divided by 120.  The candidate
  unit requires 9 A or less, so this check decides the model.
- Two further checks gate the sump pump choice: that the unit fails safe to line
  power, since it sits inline between the pump and its outlet, and cycle length
  and peak cycles per hour from Home Assistant history, which size the battery.
- The spring run-rate data is the constraint worth naming.  Spring melt plus a
  wet snow outage is the scenario that sizes the battery, and that data cannot be
  recovered later, so it has to be collected as it happens.
- The existing pump's make, model, horsepower, nameplate amps, discharge size,
  and switch type are not recorded, and the spare cannot be bought until they
  are.
- The inverter approach is chosen but not committed.  Commitment waits on the two
  verification checks.
