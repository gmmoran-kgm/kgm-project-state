---
project: Home Lab
effort: Xcel billing model in Home Assistant
chats: [Chat 1 - activity file audit and backfill]
updated: 2026-12-31
---

# Xcel billing model in Home Assistant

The Xcel electricity billing model built in Home Assistant: the time-of-use
period and price sensors, the cycle counters, the bill estimate, the electric
vehicle and heating and cooling cost chain, and the meter 911 solar production
integration.  Current detail lives in `claude/HomeLab_State.md` sections 4a and
5, and open items in the Energy and Home Assistant sections of
`claude/HomeLab_ToDo.md`.

## 2026-12-31, Chat 1

Work ran 8 November to 17 December 2026 and is the largest build in the project.
This section was written on 31 December 2026, from `claude/HomeLab_ChangeLog.md`
and `claude/HomeLab_ToDo.md`, after an audit found the effort had no activity
file.  It draws on three chats: "Ollama vs AI models" (8 November), "Home lab
to-do list" (7 December), and "Home Assistant TOU bill estimate" (18 December).

**Done.**

- Recorded the Xcel RE-TOU rate and the 2026 holiday list on 8 November: on-peak
  5 to 9 PM on weekdays at $0.21277 summer and $0.18331 winter, off-peak at
  $0.07884 and $0.06792, and a $7.10 monthly service charge.
- Derived the billing mechanics from twelve electric bills covering November 2025
  to October 2026: per-period netting, Rollover Bank credits, the read cycle, a
  rider multiplier running 1.74 to 2.02, and a twelve-month baseline in which
  on-peak was 20 percent of kilowatt hours but 52 percent of energy charges.
- Reviewed twelve solar account bills the same day.  Twelve-month production
  10,448 kWh, about 1,400 kWh per installed kilowatt, 4 percent on-peak.
  Whole-house use about 20,000 kWh, of which solar covered about 30 percent.
  Meter 911 confirmed as the photovoltaic production meter on its own unbilled
  account.
- Built the estimate in five steps on 8 and 9 November: the rider multiplier and
  next read date helpers, `sensor.xcel_tou_period`, `sensor.xcel_tou_price`, the
  Energy dashboard grid connection priced from that sensor on both import and
  export, the "Xcel cycle import" and "Xcel cycle export" utility meters with
  off-peak and on-peak tariffs, the "Xcel TOU tariff switch" automation, the
  "Xcel cycle reset on read date" automation, four backfill number helpers,
  `sensor.xcel_bill_estimator`, the cycle start date helper, the on-peak net and
  projected bill sensors, the electric vehicle utility meter and its cost sensor,
  and the Energy costs view on the Home dashboard.
- Tested the period logic in Tools > Template across eight cases covering the
  5 PM and 9 PM edges, a Saturday, the 11 November holiday, and a normal weekday.
  All eight correct.  Price formula at multiplier 1.83 gave winter 0.34552 and
  0.12802 and summer 0.40105 and 0.14861 USD/kWh.
- Computed the backfill from two History exports, covering 21 October 00:00 to
  9 November 12:17:36 PM: import 85.47 on-peak and 517.48 off-peak kWh, export
  0.54 on-peak and 180.47 off-peak kWh.
- Confirmed automatic tariff switching by evidence rather than by inspection: the
  import on-peak counter gained 6,893 Wh during 5 to 9 PM on 9 November, and the
  selectors were back on off-peak the following day.
- Confirmed the first automatic cycle reset, at 00:00 on 24 November, by evidence
  on 17 December: cycle start date 24 November 2026 and backfill helpers at zero.
- Checked the first electric vehicle charge on 10 November: 43.288 kWh off-peak,
  0 on-peak, $5.54 at $0.12802 per kWh, counters in kWh as expected.
- Integrated meter 911 on 9 November as a second entry of the IEEE 2030.5 Smart
  Meter integration with its own certificate, reserved at 192.168.4.48, entities
  renamed to `sensor.electric_meter_911_*`, meter 910 unaffected.
- Switched the Energy dashboard solar source from the Tesla-calculated sensor to
  meter 911 on 10 November, and built daily, monthly, and yearly production
  counters plus a 3 PM low daily production alert below 1 kWh.
- Built heating and cooling runtime collection on 11 November: action template
  sensors for both thermostats, History Stats heating counters, and
  `sensor.house_load` as meter 910 plus meter 911 power.
