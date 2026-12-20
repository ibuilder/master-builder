# Construction Delivery

How a project actually gets bought, built, sequenced, and controlled. Read this for delivery-method
selection, contracts, estimating, scheduling, procurement, and construction administration.

## Contents
1. Delivery methods (and when each fits)
2. Contract families (global)
3. Estimating — classes and drivers
4. Scheduling — CPM, pull planning, lookaheads, long-leads
5. Procurement, supply chain, and prefab/DfMA
6. Construction administration & controls
7. Quality, safety, and non-conformance
8. Tooling
9. Dated facts

---

## 1. Delivery methods (and when each fits)

The delivery method sets who holds which risk and when the price is known. Choose it to match the
owner's priorities among **cost certainty, speed, quality, and design control.**

> **Read the menu as a history, not a list.** Building was once delivered by a single accountable
> master builder holding design and construction together. That fragmented in the 18th–19th centuries —
> **an adaptation, not a fall**: formal architectural education, engineering as a discipline, and
> industrial-scale demand outgrew any one craft lineage, and specialization bought real technical depth.
> What it cost was integration. Design-bid-build separates design from construction, which externalizes
> the **coordination burden onto the owner** — usually the party least equipped to carry it — and sets up
> adversarial incentives when design assumptions meet field reality. Every method below is a different
> answer to the question *how much integration do we buy back, and who pays for it?* The market keeps
> answering "more": design-build is projected at **up to 47% of US non-residential construction spending
> in assessed segments in 2026** (DBIA/FMI), rising beyond that later in the decade. Choosing a delivery
> method is choosing where the seams will be — and seams are where projects fail.

- **Design-Bid-Build (DBB)** — design fully, then bid to a GC (usually low bid). Max design control,
  lowest collusion risk, but slowest and adversarial on changes. Common for public work.
- **Design-Build (DB)** — one entity for design + construction. Fast, single point of responsibility,
  fewer owner-side gaps; owner cedes some design control. Good for speed and clear programs.
- **Construction Manager at Risk (CMAR / CM/GC)** — CM joins in preconstruction for constructability
  and budgeting, then delivers under a **Guaranteed Maximum Price (GMP)**. Collaboration of DB with
  more owner design control. Common for complex institutional work.
- **Integrated Project Delivery (IPD)** — multiparty relational contract, shared risk/reward, shared
  BIM. Highest collaboration, best for complex projects with sophisticated owners.
- **EPC / turnkey** — Engineer-Procure-Construct, lump-sum, single accountability; dominant for
  industrial, energy, and infrastructure, and common internationally.
- **Public-Private Partnership (P3 / PPP)** — private finance + delivery + often operations (DBFO/M).
  For infrastructure and social assets; shifts lifecycle risk to the concessionaire.

Match to context: cost certainty + public accountability → DBB/GMP; speed → DB; complexity + owner
control → CMAR/IPD; infrastructure → EPC/P3.

---

## 2. Contract families (global)

Know the family; the clauses that fight are always the same: scope, price mechanism, time/EOT,
change/variation, payment, risk allocation, indemnity, LDs, dispute resolution.

- **AIA (US)** — A201 general conditions; A101/A102/A133 owner-contractor; B-series owner-architect.
- **ConsensusDocs (US)** — collaborative alternative to AIA.
- **FIDIC (international)** — the global standard for cross-border work: **Red** (build to employer's
  design), **Yellow** (design-build/plant), **Silver** (EPC/turnkey), **Green** (short form). Rainbow suite.
- **NEC4 (UK/international)** — collaborative, activity/option-based (Options A–F), proactive early-warning
  and programme management.
- **JCT (UK)** — traditional UK building contracts.

Internationally, FIDIC is usually the lingua franca; know which book matches the delivery method and
who carries design risk under it. The clause-by-clause fight over *who carries what* — site conditions,
delay and EOT, LDs, indemnity, and the insurance and bonds behind them — is in `risk-insurance.md`.

---

## 3. Estimating — classes and drivers

Never present an estimate without its **class** and basis; a ROM is not a bid. (AACE-style classes:)
- **Class 5 — ROM/order-of-magnitude** (concept): ±30–50%, from $/area or $/key.
- **Class 3 — budget/semi-detailed** (SD/DD): ±10–20%.
- **Class 1 — definitive / GMP / bid** (CDs): ±5–10%, quantity-take-off + priced subs.

