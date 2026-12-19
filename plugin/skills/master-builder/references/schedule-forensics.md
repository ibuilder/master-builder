# Schedule Forensics — reading, testing and repairing a CPM schedule

A schedule is an argument about the future, and most of the ones a builder receives are PDFs. Read this
when you are handed a schedule to review, mark up, re-sequence, resource-load, or defend — especially a
**printout with no native file**, which is the normal case in preconstruction and in owner review.

The rule that governs everything below: **a schedule's finish date is a claim, not a fact, until you have
tested its logic, its float, and its resources.** Most schedules are late on the day they are issued; the
job is to find out by how much and why, before the field does.

## Contents
1. What you can and cannot know from a printout
2. Rebuilding the logic from a print
3. The health check (DCMA 14-point)
4. Where the critical path really runs
5. Probability, not a date — Monte Carlo and hidden buffer
6. Resources — crews, crossings, and line-of-balance
7. Logic fix, crew fix, or no fix — triage
8. Marking up someone else's schedule
9. Tooling
10. Universal vs local

---

## 1. What you can and cannot know from a printout

A P6 or MS Project PDF shows activity IDs, names, durations, start and finish dates, and sometimes total
float and a bar chart. It usually does **not** show relationships, lags, calendars, constraints, or
resource assignments. Say this up front in every review:

- **Knowable from the print:** sequence by date, durations, milestone dates, apparent critical path (if
  float is printed), gaps and overlaps between activities, calendar shape (from duration vs elapsed days).
- **Inferable, with stated confidence:** relationships and lags (from date arithmetic, §2), the working
  calendar and holidays (from durations that span weekends), likely constraints (dates that do not move
  with their predecessors).
- **Not knowable without the native file (.XER/.XML/.MPP):** true total float, relationship types where
  dates are ambiguous, resource loading, and anything driven by a constraint you cannot see. **Never report
  float as verified from a print.** Ask for the native file; say what changes if you get it.

Reading a print is a layout problem as much as a parsing one: column positions differ between exports,
rotated landscape pages need their coordinates transformed before columns line up, and wrapped activity
names split across lines. Parse by column position and check a sample by eye before trusting the rest.

---

## 2. Rebuilding the logic from a print

When there are no relationships, reconstruct a defensible network from the dates:

1. **Build the calendar first.** Find the work-week (5- or 6-day) and holidays that make every printed
   duration reproduce exactly from its start and finish. If one calendar does not fit every activity,
   there are several calendars (weather-sensitive sitework often has its own) — find them.
2. **Infer finish-to-start ties.** For each activity, the most likely predecessor finishes on the working
   day before it starts, within the same area or trade flow. Where several candidates fit, prefer the one
   in the same physical area and the same trade sequence.
3. **Infer lags and start-to-start ties** where an activity starts while another is still running —
   typical in repetitive work (slab pours following each other by area, roofing following deck).
4. **Flag what does not fit.** An activity whose start is not explained by any predecessor is either
   constrained, waiting on something off-schedule (a permit, a utility, an owner decision), or simply
   floating. Each one is a question for the scheduler, and often a hidden risk.
5. **Run the network** (forward and backward pass) and check that it reproduces the printed dates. Where
   it does not, the difference *is* the finding — usually a hidden lag, buffer, or constraint.

State the reconstruction's confidence in the deliverable. A rebuilt network is evidence of how the
schedule behaves, not a substitute for the native file.

---

## 3. The health check (DCMA 14-point)

The US Defense Contract Management Agency's 14-point assessment is the common checklist for schedule
quality. Use it as a screen, not a grade — a schedule can pass every point and still be wrong about the
work. Thresholds below are the customary DCMA ones; a contract may set its own.

| # | Check | Customary threshold |
|---|---|---|
| 1 | Logic — activities missing a predecessor or successor | ≤ 5% |
| 2 | Leads (negative lags) | 0 |
| 3 | Lags | ≤ 5% of relationships |
| 4 | Relationship types — finish-to-start share | ≥ 90% FS |
| 5 | Hard constraints | ≤ 5% |
| 6 | High float (> 44 working days) | ≤ 5% |
| 7 | Negative float | 0 |
| 8 | High duration (> 44 working days) | ≤ 5% |
| 9 | Invalid dates (actuals in the future, forecasts in the past) | 0 |
| 10 | Resources assigned | as the contract requires |
| 11 | Missed tasks (finished late vs baseline) | ≤ 5% |
| 12 | Critical path test (a delay on the path moves the finish) | must pass |
| 13 | Critical Path Length Index (CPLI) | ≥ 0.95 |
| 14 | Baseline Execution Index (BEI) | ≥ 0.95 |

Points 11, 13 and 14 need a baseline and updates; on a preliminary schedule, report them as not
applicable rather than passing them.

---

## 4. Where the critical path really runs

The printed critical path is often not the real one. Check these before agreeing with it:

- **Utilities and power.** On industrial, data-center and other power-heavy work, the path frequently runs
  through **permanent power** — the utility's design, the transformer and switchgear order, energization —
  not through structure. A building that is dried in but has no permanent power cannot be tested,
  inspected for life safety, or occupied.
- **Life-safety acceptance.** Fire alarm, sprinkler and fire-pump acceptance tests, emergency power, and
  the inspections that lead to a certificate of occupancy are discrete activities with their own
  durations and inspectors. A schedule that shows one "final inspections" bar is hiding a path.
