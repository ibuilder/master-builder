# Industrial & Tilt-Up — big-box warehouses, distribution and cross-dock buildings

The single most-built building type in North America for a decade: a large rectangle of tilt-up concrete
walls, a steel joist roof, a 7–8 inch slab, and a hundred dock doors. Read this for any warehouse,
distribution center, cross-dock, light-industrial or shell building — and for the "powered shell" that a
data center or manufacturer fits out later.

These buildings look simple and are not forgiving. Margins are thin, the schedule is short, and almost
everything is on the critical path at some point. The master builder's job is to see the **sequence** —
slab, panels, steel, roof, dry-in, power — as one machine, and to buy the long-lead parts of it early.

## Contents
1. The building, in numbers that drive everything
2. The sequence — slab first, then the walls come off it
3. Casting plans — single-layer vs double-stacked
4. Cranes and picks
5. Bracing and the open-building period
6. The roof — joists and deck, or panelized
7. Inside the shell — docks, fire protection, power
8. Early procurement and the price of steel
9. Where these jobs go wrong
10. Universal vs local

---

## 1. The building, in numbers that drive everything

Get these from the drawings first; every later decision depends on them.

- **Footprint and clear height.** A 950 × 500 ft building is about 475,000 sf; clear height (often
  36–40 ft) sets panel height, column length and sprinkler design.
- **Panel count, sizes and weights.** Panel length × height × thickness × concrete density gives weight.
  The heaviest panel sets the crane; the count sets the erection duration.
- **Column grid and bay size.** Sets joist and girder spans, and how many columns stand inside.
- **Dock configuration.** Cross-dock (doors on two long sides) or rear-load; number of dock doors,
  levelers and drive-in ramps. Each door is an opening in a panel and a pit in the slab.
- **Slab design.** Thickness, joint layout, dowel baskets, any leave-out strips, and flatness/levelness
  (FF/FL) targets that drive finishing method and racking.
- **Site.** Truck courts, trailer parking, retention, utility services — often half the cost of the job
  is outside the building line.

---

## 2. The sequence — slab first, then the walls come off it

The tilt-up sequence turns the floor slab into the casting bed:

1. Site prep, pad, underground utilities, footings.
2. **Slab on grade** poured in sections, leaving **leave-out strips** at the perimeter where the crane
   travels and panels are cast or set.
3. **Panel forming, rebar, embeds and inserts** on the slab, with a bond breaker.
4. **Panel pours**; cure to the lifting strength specified by the lift engineer.
5. **Erection** with a crawler crane: lift, set on footings, brace.
6. **Steel columns, joist girders, joists and deck** (or panelized roof units) to tie the panels together.
7. **Roofing and dry-in**, then pour the leave-outs, then interiors, fire protection, power.

The dependencies that bite are physical, not paper: casting cannot start on a slab section until it has
cured enough to work and travel on; erection cannot start until panels reach lifting strength; braces
cannot come out until the roof diaphragm is complete. Put each of those cure and hold times on the
schedule as real durations (see `schedule-forensics.md` §6).

---

## 3. Casting plans — single-layer vs double-stacked

Where panels are cast decides how much slab you need, how far the crane reaches, and how long casting
takes.

- **Single-layer casting.** Each panel cast flat on the slab next to where it will stand. Simple, but on
  a large building the slab may not have room for every panel, and casting waits for slab sections to
  cure in sequence.
- **Double-stacked casting.** A second panel cast on top of the first (with bond breaker between), halving
  the slab area needed. It lets casting start on fewer slab sections, frees floor area for other work, and
  can shorten the casting period — at the cost of a second cure cycle on each stack, careful embed and
  insert placement, and lifting the top panel first. On large buildings with a tight casting area it is
  often the faster option.
- **Waste slabs.** Temporary casting slabs outside the building line (at corners or leave-outs) for panels
  the interior slab cannot hold. Price them; they are demolished afterwards.

Plan it on a drawing: every panel's casting position, its stack, and its pick and set positions. A casting
plan is an optimization (minimize crane moves and reach while every panel fits) — treat it as one rather
than hand-drawing it.

---

## 4. Cranes and picks

- **Crane selection** comes from the heaviest panel at the longest radius it must be picked and set from,
  read against the crane's **load chart** for the chosen configuration (boom, counterweight). Large
  crawlers (for example 300-ton class lattice-boom crawlers) are common on big panels.