Cost drivers to interrogate: location cost index (labor + material), building type/complexity,
structural system, floor-to-floor and façade ratio, site & foundations (the great cost wildcard),
MEP intensity, finishes level, schedule (acceleration costs money; so does carry), market conditions
(escalation), and procurement route. Always carry **escalation** and a **contingency** sized to the
design maturity and risk. State currency + date on every number.

> **The 2025–26 escalation environment is a live driver, not a background assumption.** US **Section 232
> tariffs of 50% on steel and aluminium (June 2025) and on the copper content of many products (August
> 2025)** remain in force with only limited exceptions; a February 2026 Supreme Court ruling struck down
> other tariffs but did not reach these. The BLS producer price index for **inputs to new nonresidential
> construction rose 11.9% from September 2025 to September 2026** — the largest 12-month rise in four
> years — led by metals, diesel and freight, and AGC members report steel *availability*, not just price,
> as a problem. Products with embedded steel move too: precast concrete rose 10.5% over the same year.
>
> **Name the index, and check it yourself — the published indices disagree, materially.** Bid-price
> indices (what owners pay) run well below input-cost indices (what contractors pay), because
> contractors have been absorbing part of the rise outside the data-centre market. In **Q3 2026**
> Mortenson's nonresidential index rose **+1.58% on the quarter and +5.60% year over year**, against the
> 11.9% input-cost figure above. In Q1 2026 Mortenson (+6.77% y/y) and Turner (+3.1% against the 2025
> average) differed by more than 2× — different baskets, geographies, and bid-price-vs-input-cost bases.
> So **"construction escalation is X%" is not a fact until you say whose index, which quarter, and which
> market**; pick the index that matches your project type and location, quote it with its date, and
> re-check it at estimate time rather than carrying a number forward.
>
> **Tariff-exposure check (run it on every estimate).** List the scopes whose cost is mostly metal —
> structural steel, joists and deck, rebar and embeds, metal panels, curtain wall, electrical gear,
> conductors and busway, ductwork, precast — and for each one: (1) its share of hard cost, (2) whether the
> price is firm, and until when, (3) who carries an increase under the contract, and (4) whether a
> **procurement-only early release** (buy the material now, erect later) is worth its carrying cost. On
> a tilt-up warehouse the joists, deck and columns alone can be a third of the shell cost, which is why
> an early material lock-in letter to the steel supplier is a normal preconstruction move (see
> "Buyout and scope exhibits" below). Treat metals, and anything imported, as volatile: get **firm quotes
> with expiry dates**, negotiate **price-escalation / material-cost clauses** (who carries the tariff and
> commodity risk — the allocation question, and the clauses that settle it, are in `risk-insurance.md`
> §3), buy out and lock long-leads early, and carry escalation explicitly rather than burying it. In the
> EU, **CBAM** now adds a carbon cost to imported steel/cement/aluminium (see `sustainability-carbon.md`).
> Confirm current tariff and commodity levels at estimate time — they move on policy, not on cycles.

---

## 4. Scheduling — CPM, pull planning, lookaheads, long-leads

- **CPM (Critical Path Method)** — the master schedule; the **critical path** is the chain with zero
  float that sets the finish date. Manage float, not just activities; protect the critical path.
- **Last Planner / pull planning** — the lean field method: the crews who do the work plan backward
  from milestones, make ready by removing constraints, and commit to weekly work plans. Measured by
  **PPC (Percent Plan Complete)**. Massing includes a Last Planner board for exactly this.
- **Lookaheads** — the rolling **4–6 week** (and 1-month) windows that turn the master schedule into
  actionable constraint-removal; the workhorse of field coordination.
- **Long-lead procurement** — the schedule killer. Switchgear, generators, elevators, chillers,
  curtain wall, structural steel, custom AHUs can carry many-month or year-plus lead times. Electrical
  gear has blown out: as of 2026 **large power transformers run 2–4 years** and switchgear is measured
  in quarters — for power-intensive projects the electrical infrastructure, not the structure, is
  frequently the critical path (see the interconnection gate in `global-codes.md` §2). Maintain a
  **long-lead expediting log** and release these early — often before CDs are complete. (This is a
  deliverable Matt has produced on live projects.)


