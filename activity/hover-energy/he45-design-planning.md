---
project: Hover Energy
effort: HE4.5 design planning
chats: [HE4.5 design planning kickoff, brake and tether sizing]
updated: 2026-12-31
---

# HE4.5 design planning

## 2026-12-31, HE4.5 design planning kickoff, brake and tether sizing

**Done.**

- Established where the HE4.5 stood before the update, from the project's own
  conversations, memory, and documents, and confirmed the committed rotor geometry
  against the project record.
- Garrett set the scope of the update on 17 December 2026: the updated rotor, the
  generator change, a mechanical brake, a blade safety system, and cold weather
  capability.
- Created `claude/HE4.5-design-decision-register.md` as the index for the effort.
  Forty-four items numbered from D-001 across six areas, being rotor, diverter and
  structure, drivetrain, over-speed protection and braking, blade safety system, and
  cold weather.  Each carries a status from committed through blocked, and the
  document also holds the analysis recorded against the items, what the next CPP
  campaign must return, and the decisions waiting on Garrett.
- First-pass mechanical brake sizing, computed from the recorded rotor geometry
  rather than carried from earlier figures.  Aerodynamic torque at 25 meters per
  second runs from 490 newton meters on the measured tunnel coefficient of 0.206 to
  3,435 on the workbook Case B coefficient of 1.4697.  A brake torque class of 4,000
  to 8,000 newton meters at the rotor shaft covers every power coefficient basis the
  tunnel could return, so the brake is not blocked on the tunnel results.
- Established that thermal duty is not the brake constraint.  A 500 kilojoule stop
  raises 3.3 kilograms of steel by 300 kelvin.  Torque margin is the constraint,
  because a brake sized close to the aerodynamic torque it opposes takes 160 seconds
  to stop the rotor and absorbs 5.5 megajoules doing so.
- Rotor inertia estimated at 393 to 677 kilogram meters squared, from the NACA 0021
  section perimeter of 1,001 millimeters at 18.8 inch chord and extrusion wall
  thicknesses of 4 to 8 millimeters.  Rotor kinetic energy at the 329 revolutions per
  minute placeholder limit is 233 to 402 kilojoules.
- Set out the three candidate brake duties, being parking and holding, normal and
  emergency stopping, and over-speed arrest, and recorded that the hardware cannot be
  specified until one or more are selected.
- Blade tether load case computed: 74 to 148 kilonewtons steady on one detached blade
  at 329 revolutions per minute, and 118 to 235 at 415.  Established that the tether
  duty and the brake duty are one problem, because a tethered blade keeps orbiting
  under full centrifugal load until the rotor stops, completing 5.5 revolutions in a
  two second stop and 55 in a twenty second stop.
- Blade ice protection power computed at minus 30 degrees Celsius.  Continuous
  anti-icing of the leading 25 percent of chord on both surfaces, 2.27 square meters
  across three blades, needs 7.0 to 17.4 kilowatts, being 22 to 55 percent of the
  31.4 kilowatt nameplate.  Cyclic de-icing of the same area needs 68 kilojoules for
  a 0.1 millimeter bond layer and 341 for 0.5 millimeters, which as a 60 second pulse
  is 1.1 to 5.7 kilowatts.
- Recorded two findings from the Paraschivoiu reading that bear on this effort:
  non-simultaneous aerobrake deployment on a three-blade rotor leaves the rotor at an
  elevated speed and swings thrust into the structure once per revolution; and the
  FloWind 17 meter machine at Tehachapi measured plus 115.6 kilowatts ice free
  against minus 34.7 iced, on the same day at the same site, so an iced vertical axis
  rotor becomes a net load on the microgrid.

**Tried and not kept.**

- Carrying the 14 December 2026 over-speed torque and speed figures into the brake
  sizing.  They do not reproduce from the inputs recorded with them, and both differ
  by a single consistent factor: the arrest torques imply a tip speed ratio of 1.52
  rather than the 2.3 recorded, and the free-running speeds imply a zero-power tip
  speed ratio of 5.52 rather than the 4.485 recorded.  Everything was recomputed from
  geometry instead.  The source analysis should be recovered and its inputs confirmed
  before any figure from it is used.
- Treating the mechanical brake as blocked on the power coefficient basis.  Checked
  rather than assumed, and the check showed the whole coefficient spread sits inside
  one brake torque class.
- Continuous anti-icing of the blades.  Ruled out on power at this machine rating,
  since it is 22 to 55 percent of nameplate drawn in the hours the machine makes
  least power.  Cyclic de-icing is roughly an order of magnitude cheaper.
- Zylon as the tether material, by analogy with Formula 1 wheel tethers.  Flagged as
  unsuitable for a twenty year outdoor rooftop machine, because the polymer loses
  strength with ultraviolet and humidity exposure, which is why the Formula 1 tethers
  sit inside suspension members and are replaced on a schedule.  Raised for Garrett
  rather than decided.
- Tracking the effort in the chat itself or in a separate document.  A project
  document was used instead, so that the other HE4.5 conversations can read and
  update it.

**Where it stands.**

- The design decision register is the index for the effort and carries forty-four
  items.
- A mechanical brake is committed as of 17 December 2026.  Torque class 4,000 to
  8,000 newton meters at the rotor shaft is a first pass only.  Mounting location,
  duty, and fail-safe action are all open.
- The diverter changes for the HE4.5, with the central shaft extended upward to meet
  the diverter roof through a bearing.  Bearing selection, the load path into the
  roof, and its cold-weather rating are open.  That bearing now sits in the load path
  for a blade-loss event rather than being only a support, so it falls inside the
  containment case.
- Aerodynamic braking by yawing the diverter out of the wind is the intended
  supplement.  Its effectiveness is unknown, and the yaw sweeps to plus and minus 90
  degrees in the next CPP campaign are what will settle it.  Whether the mechanical
  brake must cover over-speed arrest depends on that result.
- The blade safety system is a tether routed from the shaft, through the inside of
  the structural arm, through the inside of the blade, and back to the shaft.
  Material, anchorage, and the interaction with the chordwise split joint and any
  heating element are open.  Anchorage is the harder half of the problem.
- Minimum operating temperature of minus 30 degrees Celsius is committed.  Internal
  blade heating is the direction.  Whether it runs as anti-icing or as cyclic
  de-icing, how power reaches the rotating blade, and the interaction with lightning
  protection are open.
- The generator decision waits for the next CPP campaign, because rated power and the
  torque schedule both move with the power coefficient basis.
- Six decisions wait on Garrett, in section 10 of the register.  The two that gate
  the most are which brake duty applies and blade wall thickness, the second because
  the blade internal arrangement gates the tether, the heater, and the inertia
  estimate at once.
- Needed from Garrett: the HE4.3 and HE4.4 CAD, which he holds, for the diverter and
  the carry-over structure that the new upper shaft lands on; and mass properties for
  the new rotor, or failing that the blade wall thickness and strut section, either of
  which would replace the estimated inertia with real geometry.
- Nothing is blocked on this chat.
