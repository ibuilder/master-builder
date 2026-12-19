# Worked example — preconstruction review of a 500,000 sf tilt-up warehouse

**What this demonstrates:** the field-operations references (`references/schedule-forensics.md`,
`references/industrial-tiltup.md`, `references/site-logistics-safety.md`, and the buyout material in
`references/construction-delivery.md`) applied together to one building, the way a general contractor's
project manager would use them in the six weeks between a limited notice to proceed and the GMP.

**Anonymized.** This is drawn from real preconstruction work in 2026 on large tilt-up warehouses in a
desert-Southwest metro. Owner, contractor, design team, subcontractors, site, and contract values have
been removed or rounded. Read it for the method and the kinds of finding, not the numbers.

**The building:** a cross-dock tilt-up warehouse of roughly 950 × 520 ft (about 495,000 sf), ~40 ft
clear, about 110 perimeter panels, steel columns with joist girders and joists, about 100 dock doors,
ESFR sprinklers with a fire pump, and a large truck court. The GC had a preliminary schedule (a P6 print
of roughly 300 activities), a budget and buyout workbook, and a preliminary logistics plan.

---

## 1. The schedule, tested — `schedule-forensics.md`

**What was given:** a PDF print. No relationships, no float column, no native file.

**What was done:** rebuilt the working calendar (5-day week plus holidays) until every printed duration
reproduced exactly; inferred about 360 finish-to-start and start-to-start ties from date arithmetic;
ran a forward and backward pass; ran the DCMA 14-point screen; ran a 2,000-iteration Monte Carlo on
three-point durations.

**What it found:**
- The **zero-float path ran through permanent power** — the utility's design, transformer order and
  energization — not through the structure.
- About **14 working days of buffer were hidden** in start dates; the rebuilt network finished earlier
  than the print.
- The printed finish was roughly a **P01** date: a best case presented as the plan.

**What changed:** a revision with explicit lags, procurement bars split into submittal / fabrication /
delivery, a **named weather allowance** on the sitework and tilt chains, a **named 10-day P80 buffer** at
the end, the transformer order released off the utility's final design, and **life-safety acceptance
tests** added as their own activities.

## 2. Resources and line-of-balance — `schedule-forensics.md` §6

**What was done:** matched about 180 field activities to awarded subcontractors from the buyout log and
plotted each trade as a flowline through the building's areas.

**What it found:** ten ranked conflicts. The worst: **panel forming would reach the last slab section one
day after that section was poured**, with no cure time — a crossing invisible in the logic. Others: the
steel erector split between deck and canopies at once, the door trade running three crews at once, the
electrician spread across seven activities in one week, and a near-zero-float tie between electrical gear
procurement and permanent-power turnover.

**Triage:** one real logic fix (the cure gap), a few small lag changes that moved no milestone, several
crew issues solved as resource levelling rather than logic, and some items that needed no schedule change
at all. Float could not be verified from a print, and the deliverable said so on its cover.

## 3. Casting plan and crane — `industrial-tiltup.md`

**Compared:** single-layer casting against **double-stacked** casting with a 300-ton-class crawler crane.

**Result:** double-stacked casting needed about half the slab area, let casting start earlier, and — once
built into the contractor's schedule — cut **same-crew overlaps from 28 to 5** while holding all 24
milestones with no negative float. The remaining 5 overlaps were on zero float and needed a second crew,
which was priced rather than hidden.

**Roof:** an all-steel panelized roof (joists and deck pre-assembled into about 170 units on ground jigs)
was compared with stick-built steel and with a hybrid wood panelized roof on crew type, crane time,
fall exposure and duration.

## 4. Logistics, safety and the citation check — `site-logistics-safety.md`

**What was done:** the preliminary logistics sheet was redrawn as **three phase sheets** (tilt-up; steel,
roof and paving; asphalt and interiors), with a space-check table, every panel's pick and set radius and
hook load, and 108 sequenced picks.

**What it found:** sanitation units and dumpsters parked in haul lanes and casting areas; **no room to
assemble the crane**; truck-court paving and asphalt that had to split into halves so one half could
carry traffic. Each became a schedule or layout change.

**The citation check:** before delivery, an independent reviewer checked every OSHA reference in the
safety and QA/QC content against the eCFR text. It found **seven errors**, including who may be inside a
panel fall zone, power-line clearance, the crane shift inspection, fall protection for decking above the
height the rule allows, opening-cover marking, and describing the state's **OSHA-approved State Plan** as
federal OSHA. A plan that looked finished was wrong in seven places.

## 5. Buyout and early release — `construction-delivery.md`

**Under the limited notice to proceed:** scope exhibits for layout and survey, earthwork (later a
**partial award** of only the up-front site items, with the paving portion and its allowance withdrawn),
SWPPP, and two **procurement-only** packages — joists, deck and columns (excluding erection and misc.
steel), and electrical gear — each tied to its LNTP line. The steel supplier received a **price lock-in
letter** the day the release was signed, against tariff exposure on metals.

**Gaps found for RFIs:** who excavates the retention basins, whether fire water and a hydrant were
available for the temporary fire lane, and a site-description mismatch between the proposal and the
LNTP.

---

## What the example shows

1. **The finish date was a claim.** Testing logic, probability and resources moved it, and showed where
   the real risk sat (power, cure time, crews) — none of which the print showed.
2. **Space is a resource.** The logistics plan found schedule problems the schedule did not.
3. **Buy the metal early.** Procurement-only releases and a lock-in letter are ordinary preconstruction
   moves when tariffs move prices on policy, not on cycles.
4. **Check the citations.** The most polished-looking deliverable had the most correctable errors.