For the end of the job — life-safety acceptance, certificates of occupancy, commissioning, punch and
handover, planned backward from the occupancy date — see `turnover-and-closeout.md`.

For reviewing, rebuilding, health-checking, resource-loading or marking up a schedule — especially a PDF
print with no native file — see `schedule-forensics.md`.

### Delay analysis — how you prove it, not just assert it

When the job runs late, "who caused it" stops being a conversation and becomes an evidentiary exercise.
Two published frameworks govern, and they are **complementary rather than competing**: the **SCL Delay
and Disruption Protocol (2nd edition)** and **AACE International RP 29R-03, Forensic Schedule
Analysis**, which sets out nine methodologies. Name the one you are using and why — an unnamed method
is the first thing the other side attacks.

**Classify the delay before you measure it.** Three questions, in order, and they are independent:

1. **Excusable?** Was the cause outside the contractor's control (owner change, design error, differing
   site conditions, permit delay, exceptional weather, force majeure)? If not, it is **non-excusable** —
   the contractor absorbs it and may owe LDs.
2. **Compensable?** Excusable buys *time*. Money is a separate question: owner-caused delay is normally
   **excusable and compensable** (prolongation costs follow); neutral events like weather are usually
   **excusable but non-compensable** — time, no money. Conflating the two is the most common and most
   expensive error in this whole area.
3. **On the critical path?** A delay to an activity with float consumes float, not time. **Whoever owns
   the float matters** — many contracts are silent, and "float belongs to the project" versus "to the
   contractor" changes the answer. Check the clause before you argue.

**Concurrent delay** — two independent causes, one owner-side and one contractor-side, driving the same
period — is where most disputes actually live, and the treatment is jurisdiction- and contract-specific.
Get it advised, not assumed.

**The method families** (AACE groups them by observational vs modelled, static vs dynamic, additive vs
subtractive):

| Method | What it does | Best for |
|---|---|---|
| **As-planned vs as-built** | Compares the baseline to what happened | Simple, cheap, weakest evidentially |
| **Windows / contemporaneous period analysis** | Walks the schedule period by period using the updates as they were | The most defensible, and usually preferred where updates exist |
| **Impacted as-planned** | Inserts delay events into the baseline | Prospective EOT; ignores what actually happened |
| **Time impact analysis (TIA)** | Models a single event against the schedule current at that moment | Contemporaneous EOT applications — often what the contract requires |
| **Collapsed as-built ("but-for")** | Removes delays from the as-built to show what would have happened | Retrospective claims; contentious, sensitive to assumptions |

**What actually decides these cases is records, not method.** Contemporaneous, dated evidence —
schedule updates, daily reports, weather logs, correspondence, and above all **notice given on time** —
beats a sophisticated analysis built after the fact. Most delay disputes are notice disputes. Keep an
updated CPM throughout, not a baseline you stopped maintaining at month three.

> Delay entitlement is contractual and jurisdictional. Reason through the classification and the method
> here, then route the claim itself to a scheduling expert and construction counsel — the standards
> above set out the technique, and the specific clause and forum set the outcome.
> (Allocation and the EOT/compensability clauses: `risk-insurance.md` §3.)

---


## 5. Procurement, supply chain, and prefab/DfMA

- **Buy-out** — converting the estimate into awarded subcontracts and POs; scope-gap analysis is
  where budgets are won or lost. The method is below.
- **Equipment-driven projects** — where the building houses a machine (automated storage and
  retrieval, a vehicle-vending tower, sortation, process equipment), the **equipment vendor's
  selection, design and commissioning** usually drive the critical path, not the structure or the
  envelope. Select the vendor first and let its interface drawings set the structure.
- **Phasing on a live operating site** — expansions and reconditioning work on a site that must keep
  running (an auction lot, a distribution yard, a hospital campus) are planned around **displaced
  capacity**: how many spaces, doors or beds each phase takes out of service and for how long. Model the
  phases on a drawing with a capacity ledger, and agree the peak displacement with the operator before
  pricing.
