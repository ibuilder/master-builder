# Mission-Critical Facilities — data centers and buildings that cannot go down

Read this for data centers (hyperscale, colocation, enterprise, edge, "AI factories"), powered shells,
and other facilities where downtime is the failure mode: telecom, critical labs, some hospital systems.
It is written for an owner's representative or a builder's project manager, not a design engineer — it
names the decisions and the risks, and routes the engineering to the engineer of record.

The governing fact for 2026: **power, not land or structure, decides where and when these buildings get
built.** Rack densities climbing into the hundreds of kilowatts per rack for AI training have pushed
cooling from air to liquid and pushed electrical gear and utility capacity onto every critical path.

## Contents
1. What makes it mission-critical
2. Power is the critical path
3. Redundancy and the vocabulary (Tier, N+1, 2N)
4. Cooling — air, liquid, and both
5. The building and the site
6. Long-lead equipment and procurement
7. Commissioning — levels 1 to 5
8. Delivery models and the owner's rep role
9. Where these projects go wrong
10. Universal vs local
11. Dated facts

---

## 1. What makes it mission-critical

The building exists to keep a load running. Everything is judged by **availability**: what single
failure, or maintenance activity, can take the load down? That one question drives redundancy, the
electrical and mechanical topology, the testing program and the cost. A data hall costs far more per
square foot than the shell around it, and most of the money sits in electrical and mechanical systems.

Three kinds of project look alike from the outside and differ inside:
- **Powered shell** — a warehouse-like building with utility capacity and pathways; the tenant fits out
  (see `industrial-tiltup.md` for the shell).
- **Turnkey / build-to-suit** — the developer delivers the full critical infrastructure to the tenant's
  basis of design.
- **AI / high-density hall** — liquid-cooled, very high rack density, often designed around one chip
  generation, with a short and fixed delivery window tied to hardware arrival.

---

## 2. Power is the critical path

- **Utility capacity.** Large campuses need tens to hundreds of megawatts. The utility's **will-serve**
  letter, load study, interconnection queue and any transmission or substation work can run years and
  decide the site. A site without a realistic power date is not a site.
- **On-site substation and medium-voltage distribution**, often built by or for the utility under its
  own standards and schedule.
- **Backup power.** Diesel (or gas) generators sized for the critical load, with fuel storage — which
  brings **air permits** for emissions and run hours, fire-code limits on fuel, and noise.
- **UPS and batteries.** Increasingly lithium-ion, which brings energy-storage fire-code requirements
  (the 2027 I-Codes add provisions for data centers and energy storage systems).
- **Interim power.** Some projects bridge to the utility date with temporary or on-site generation;
  price its permits, fuel and emissions limits honestly.

Build the schedule backwards from the energization date and the hardware delivery date, not forwards
from groundbreaking.

---

## 3. Redundancy and the vocabulary (Tier, N+1, 2N)

- **N** — the capacity the load needs. **N+1** — one spare component. **2N** — two complete systems,
  each able to carry the load. Distributed and block-redundant topologies sit in between.
- **Concurrently maintainable** — any component can be taken out for maintenance without dropping the
  load. **Fault tolerant** — any single failure is tolerated without dropping the load.
- **Uptime Institute Tiers I–IV** describe these levels (Tier III is concurrently maintainable, Tier IV
  fault tolerant), and certification of design and constructed facility is a separate, paid process.
  **TIA-942** and **EN 50600** are other frameworks. **Do not use "Tier" for a building Uptime has not
  certified** — not "Tier III", and not hedged forms like "designed to Tier III principles" either: Uptime
  treats self-assessed Tier claims as misuse of its program, and for service providers it has tied design
  certification to certification of the constructed facility. For an uncertified building, describe what
  it does instead: "concurrently maintainable power and cooling, N+1 UPS and generators, dual utility
  feeds".

Redundancy is a cost decision the owner makes against the cost of downtime; make it explicit early.

---

## 4. Cooling — air, liquid, and both

- **Air** (CRAH/CRAC units, hot/cold aisle containment, economizers) works to moderate densities.
- **Liquid** — direct-to-chip cold plates fed by **coolant distribution units (CDUs)**, rear-door heat
  exchangers, or immersion — is now standard for AI training hardware; industry forecasts expected
  liquid-cooled capacity to overtake air cooling during 2026.
