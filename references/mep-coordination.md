# MEP Coordination — making the systems fit before they are built

Mechanical, electrical, plumbing and fire-protection systems are designed as diagrams and built as
three-dimensional objects that must share the same ceiling, shaft and wall. Read this when running or
reviewing a coordination process, triaging clashes, setting up a coordination model, or deciding when an
area is ready to fabricate.

The governing idea: **coordination is a managed production process, not a clash report.** The output is
not "zero clashes"; it is a signed-off, buildable layout for each area, released to fabrication in the
order the field needs it.

## Contents
1. What coordination is for
2. Who models what, at what detail
3. The coordination sequence and priority rules
4. Clash triage — real, soft and noise
5. Sign-off and release to fabrication
6. Running the meeting
7. Shafts, ceilings and the hard spaces
8. Where coordination goes wrong
9. Tools
10. Universal vs local

---

## 1. What coordination is for

- **Fit.** Every duct, pipe, conduit, tray and sprinkler line has a place, with clearance for insulation,
  hangers, access and maintenance.
- **Prefabrication.** Coordinated layouts let trades prefabricate racks, risers and assemblies off site.
- **Schedule.** Areas are released in the order the field installs them; coordination runs ahead of the
  field by a fixed lead.
- **Fewer RFIs and change orders.** Conflicts found in the model cost an hour; in the field they cost rework.

---

## 2. Who models what, at what detail

Write it in a **BIM execution plan** at the start:
- Each trade models its own work at fabrication detail (roughly LOD 350–400 for coordination and
  fabrication) from the design model or drawings.
- The design team's model is usually the starting point, not the coordination model.
- Agree units, origin and coordinates, file formats (native and IFC), naming, update frequency, and the
  common data environment where models live.
- Include structure and architecture (slab edges, beams, ceilings, walls, soffits) — coordination fails
  if the structure in the model is wrong.

---

## 3. The coordination sequence and priority rules

Coordinate area by area, in field order, with fixed priority rules so trades know who moves:

1. **Gravity systems first** — sanitary and storm drainage cannot go uphill.
2. **Large ductwork** — the biggest and least flexible.
3. **Sprinkler mains** and other large pipe.
4. **Cable tray and large conduit.**
5. **Domestic water, hydronic and smaller pipe.**
6. **Small conduit and branch work** — most flexible, routes last.

Also agreed up front: clearances (access to valves, dampers, panels; code working space in front of
electrical equipment), hanger zones, insulation thickness, and ceiling heights that cannot move.

---

## 4. Clash triage — real, soft and noise

Automatic clash detection produces thousands of hits; most are noise. Triage by type:

- **Hard clashes** — two objects in the same space. Real if both are modeled correctly.
- **Soft clashes / clearance** — access zones, maintenance space, insulation, working clearance.
- **Workflow clashes** — sequence problems: one system blocks another's installation.
- **Noise** — duplicate objects, a hanger hitting the thing it hangs, tolerance-level overlaps, objects
  in the wrong model version.

Group clashes by **location and system pair**, assign each group to a trade, and track resolution by area,
not by clash count. A falling clash count is not progress if the hard areas are not signed off.

---

## 5. Sign-off and release to fabrication

- An area is **coordinated** when every trade signs that its work fits, clearances are met, and the
  architect and engineer have accepted any changes to the design intent (ceiling heights, routing,
  equipment locations).
- **Release to fabrication** follows sign-off. Freeze the area's model; changes after release go through
  a controlled process because they now cost fabricated material.
- Track sign-off by area on a board the field can see: the field should never install in an area that is
  not signed off.

---

## 6. Running the meeting

- Weekly (or more often at peak) with each trade's modeler and a field representative.
- Work the next areas in field order, not the area with the most clashes.
- Decide in the room; record decisions in the model with the date and who decided.
- Escalate design questions as RFIs with a model snapshot and a proposed solution.

---

## 7. Shafts, ceilings and the hard spaces

The trouble concentrates in: corridors with all systems running together, mechanical and electrical
rooms, risers and shafts (penetrations and fire-rated firestopping), ceiling spaces under deep beams,
transfer levels, and places where the architecture tightens ceilings for appearance. Coordinate these
first and with the most field input.

---

## 8. Where coordination goes wrong

- Trades modeling from different drawing revisions.
- Structure in the model does not match the steel or concrete as built.
- Coordination started late, so the field catches up and installs ahead of sign-off.
- Clash counts reported instead of areas signed off.
- Design changes after release to fabrication with no controlled process.
- Firestopping and access space never modeled, so "coordinated" areas fail inspection.

---

## 9. Tools

Navisworks, Revizto, Autodesk Construction Cloud, Solibri and open IFC tools run clash detection and issue
tracking; laser scans of existing conditions anchor renovation work. See `digital-toolkit.md` for the
wider BIM and ISO 19650 context and `document-intelligence.md` for checking which disciplines exist
before modeling.

---

## 10. Universal vs local

The process is universal. Local: electrical working-space rules (NEC in the US), plumbing code slopes and
cleanouts, fire-protection standards as adopted, union jurisdiction over who installs hangers and
sleeves, and the owner's maintenance standards for access.
