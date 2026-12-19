# Real Estate & Development Finance

The money machinery a master builder keeps as the spine of every decision. Read this for pro formas,
underwriting, return metrics, the capital stack, construction-loan mechanics, and JV waterfalls.

## Contents
1. The three documents
2. Residual land value
3. Return metrics (and what each hides)
4. The capital stack
5. Construction-loan mechanics (incl. the interest-reserve circularity)
6. JV waterfalls & the promote
7. Sensitivity, scenario, and the exit
8. Common traps
9. Tooling & the tokenization frontier
10. US tax and incentive overlay (2026)
11. Operating businesses inside buildings — per-bed and per-unit break-even
12. Assumable mortgages — buying the debt with the house
13. Dated facts

Physics and money are the universal parts of building. The pro forma logic below travels to every
country; only the tax treatment, currency, and market conventions change.

---

## 1. The three documents

Development underwriting reduces to three linked artifacts. Get these right and the deal is legible.

**A. Sources & Uses.** Where the money comes from (senior debt + mezz + equity) and where it goes
(land + hard + soft + financing + contingency). Must balance. The **development budget** is the "uses" side:
- *Land / acquisition* — purchase + closing + carry.
- *Hard costs* — site, structure, envelope, MEP, finishes, contingency (typically 3–10% of hard).
- *Soft costs* — design, engineering, permits & fees, legal, insurance, developer fee, marketing.
- *Financing costs* — loan fees/points, **interest carry / interest reserve** (see §5).

> **Say which area you are dividing by — this is a top-three source of bogus comparisons.** A rate per
> unit area is meaningless until the denominator is named: **GSF/GIA** (gross, to the exterior face),
> **NSF/NIA** (net functional area), **USF** (usable, inside tenant boundaries), **RSF** (usable plus a
> pro-rata share of common area, so rent is charged on more area than the tenant occupies), or net
> saleable. The spread between them is 15–30% on a normal building — enough to make a good deal look
> bad or the reverse. When converting, **state the loss factor** ("15% gross-to-net"). And say whether
> **structured parking is in or out** of the denominator: parking is cheap per unit area and enormous
> in extent, so including it can drop a headline $/m² by 20–30% while nothing about the building
> changed. The same discipline applies to costs (`construction-delivery.md` §3) and to carbon
> (`sustainability-carbon.md` §2) — a number without its denominator is not comparable to anything.

**B. Operating pro forma (stabilized).** The income the asset throws off once leased:
Gross potential rent − vacancy & credit loss + other income = **Effective Gross Income (EGI)**;
EGI − operating expenses = **Net Operating Income (NOI)**. NOI is the number the value hangs on.

**C. Cash-flow model (the returns).** Period-by-period cash flows across the hold — development draw,
lease-up, stabilized operations, and exit — from which IRR, equity multiple, and cash-on-cash are computed.

---

## 2. Residual land value

The developer's core valuation move, and the discipline behind not overpaying for dirt:

> **Residual land value = Gross development value (GDV / stabilized value) − (total development cost
> excluding land) − required developer profit.**

It answers "what can I pay for this site and still hit my return?" It's the bid ceiling in site-led
deals and the sanity check in program-led ones. GDV is usually stabilized NOI ÷ exit cap rate (or
sum of unit sale prices for for-sale product).

---

## 3. Return metrics (and what each hides)

No single metric is sufficient; a builder reads them as a set.

- **Yield-on-cost (development yield)** = stabilized NOI ÷ total development cost. Compare to the
  market **cap rate**; the spread (**development spread**, often ~150–250 bps target) is the
  compensation for taking development risk. If yield-on-cost ≤ exit cap, you're building for free — stop.
- **Cap rate** = NOI ÷ value. The market's required unlevered yield; *lower cap = higher value*.
  Set by asset quality, location, and interest rates. **Exit cap** assumption drives GDV — be conservative;
  small cap moves swing value hugely (value ≈ NOI/cap).
- **Cash-on-cash** = annual pre-tax cash flow ÷ equity invested. Ignores appreciation and time.
- **IRR** = the discount rate that zeroes NPV of all cash flows. Captures timing and magnitude but is
  *manipulable by timing* (early distributions flatter it) and assumes reinvestment at IRR. Use **XIRR**
  for irregular real-world dates.
- **Equity multiple (MOIC)** = total distributions ÷ equity invested. Ignores time but exposes IRRs
  that look great only because they're fast. Always read IRR **and** multiple together.
- **DSCR** = NOI ÷ debt service; **LTV** = loan ÷ value; **LTC** = loan ÷ cost. The lender's tests.
- **Break-even occupancy** = (opex + debt service) ÷ GPR. How much lease-up cushion exists.

---

## 4. The capital stack

Bottom (safest, paid first) to top (riskiest, paid last, highest return):

