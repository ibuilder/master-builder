# Turnover & Closeout — planning backward from occupancy

A building is finished when someone is allowed to use it, not when the finishes are done. Read this when
planning or rescuing the last third of any job: inspections, life-safety acceptance, certificates of
occupancy, punch, commissioning, and handover to the people who will run the building.

The governing method: **start at the occupancy date and plan backward.** The last gate is almost always
a life-safety sign-off — the fire alarm accepted by the authority, the sprinklers and fire pump tested,
emergency power proven — followed by a certificate of occupancy. Everything else in the building has to
be finished, powered and tested in time for those tests. A builder who plans forward from "finishes
complete" discovers the life-safety chain a month too late.

## Contents
1. The occupancy chain
2. Life-safety acceptance — the real critical path
3. Certificates of occupancy, temporary and final
4. Commissioning
5. Punch — before, not after
6. Closeout documents and handover
7. Phased turnover
8. A backward-planning checklist
9. Where turnover goes wrong
10. Universal vs local

---

## 1. The occupancy chain

Work backward from the date the owner needs:

1. **Occupancy / opening date** — staff and furniture in, operations start.
2. **Certificate of occupancy (temporary or final)** from the building department.
3. **Final inspections** — building, fire, electrical, plumbing, elevator, health (where licensed), and
   any special inspections closed out.
4. **Life-safety acceptance** — fire alarm, sprinkler and fire pump, smoke control, emergency and standby
   power, emergency lighting, fire doors and dampers, elevators recall — each tested and witnessed.
5. **Systems complete and energized** — permanent power, systems started up, controls programmed.
6. **Utilities live** — permanent electric, water, gas, telecom.
7. **Enclosure and the areas the tests need** — rooms with detection devices, ceilings closed where
   devices mount, doors hung, dampers accessible.

Each step has a duration and an inspector's calendar. Put them on the schedule as activities with logic,
not as a single "inspections" bar (`schedule-forensics.md` §4).

---

## 2. Life-safety acceptance — the real critical path

- **Fire alarm.** Programming, device-by-device testing by the installer (pre-test), then the acceptance
  test witnessed by the authority, under NFPA 72 as adopted. The test needs every device installed,
  ceilings closed, interfaces to elevators, HVAC shutdown, door holders, sprinkler flow and tamper
  switches, and emergency power working. A fire alarm cannot be accepted ahead of the systems it controls.
- **Sprinklers, standpipes and fire pumps.** Hydrostatic tests, flushing, flow tests, fire pump acceptance
  with the pump manufacturer, the fire department connection, and alarm interface (NFPA 13, 14, 20 and
  25 as adopted).
- **Smoke control and pressurization.** Tested as a system with the fire alarm and HVAC, often the most
  complex test in the building.
- **Emergency and standby power.** Generator load bank and transfer tests, emergency lighting duration
  tests.
- **Integrated testing.** Where the code or the owner requires it (NFPA 4), the systems are tested
  together, end to end, with a written test plan — the same idea as a data center's integrated systems
  test (`mission-critical.md` §7).
- **Elevators.** State or city elevator inspection, fire service recall and emergency power operation.

Book the authorities early, give them a test plan, and run a full pre-test the week before. A failed
witnessed test usually costs days or weeks waiting for the next slot.

---

## 3. Certificates of occupancy, temporary and final

- A **temporary certificate of occupancy (TCO)** lets the owner occupy part or all of a building before
  everything is complete, provided life safety is complete for the occupied areas. TCOs are often valid
  for a limited period and must be renewed (in New York City, typically 90 days), so outstanding items
  must keep moving.
- A **final certificate of occupancy** needs every permit signed off, every inspection closed, special
  inspection reports filed, and sometimes items unrelated to the building itself (site work, landscaping,
  street work, utility sign-offs, other agencies).
- Know the **list of sign-offs** the jurisdiction requires before the CO and who obtains each one; in large
  cities it can be dozens.
- For licensed uses, the **license survey** (health department, licensing agency) is a separate gate after
  the CO (`healthcare-and-supportive-housing.md`).

---

## 4. Commissioning

Commissioning verifies that systems work as the owner needs, not just that they were installed.

- It starts at design (owner's project requirements, basis of design) and continues through submittals,
  installation checks, functional performance tests and seasonal testing (ASHRAE Guideline 0 and
  Standard 202 describe the process; LEED and many energy codes require parts of it).
- Plan functional testing after start-up and balancing, before turnover, with the operator's staff
  attending.
- **Controls** are the usual bottleneck: points programmed, graphics done, sequences tested. Start controls
  programming and point-to-point checks early.

---

## 5. Punch — before, not after

- Run **rolling quality walks** floor by floor as work finishes, so the final punch list is short. A punch
  list of thousands of items at the end means quality control did not happen during the work.
- Each item has a location, a trade, a photo, a due date and a sign-off. Track completion rate by trade.
- The owner's and architect's punch walks happen after the contractor's own list is closed, not instead
  of it.
- Hold **retainage** against punch and closeout documents, released by agreed milestones.

---

## 6. Closeout documents and handover

Collect them as the work proceeds, not in the last month:
- **As-built drawings and models**, field-verified (this is where LOD 500 legitimately comes from).
- **Operation and maintenance manuals**, warranties (with start dates), attic stock, spare parts and keys.
- **Test reports and certificates**, special inspection reports, permits and sign-offs.
- **Training** for the owner's staff, recorded.
- **Asset data** for the owner's maintenance system (COBie or the owner's format), keyed to the model.
- **Lien waivers and final releases** before final payment.

Agree the closeout list and its format at the start of the job and track it like any other submittal.

---

## 7. Phased turnover

Towers, campuses and core-and-shell buildings often turn over floor by floor or building by building.
- Each phase needs its own life-safety completeness for the occupied area and the egress path to the
  street, plus separation from ongoing work.
- Sequence turnover by **how systems can be tested and accepted**, not just by where finishes end.
- Plan elevator, loading-dock and entrance use for move-in while construction continues above.

---

## 8. A backward-planning checklist

For any target occupancy date, confirm each line has a date, an owner and float:
- [ ] Authority inspection slots booked (fire alarm, sprinkler, elevator, building, health)
- [ ] Permanent power energized and tested before fire-alarm pre-test
- [ ] Ceilings, devices and doors complete in every tested area
- [ ] Fire pump and generator acceptance tests scheduled with manufacturers
- [ ] Smoke control and integrated test plan written and reviewed with the authority
- [ ] Controls programming and point-to-point checks done before functional testing
- [ ] Special inspection reports filed and accepted
- [ ] Every sign-off required for the CO listed with who obtains it
- [ ] Punch walks rolling; closeout documents 80% collected before the final month
- [ ] Owner training and move-in logistics scheduled

---

## 9. Where turnover goes wrong

- Finishes complete, but the fire alarm cannot be tested because power, ceilings or interfaces are not done.
- One witnessed test fails and the next slot is weeks away.
- A sign-off from an agency nobody listed holds up the CO.
- Controls programming starts at the end.
- Closeout documents chased for months after occupancy, holding up final payment.
- Occupying a floor whose egress path still runs through construction.

---

## 10. Universal vs local

Planning backward from occupancy is universal. Local: which NFPA editions are adopted, who witnesses
which test, the certificate-of-occupancy process and its sign-off list, TCO rules and renewal periods,
and elevator inspection authorities. In New York City, DOB and FDNY each run their own acceptance and
sign-off processes; get the current list for the job type early.