- **Both, always.** Even fully liquid-cooled racks reject some heat to air (power shelves, memory,
  storage, switches), so halls carry both systems.
- **Heat rejection and water.** Chillers, dry coolers, cooling towers and adiabatic systems trade power
  against water. Water use is now a permitting and community issue in many places; get the water source
  and its approvals in writing.
- **Building consequences.** Liquid cooling brings piping in or under the hall, leak detection, heavier
  floor loads, and coordination that is denser than any office or warehouse.

---

## 5. The building and the site

- **Structure.** Heavy floor and roof loads (racks, batteries, rooftop equipment), vibration limits,
  and wide clear spans.
- **Envelope and security.** Physical security layers, setbacks, anti-ram barriers, controlled entries.
- **Fire protection.** Pre-action sprinklers, clean-agent suppression in some rooms, very early smoke
  detection, and NFPA 75/76 where adopted or specified; energy-storage rooms have their own rules.
- **Site.** Generator yards, fuel, substation, fiber diversity (two separate routes in), stormwater,
  noise at the property line, and room for the next phase.
- **Community and permitting.** Noise, water, diesel emissions and tax incentives make data centers
  politically visible; plan for public hearings and conditions.

---

## 6. Long-lead equipment and procurement

Large power transformers, medium-voltage switchgear, generators, UPS, busway, CDUs and chillers carry
lead times measured in quarters or years (`construction-delivery.md` §4). Common practice:
**owner-direct procurement** or early **reservation agreements** with manufacturers, standardized
designs repeated across sites, factory witness testing, and an expediting log tied to the CPM. The
contractor installs equipment it did not buy, so the interfaces (who receives, stores, insures, sets and
warranties) must be written down.

Metals tariffs hit this equipment hard: transformers, switchgear and conductors are copper- and
steel-heavy. Run the tariff-exposure check from `construction-delivery.md` §3.

---

## 7. Commissioning — levels 1 to 5

Commissioning proves the redundancy works. The common staged program:

| Level | What it proves |
|---|---|
| L1 | Factory witness testing of major equipment |
| L2 | Site acceptance — delivered undamaged, installed per manufacturer |
| L3 | Start-up of each piece of equipment |
| L4 | Functional performance testing of each system |
| L5 | **Integrated systems testing (IST)** — the whole facility under simulated load, including failure scenarios (utility loss, generator start, transfer, cooling failure) |

Load banks, failure scenarios and the scripts for each are planned months ahead. IST is usually on the
critical path, and a failed scenario means rework and a retest. Budget time for it honestly.

---

## 8. Delivery models and the owner's rep role

Delivery is usually design-build or CM at risk with heavy early-trade involvement (electrical and
mechanical design-assist), and often a **program** of repeated buildings rather than a single project.
The owner's representative manages the basis of design, the utility, owner-furnished equipment,
commissioning, change control and the schedule against hardware delivery. Speed and repeatability beat
custom optimization; a design that changes building to building loses the learning curve.

---

## 9. Where these projects go wrong

- Power date assumed rather than contracted.
- Owner-furnished equipment arrives late or without the interface agreements.
- Design churn as chip generations change cooling and power assumptions mid-project.
- Commissioning compressed at the end, so IST fails or is rushed.
- Water, noise or emissions conditions discovered at a public hearing rather than in due diligence.
- A powered shell sold as "data-center ready" without the utility capacity behind it.

---

## 10. Universal vs local

Redundancy logic, commissioning and the power-first schedule are universal. Local: the utility's process
and tariff, air permits for generators, water rights and use limits, the fire code's treatment of
energy storage, tax incentives (sales-tax exemptions on equipment are common in US states), and grid
connection rules abroad (EU grid queues, national data-center energy rules).

---

## 11. Dated facts

| Fact | As of | Re-check by |
| --- | --- | --- |
| Liquid-cooled capacity forecast to exceed air during 2026 | 2026-04-22 | 2027-04-30 |
| 2027 I-Codes add data-center and energy-storage provisions | 2026-11-30 | 2027-06-30 |