- **Prefabrication / modular / DfMA (Design for Manufacture and Assembly)** — move work off the
  critical path and into a controlled factory: volumetric modules, panelized façades, MEP racks,
  bathroom pods. Trades speed, quality, and site-labor risk for early design lock and transport/
  logistics constraints. Increasingly essential where site labor is scarce or expensive.
- **Global supply chain** — lead times, tariffs, currency, and logistics belong in the schedule and
  the estimate, not as an afterthought — especially for cross-border projects.

### Buyout and scope exhibits — where the budget is actually won

A subcontract is only as good as its **scope exhibit**: the attachment that says what the price
includes. Most change orders on a well-run job trace back to a gap or an overlap between two exhibits,
not to the drawings. Build every exhibit from the same skeleton so gaps show up as empty sections:

1. **Intent and scope summary** — one paragraph a superintendent can read in the field.
2. **General requirements** — the project-wide clauses every trade carries (site rules, safety, dust and
   stormwater, hours, cleanup, coordination, as-builts). Write them **once** and attach to every package.
3. **Inclusions**, by spec section and drawing sheet.
4. **Over-and-above items** — work the sub prices separately because quantity is unknown.
5. **Exclusions** — every one of them is someone else's inclusion. Track it to the package that picks it up.
6. **Clarifications, allowances, unit prices, alternates.**
7. **Schedule** — the activities and durations the sub is held to, taken from the CPM, not invented.
8. **Safety, closeout, attachments, and a price recap** that ties to the bid tab.

**The scope-gap matrix.** Lay every package's inclusions and exclusions against the CSI divisions and
the drawing list in one grid. A cell nobody owns is a future change order; a cell two packages own is a
duplicate you are paying for. Classic orphans: firestopping at another trade's penetrations,
dowel baskets and slab leave-outs, dock-leveller pits, retention-basin excavation, temporary power and
water, and the hand-off between site utilities and building utilities at the 5-ft line. When the gap is
the **design's** fault (the scope is not on any drawing), it becomes a **buyout-gap RFI**, not a
buyout negotiation.

**Early-release mechanics (LNTP and procurement-only packages).** When the owner issues a **limited
notice to proceed** before the GMP, release only what protects the schedule or the price: survey and
layout, mass grading and site prep, SWPPP, and **procurement-only** packages for long-lead or
tariff-exposed material (joists, deck, columns, electrical gear) that **explicitly exclude erection**.
A procurement-only exhibit says what is bought (and stored, insured, delivered) and what is not
(installation, miscellaneous steel, field work). Follow it with a short **price lock-in letter** to the
supplier on the day the release is signed. Every early release is capped by the LNTP amount, so tie
each one to the LNTP line it draws against.

**Partial awards.** When the owner buys only part of a bidder's scope, rewrite the exhibit to the awarded
items alone and remove the allowances and contingency references that belonged to the withdrawn
portion. A partial award that still carries the full exhibit invites the sub to claim the rest later.

**Bid leveling.** Normalize every bid to the same scope before comparing numbers: add the exclusions back
at your own estimate, strip the extras, and only then rank. The low number on the bid tab is often not
the low bid.

**Carry one price on a change item.** When several subs price a change, the cost record (PCI / PCO /
change event) carries the **selected** bidder's number only; the others go in a reference folder as
backup. Two numbers on one record will be read as the higher one.

**Owner- and design-furnished register.** Before buyout closes, list everything the owner, the design
team or a utility must deliver for the work to proceed — utility designs and service letters, owner-
furnished equipment, special inspections, geotechnical confirmations, permits held by the owner — each
with its contract reference, a **need-by date tied to the CPM activity it feeds**, and the impact if
late. This register is the contractor's best evidence in a later delay claim (§4).

---

## 6. Construction administration & controls

The daily machinery of building. Each artifact is both a communication and a contractual record:

- **RFI (Request for Information)** — formal question to the design team to resolve a gap/conflict.
  Good RFIs are specific, cite the document, propose a resolution, and flag cost/schedule impact.
- **Submittals** — shop drawings, product data, and samples the contractor submits for the design
  team to review against the contract documents before fabrication/installation. Track against the
  schedule; a late submittal is a late long-lead is a late project.