1. **Senior debt** — construction/perm loan, ~50–70% LTC, first lien, lowest cost, DSCR/LTV covenants.
2. **Mezzanine debt / B-note** — fills the gap above senior, secured by equity pledge, higher rate.
3. **Preferred equity** — a fixed preferred return ahead of common; may be hard or soft pref.
4. **Common equity** — GP/sponsor + LP investors; last paid, unlimited upside, carries the residual risk.

More leverage amplifies returns *and* risk; the master builder sizes debt to survive the downside
(stress DSCR and refinancing), not to flatter the base case.

---

## 5. Construction-loan mechanics — the interest-reserve circularity

Construction loans fund by **draw** against work-in-place, verified by a lender's inspector, on a
schedule of values (see pay apps in the delivery ref). Two subtleties trip most models:

- **Interest reserve.** Interest during construction is usually funded *by the loan itself* into a
  reserve. This creates a **circularity**: interest owed depends on the drawn balance, which includes
  the interest reserve, which depends on interest owed. Solve iteratively (or with a circular-reference/
  goal-seek routine) — a naive spreadsheet either under-reserves or blows up. This is exactly the kind
  of solver Matt's development-finance tooling automates.
- **Draw timing vs. the S-curve.** Draws follow the construction S-curve (slow–fast–slow), not a
  straight line; carry is a function of *when* dollars are outstanding, so schedule compression genuinely
  saves interest.

---

## 6. JV waterfalls & the promote

How profits split between the sponsor (GP) and investors (LP) once the money comes back. The
**waterfall** distributes cash through sequential tiers ("hurdles"):

1. **Return of capital** — LP (and GP pro rata) get their invested equity back.
2. **Preferred return** — LP earns a preferred rate (e.g., 8%) on invested capital before any promote.
3. **Promote / carried interest tiers** — above each IRR hurdle, the GP earns a disproportionate
   share (the **promote**), e.g., 80/20 to a 12% IRR, then 70/30, then 60/40 (a "**promote crescendo**").
   A **catch-up** may let the GP catch to its target share after the pref.

Solving a waterfall means finding, at each period, the split that satisfies each tier's hurdle in
order — a **tiered IRR/hurdle solver**. Model it explicitly; hand-waving the promote is how partners
end up in litigation. State whether hurdles are on **IRR** or **equity multiple**, and whether pref
is **cumulative/compounding**.

---

## 7. Sensitivity, scenario, and the exit

- **Sensitivity** — flex one variable at a time (rent, exit cap, hard cost, lease-up speed, interest
  rate). Report which two or three move the outcome most; those are what to manage.
- **Scenario** — coherent bundles (base / upside / downside) that move several variables together.
- **The exit dominates.** GDV = stabilized NOI ÷ exit cap, and exit cap is an *assumption about a
  future market*. Never let a thin deal survive only on cap-rate compression you can't control.
  Stress the exit; if the deal only works on a lower exit cap than entry, be honest that you're
  betting on the market, not on the building.

---

## 8. Common traps

- **Optimistic exit cap** relative to entry — assuming compression.
- **Contingency too thin** for the project's design maturity and site risk.
- **Ignoring carry** — long entitlement/lease-up periods quietly eat returns via interest and opportunity cost.
- **IRR without the multiple** — fast small wins flatter IRR; check MOIC.
- **Under-reserved interest** — the §5 circularity.
- **Straight-line draws** — misstates carry and DSCR-during-construction.
- **Currency/tax naivety internationally** — model in local currency; note withholding, VAT/GST on
  construction, transfer taxes, and repatriation.
- **Ignoring escalation & tariffs** — in the 2025–26 environment, metals tariffs and commodity
  volatility make flat cost assumptions a trap; carry explicit escalation (see `construction-delivery.md` §3).
- **Carbon left out of the money** — a real cost and risk now, not an ESG footnote: CBAM certificates on
  imported materials, Buy Clean compliance, and a **green premium / brown discount** at exit plus
  transition/stranded-asset risk. Underwrite it (`sustainability-carbon.md` §4), especially in the exit cap.

---

## 9. Tooling & the tokenization frontier

For actually building these models and platforms, prefer transparent, auditable engines over black boxes:
- A **development-finance app** with an XIRR solver, the interest-reserve circularity solver, and a
  JV-waterfall tier solver (positioned against Argus/Rabbet-class tools) — this is a tool Matt has
  specified and built; reach for it for underwriting and waterfall work.
- **PropWise** — investment platform with MLS ingestion, a proforma engine, and subscription tiers —
  for pipeline and acquisition analysis.