- **Pick sequence.** Every panel has a pick radius (crane to panel's center of gravity on the slab) and a
  set radius (crane to final position). Sequence the picks so the crane walks the building once, usually
  walking in through one opening and out through a leave-out.
- **Crane mats and travel paths.** The crane travels on the slab or on prepared ground with mats. Slab
  strength at that age, mat layout over joints, and proof-rolling of exterior pads are hold points.
- **Assembly and disassembly room.** A large crawler needs a long clear strip to assemble its boom. Find it
  on the logistics plan before mobilization, not on the day.
- **The lift engineer.** Insert layout, rigging, panel stresses during lift, and the lifting strength are
  the accessory supplier's or lift engineer's design. Use their numbers; never set them yourself.

---

## 5. Bracing and the open-building period

Between erection and roof completion, the panels stand on temporary braces anchored to the slab. That
period is the highest-risk window on the job.

- Brace design, spacing and anchor embedment come from the brace engineer; inspect every brace daily and
  after high wind.
- Know the **wind speed limit** the brace design assumes, and have a plan for monsoon and storm warnings.
- Do not remove braces until the structural engineer confirms the roof diaphragm and connections are
  complete.
- Keep people out of panel fall zones during erection and bracing (see `site-logistics-safety.md`).

---

## 6. The roof — joists and deck, or panelized

- **Stick-built steel.** Joist girders on columns, joists, then metal deck welded or screwed in place, all
  at height. Ironworker-led; deck installers work at roof height through the whole roof area.
- **Panelized all-steel.** Joists and deck pre-assembled into large units on the ground (on jigs), then
  lifted as units between girders. Moves much of the work and the fall exposure to the ground; needs jig
  space, a crane cycle per unit, and attention to how pre-assembled joist panels are attached
  (OSHA 1926.757 covers erection of open-web steel joists, including pre-assembled panels).
- **Hybrid wood panelized.** Glulam or steel girders with wood purlins and OSB sheathing built as panels —
  common in the western US. Carpenter-led rather than ironworker-led, with different fire, diaphragm and
  insurance implications.

The choice changes crew type, crane time, fall exposure and schedule; compare them on all four, not on
material cost alone.

---

## 7. Inside the shell — docks, fire protection, power

- **Dock package.** Overhead doors, levelers (and their pits in the slab), seals and bumpers, drive-in
  ramps. Leveler pits and dowelling around them are frequent scope gaps between concrete and dock trades.
- **Fire protection.** High-piled storage usually means **ESFR** sprinklers, which drive roof height,
  obstruction rules and water supply — often a **fire pump** and room, and sometimes a tank. Read the
  storage commodity class and racking assumptions; they set the design. The fire-pump and alarm acceptance
  tests are critical-path activities near the end.
- **Power.** Service size, the utility's design and transformer, switchgear lead times, and energization
  dates. On a speculative shell, power is often the last thing to arrive and the first thing a tenant asks
  about; on a powered shell for a data center it is the whole point (mission-critical facilities have their own reference).
- **Office and tenant improvements** are usually a separate, later package; keep the shell's turnover
  definition (what "complete" means) written down.

---

## 8. Early procurement and the price of steel

Joists, deck, girders and columns are a large share of shell cost and are exposed to metals tariffs.
Common preconstruction moves:

- Issue a **procurement-only** subcontract or PO for joists, deck and columns as soon as the limited notice
  to proceed allows, excluding erection, and send the supplier a **price lock-in letter** the same day.
- Do the same for long-lead **electrical gear** where the utility design allows.
- Track mill dates and shop-drawing approvals; a joist order without approved shop drawings is not a delivery date.

See `construction-delivery.md` (buyout, early release and the tariff-exposure check).

---

## 9. Where these jobs go wrong

- Casting or forming starts before the slab section has cured — a sequence crossing hidden by logic that
  looks right.
- No room for crane assembly, casting, laydown and truck access at once; porta-johns and dumpsters parked
  in haul lanes. Draw the logistics plan per phase.
- Retention-basin excavation, dowel baskets, leveler pits or temporary fire lanes owned by no package.
- Utility design (single vs dual service, service location) differs from the drawings; found late, it
  becomes the critical path.
- A model or estimate built from architectural sheets alone when structural or MEP sheets were never
  issued — name the missing disciplines before quantifying.
- Panel weights computed from nominal sizes while openings and thickenings were ignored, so the crane
  choice or the pick sequence is wrong.

---

## 10. Universal vs local

The tilt-up sequence and its physics are universal. Local: the adopted code edition and seismic or wind
design category (which drive panel connections and bracing), dust and stormwater rules for mass grading,
the weather window (heat and monsoon in the desert Southwest, freeze in the north), union jurisdiction
for who erects and who sets deck, and the utility's process for permanent power. Guidance documents:
the Tilt-Up Concrete Association's practice guides and ACI 551.1R (tilt-up construction) and 551.2R
(design) — read the current editions.
