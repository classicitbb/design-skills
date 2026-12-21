---
name: cad-hatching
description: Design, create and audit CAD hatch and material pattern presentation for architectural plans, sections, site surfaces and grading with closed boundaries, hole detection, association, density/scale, legend and plot contrast.
---

# CAD hatch presentation and creation

- Locate project hatch standard, sheet scale and actual boundary geometry. Read [pattern, scale and QA](references/patterns.md), then [native editing and association](references/association.md) for creating/changing hatches. Use full-size model coordinates; use pattern only to convey material/zone, not substitute for construction geometry.
- Distinguish true material depiction, diagrammatic code and cut/fill/elevation bands. Use consistent legend labels, pattern scale/origin/angle, lineweights and mono print contrast, and preserve openings/voids. Assign hatch to intended layer and draw behind outlines/annotations; do not hatch across empty space, doors or windows.
- Check closed, planar, non-self-intersecting boundary and inner islands. For an edit, identify source boundary and hatch owner/handle, preserve associations and other entities, rebuild only affected hatches with validated loops if association cannot update. Keep native AutoCAD geometry and source project approvals; no blanket floodfill or deleting all hatches.
- [scripts/hatch_audit.py](scripts/hatch_audit.py) gives a read-only DXF inventory of hatch paths, association handles and references, scale, type and layer, with limited straight-polyline geometry checks; open/unsupported/self-intersecting or missing-reference issues flagged. It does not compute areas for arbitrary arcs, prove live native associativity or render.
- Examine actual plotted sheet for density, openings, pattern origin/continuity, clipped lines, transparency, legend contrast and unintended overlapping fill. Reconcile plan/sections/material schedule and report PASS/FAIL/HOLD with evidence.