- Measured furnace electric draw on 15 December from a History export, taking the
  median house load step across 105 heating starts and stops and skipping events
  where both furnaces changed within 12 minutes: about 450 W per furnace,
  accurate to about 10 percent.  Electricity for 12 November to 14 December came
  to 49.4 kWh and $6.94 across both furnaces.
- Built heating and cooling electricity and cost tracking 15 to 17 December: draw
  helpers per system, cooling History Stats counters, power templates, integral
  energy helpers, four utility meters with both tariffs on daily and bill cycle,
  four cost sensors, both automations extended, and an HVAC section of five cards
  on the Energy costs view.
- Found and fixed a defect on 17 December: the upstairs power template read the
  downstairs action sensor, so the upstairs counters had carried downstairs
  runtime since 15 December.  Caught because the two systems reported
  near-identical energy, then confirmed with upstairs idle at 450 W while
  downstairs heated.  The upstairs counters were calibrated back to 0.563 kWh
  today and 1.125 kWh for the cycle from the heating counter's own history.
- Reviewed the 23 November bill on 7 December.  The meter read period ran 20
  October to 18 November, 29 days, and not through the printed 23 November date.
  Import 803 off-peak and 131 on-peak kWh, export 249 and 0, energy charge
  $61.64, electric total $125.92, Rollover Bank zero.  Rider multiplier 1.87,
  computed as the subtotal less the $7.10 service charge divided by the energy
  charge.

**Tried and not kept.**

- Using meter 910's three lifetime tier registers in place of utility meter
  tariffs for import.  Withdrawn on 8 November after the 6 November readings
  showed the tiers follow Xcel's old schedule, tier 2 about 1 to 3 PM and tier 1
  about 3 to 7 PM, rather than the current 5 to 9 PM on-peak window.
- Running the cycle reset automation with Run actions.  Doing so at 12:17:36 PM
  on 9 November zeroed the four cycle counters and the four backfill helpers,
  because Run actions skips the condition.  Nothing was lost, since the gap was
  rebuilt from meter history, but that automation is not to be run by hand.
- A solar forecast integration, skipped by Garrett on 10 November.  The array has
  an east face and a west face at about 30 degrees, which the free Forecast.Solar
  tier cannot model with two planes, and a forecast has little use on a flat rate.
- Degradation trending, dropped on 10 November as not measurable at home:
  year-to-year weather variation of 5 to 10 percent hides about 0.5 percent per
  year of panel degradation.
- A recurring download of Xcel interval data.  Xcel My Account provides only
  bill-period totals, so Home Assistant is the only source of daily and hourly
  figures.  The 8 November record was corrected on 10 November.
- A live furnace-only cost sensor, declined by Garrett on 15 December on the
  grounds that on-screen monitoring earns its place in the cooling season.  He
  asked the same day for heating and cooling with costs on the dashboard, which
  is the work that followed.

**Where it stands.**

- The build is complete.  Three checks remain open: the 11 November holiday,
  which should show no growth on the import on-peak counter between 5 and 9 PM;
  the comparison against the 23 November bill read at the real boundary of
  19 November 00:00 against 803, 131, 249, and 0 kWh; and the decision on how to
  handle the read-date offset.
- Home Assistant is still priced for time-of-use.  Xcel confirmed on 17 December
  that the account has moved to the flat rate R-OO, but the effective date is not
  known, and Garrett's decision of 17 December is to wait for the late-December
  bill before changing anything.
- On the effective date the changes are: the price sensor to the flat price,
  about 0.16507 winter and 0.19993 summer USD/kWh at multiplier 1.87; the bill
  estimator to all-hours netting; and the electric vehicle cost sensor and the
  four heating and cooling cost sensors to the flat base rate in both periods.
  The on-peak and off-peak counters stay, for tracking evening use.
- Still to be obtained from Xcel: the exact effective date, whether net metering
  and the Rollover Bank work the same way on the flat rate, and the minimum time
  before switching back, reported as one year.
- The air conditioner draw helpers hold 3,500 W placeholders.  They are replaced
  by a measured figure after a few dozen cooling cycles next summer, with no
  template change needed.
- Two confirmations remain on the heating and cooling counters: the first
  on-peak counting on a weekday evening, and that the cycle counters reset with
  the others after the 24 December read date.
- Where meter 911's long-form device identifier is registered on the Xcel account
  was not recorded at the time and is still unknown.