**Tokenization / fractionalization** is the capital-formation frontier: fractional ownership of an
SPV via tokens. The sober architecture (as in Matt's tokenization platform) is **cap-table-first and
custody-light**: get the SPV, PPM, and cap table right *before* any token layer; flat fee, **zero fund
custody**, and clean broker-dealer and securities analysis. Reason through the structure and the risk
register (SPV/PPM obligations, broker-dealer exposure, token-layer sequencing) — then route the final
securities, KYC/AML, and cross-border questions to qualified counsel. The technology does not change
the securities law; it only changes the plumbing.

---

## 10. US tax and incentive overlay (2026)

Tax law changes the after-tax return, and therefore what a buyer pays. The **One Big Beautiful Bill Act**
(P.L. 119-21, signed 4 July 2025) reset the US overlay. Model these explicitly in any US deal, then route
the specifics to a CPA — eligibility turns on dates, property classes and elections.

- **100% bonus depreciation is back and permanent** for qualifying property acquired and placed in
  service after 19 January 2025. A **cost segregation** study moves building components into 5-, 7- and
  15-year classes so they qualify. Compare it against a 1031 exchange on short holds or low-basis assets:
  immediate expensing can beat deferral.
- **Qualified production property** — a new, temporary election lets manufacturers expense qualifying
  *nonresidential real property* used in production. It changes the build-vs-lease math for industrial
  users; confirm placed-in-service windows before relying on it.
- **Opportunity Zones are permanent ("OZ 2.0").** States designate a new round of zones every ten years,
  starting 1 July 2026, with a rolling five-year deferral, a 10% basis step-up (30% in rural zones), and
  the 10-year exclusion retained. Check whether a site sits in a *current* tract, not a 2018 one.
- **LIHTC expanded** — a larger 9% allocation and a lower bond-financing test for the 4% credit, which
  brings more 4%/bond deals into feasibility. Pair it with operating subsidy for supportive housing
  (see `healthcare-and-supportive-housing.md` §7).
- **Green incentives curtailed.** **179D** (commercial efficiency deduction) ends for construction
  beginning after 30 June 2026 and **45L** (new energy-efficient homes) for homes acquired after that
  date; 48E solar and wind credits phase down on placed-in-service deadlines. Do not carry them in a pro
  forma for a project that has not started.
- **QBI deduction (199A) made permanent**, and the business-interest limit returns to an EBITDA basis,
  which helps leveraged developers.

The lesson for the model: put tax in its own block, dated, with each assumption tagged to the statute
and its sunset. A tax benefit that depends on a start date is a schedule risk.

---

## 11. Operating businesses inside buildings — per-bed and per-unit break-even

Some real estate earns nothing unless a licensed or staffed business runs inside it: hotels, senior
living, behavioral health, detox and residential treatment, child care, data centers. Underwrite the
**operation**, then the building, because the operation decides whether rent gets paid.

- **Find the break-even unit rate.** Total annual cost (staff + operations + debt service + reserves) ÷
  (beds or units × 365 × stabilized occupancy) = the rate per bed-day (or key-night) needed to break
  even. Compare it with what payers actually pay. A plan whose break-even sits above the assumed rate has
  an **operating gap** that must be funded by grants, philanthropy or a sponsor, every year.
- **Staffing is the cost.** In care settings, labor is often 60–70% of operating cost and is set by
  regulation (ratios per bed or per shift). Model staff from the licensing ratios, not from a $/bed
  rule of thumb.
- **Local cost inverts rankings.** The same 32-bed program can earn more than a million dollars a year in
  a low-rent, low-wage market and almost nothing in New York City. Rank candidate cities on margin after
  local rent and wages, not on need alone.
- **Ramp-up is a real period.** Occupancy climbs over months while full staff is on payroll. Carry an
  operating reserve for the ramp and pre-opening costs (hiring, training, licensing surveys).
- **The license gates the asset.** No license, no revenue; and a license is often tied to the operator
  and the specific building. See `healthcare-and-supportive-housing.md`.

---

## 12. Assumable mortgages — buying the debt with the house

In a high-rate market, an **assumable** FHA, VA or USDA loan at a 2–3% rate is worth real money: the
buyer takes over the seller's loan balance and rate and pays the rest in cash or a second loan.

- **Value it as a rate spread.** Compare the payment on the assumed balance with the payment on a new
  loan at today's rate; that monthly saving over the remaining term, discounted, is what the assumption
  is worth.
- **The equity gap is the catch.** Price minus loan balance is cash to close (or a second lien), often
  $150k–$250k on a mid-priced house. A low rate on a small balance can be worth less than it looks.
- **FHA** assumptions need full credit qualification and owner-occupancy. **VA** assumptions are open to
  non-veterans, but the seller's VA entitlement stays tied up unless a veteran buyer substitutes theirs —
  many sellers will not agree without substitution.
- **Servicers are slow.** Plan on 60–90 days to close and build that into the contract.
- **Check the HOA and the listing claims** against county parcel records; a rate quoted in a listing
  and in a calculator can differ.

---

## 13. Dated facts

| Fact | As of | Re-check by |
| --- | --- | --- |
| OBBBA provisions (bonus depreciation, OZ 2.0, LIHTC, 179D/45L sunset) | 2026-12-19 | 2027-06-30 |
| Assumable-loan servicing times (60–90 days) | 2026-08-31 | 2027-06-30 |