- **Procurement.** Submittal → approval → fabrication → delivery chains for long-lead items. A bar that
  says "steel delivery" with no submittal predecessor is optimistic by the review cycle.
- **Equipment vendors.** Where the building houses a machine (automated storage, sortation, process),
  vendor selection and commissioning usually drive the finish.
- **Weather.** Sitework, tilt-up casting, roofing and paving need a weather allowance. Model it as a
  **named activity** (e.g. "weather allowance — 5 days") on the weather-sensitive chain, not as padding
  scattered into durations, so it can be tracked and released.

---

## 5. Probability, not a date — Monte Carlo and hidden buffer

A deterministic CPM gives one finish date. Give the owner the probability behind it.

- **Monte Carlo.** Assign three-point durations (optimistic / most likely / pessimistic) to the activities
  that matter, run a few thousand iterations, and report the finish as percentiles: P50, P80, P90. A
  printed finish that comes out near **P01–P10** means the schedule is a best case presented as a plan.
- **Hidden buffer.** When rebuilt logic finishes earlier than the printed dates, the difference is buffer
  someone has hidden in start dates or lags. It is not bad to have buffer; it is bad to hide it, because
  nobody can manage what they cannot see. Pull it out into a **named project buffer** at the end of the
  chain, sized from the Monte Carlo (e.g. the gap between P50 and P80), and own it explicitly.
- **Merge bias.** Where several paths converge on one milestone, the chance that *all* arrive on time is
  lower than any one alone. Converging paths are where probabilistic finishes slip furthest from the
  deterministic date.

---

## 6. Resources — crews, crossings, and line-of-balance

A logic-correct schedule can still be impossible to staff. Resource-load the field activities before
calling a schedule buildable.

- **Crew assignment.** Match each activity to the subcontractor that will do it (the buyout log tells
  you who was awarded what) and to a crew count. Check total crew-days against the subcontract value as a
  sanity test: a $1M scope finished in three days by two crews is wrong somewhere.
- **Line-of-balance (flowline).** On repetitive work — building areas, floors, slab sections, panel lines
  — plot each trade as a line moving through locations over time. **Lines that cross are conflicts**: a
  following trade overtaking the one it depends on. Lines that converge show stacking (two trades in one
  area); steep lines show trades outrunning their crews.
- **Physical dependencies the logic misses.** The classic one on tilt-up work: panel forming on a slab
  section must wait for that section to **cure** to the strength the casting and crane travel need. A
  schedule where forming reaches the last slab section a day after it is poured has a crossing the logic
  never showed. Concrete cure, coating cure, inspection hold points and crane relocations are all time
  that belongs between activities.
- **Split crews.** A sub shown on several activities at once (deck erection, canopies and stairs together;
  a door crew across three building faces) either has several crews — confirm it — or the schedule is
  stacked. Count crews per sub per week and compare with what they say they can field.

---

## 7. Logic fix, crew fix, or no fix — triage

Not every finding is a schedule change. Sort them before proposing edits:

| Finding | Usually fixed by |
|---|---|
| Wrong sequence, missing tie, cure or inspection time missing | **Logic change** — add or move a relationship or lag |
| Two activities for one crew at once, with float available | **Resource levelling** — assign resources and level, no logic change |
| Two activities for one crew at once, on zero float | **Second crew** or a real re-sequence; price it |
| A risk that is not time (quality, safety, coordination) | **No schedule change** — put it in the risk register or a hold point |
| Optimistic duration | **Duration change** with a basis (production rate × quantity) |

Every proposed change carries a reason, the milestone it protects, and whether it moves the finish. A
markup that holds every contract milestone with no negative float is the goal; say plainly when that is
impossible without a second crew or a concession.

---

## 8. Marking up someone else's schedule

When the deliverable is a markup of another party's schedule (a GC reviewing its own preliminary, an
owner's rep reviewing a contractor's baseline):

- Mark directly on their pages, in their activity IDs, with a legend: revised, added, milestone held,
  unresolved. A separate schedule nobody recognizes will not be adopted.
- Keep a change table: activity, change, reason, effect on the finish, and a decision column for the
  scheduler. Import-ready task lists (CSV for P6 or MS Project) save them retyping.
- Report what you could not verify (float, calendars, constraints) on the cover, not in an appendix.

---

## 9. Tooling

- **Native-schedule tools:** Oracle Primavera P6, Microsoft Project, Asta; read **.XER/.XML** whenever you
  can get it — it holds the relationships, calendars and resources a print loses.
- **Open engines:** a CPM forward/backward pass, DCMA checks and Monte Carlo are a few hundred lines of
  code; the **Massing** platform's schedule engine (CPM, schedule health, Monte Carlo risk) and the
  **massingplan** library (health checks, resource overlap and levelling) do this on reconstructed or
  imported networks. Use a deterministic engine for the arithmetic and keep the judgment for the findings.
- **PDF extraction:** text extraction with layout preserved, or word coordinates with page rotation
  handled, then column bands found by inspection.

For delay entitlement and the forensic method families once a project is late, see
`construction-delivery.md` §4.

---

## 10. Universal vs local

CPM, float, DCMA checks, Monte Carlo and line-of-balance are universal. What is local: the working
calendar (holidays, weather seasons, permitted work hours and noise rules), what the contract requires
in a baseline and updates (and who owns float), and the inspections and utility steps that sit on the
path. Ask for the contract's scheduling specification before grading a schedule against anything.