- **Change management** — change events → potential change orders → **change orders (COs)**, each with
  cost + time impact; track **change-event cost exposure** against contingency.
  **Auditing a priced CO (owner side)** is a distinct skill and normally an hour or more of PM time per
  change. Four checks, in order of how reliably they find money:
  1. **Markup / O&P / bond caps** — is the applied markup within the contract's cap, and is it
     **stacked**? Overhead-and-profit taken again at each tier (sub → sub-sub → GC), or a bond/insurance
     percentage applied on top of a marked-up base, quietly compounds. Check the contract exhibit.
  2. **Unit-price inflation** — line rates against the contract's rate schedule or the awarded bid tab.
     Rates that were competitive at bid often are not in a change.
  3. **Labor-rate padding** — billed rates and classifications against the agreed labor-rate schedule
     (and, on T&M tickets, whether the classification billed matches the work performed).
  4. **Quantity tie-out** — claimed quantities against the drawing set or an independent takeoff.
  Recompute every extension from quantity × rate rather than trusting a printed total, and report each
  finding as *a dollar amount with a page reference*. Distinguish arithmetic findings (assertable) from
  judgment ("is 42 hours reasonable?" — surface it, don't rule on it). The method, and the extraction
  traps that make naive checking produce false positives, are in `document-intelligence.md`.
- **Payment applications** — **AIA G702/G703** (or local equivalent): the schedule of values, percent
  complete, stored materials, and retainage that drive the monthly draw. Ties directly to the lender
  draw (finance ref §5).
- **Coordination** — clash resolution and action items from the coordinated model / BCF (see
  `digital-toolkit.md`); resolve in the model, not in the field.
- **Cost & schedule controls** — earned value where warranted, budget vs. committed vs. forecast,
  and the lookahead as the operating rhythm.

These are exactly the workflows Matt's tools automate (RFI draft generation, submittal-log analysis,
Procore submittal-date automation via API/Selenium, pay-app generation) — reach for them to do the
work, not just describe it.

---

## 7. Quality, safety, and non-conformance

- **QA/QC** — QA is the system (procedures, ITPs, inspections); QC is the checking of the work.
  Benchmark mock-ups and first-of-kind inspections catch systemic defects early.
- **Non-Conformance Reports (NCRs)** and formal notices — document defective/nonconforming work,
  the disposition (rework/repair/accept-by-concession), and prevention. A paper trail that protects
  the project.
- **Logistics and safety planning** — phased site plans, crane and lift plans, fall zones, OSHA and State
  Plan citations, heat, and QA/QC hold points: `site-logistics-safety.md`. For warehouse and tilt-up
  sequencing: `industrial-tiltup.md`.
- **Safety** — the non-negotiable. OSHA (US, incl. OSHA 30), CDM Regulations (UK), local equivalents.
  Safety is a leading indicator of a well-run job; a chaotic site is an unsafe site and usually a
  late one. Design for safety and constructability, plan the high-risk sequences, and never let
  schedule pressure erode it.

---

## 8. Tooling

To run the work rather than just narrate it, prefer interoperable platforms and reach for the ones
already built:
- **Massing** GC portal (near-100 modules), 5D cost/schedule, ISO 19650 CDE, CPM schedule, TRIR
  safety tracking, Facility Condition Assessment — the integrated command layer on one IFC-keyed model.
- **FieldForge** — pay-per-use RFI Draft Generator and Submittals Log Analyzer for mid-size GCs.
- **gcPanel / ConstructAI** — Next.js + TypeScript + Tailwind construction-management dashboard,
  modular by real workflow (Contracts, Cost, Engineering, Field, Reporting, Resources, Safety) with a
  uniform list/form component structure.
- **Procore** and BuildingConnected in the commercial ecosystem; automate the repetitive workflow via
  their APIs.

Match the tool to the control it serves, and keep the data in open formats so it survives the project.

---

## 9. Dated facts

| Fact | As of | Re-check by |
| --- | --- | --- |
| Section 232 tariffs: 50% steel, aluminium, copper content | 2026-10-15 | 2027-03-31 |
| PPI inputs to new nonresidential construction +11.9% y/y (Sep 2026) | 2026-10-15 | 2027-03-31 |
| Mortenson nonresidential index Q3 2026: +1.58% q/q, +5.60% y/y | 2026-12-19 | 2027-03-31 |
| Large power transformers 2–4 year lead times | 2026-07-31 | 2027-06-30 |
