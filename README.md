# Design, CAD and site presentation skills
Seven independent, metric-first agent skills for design development, CAD coordination, room-by-room QA, cabinetry and shop-drawing preparation. They are drafting aids, not engineering certification or permission to construct.

- [interior-design](skills/interior-design/SKILL.md): spatial planning, room function, aesthetics, bathrooms, bedrooms, lighting, furniture, schedules, field verification.
- [kitchen-design](skills/kitchen-design/SKILL.md): workflow, appliances, cabinet modules, hardware, clearances, services, fabrication and handover.
- [cad-furnishing-library](skills/cad-furnishing-library/SKILL.md): 51 original nominal furniture, appliance and fixture objects with 153 plan/front/side DXF definitions and a searchable metric catalog.
- [landscape-design-library](skills/landscape-design-library/SKILL.md): 38 original planting, outdoor furniture, paving, drainage, irrigation, lighting and utility symbols in a second DXF, with tropical landscape and site coordination guidance.
- [cad-site-grading](skills/cad-site-grading/SKILL.md): grading presentation, EG/FG levels, contours and slope checks, drainage and separate cut/fill integration.
- [cad-hatching](skills/cad-hatching/SKILL.md): material/analysis hatch selection and scale, associative boundaries, holes and read-only path audit.
- [cad-layout-driving](skills/cad-layout-driving/SKILL.md): native sheet, viewport and plot-driving guidance; actual scale math, per-view layer control, read-only inventory and synthetic A3 demo.
- [Source register](SOURCES.md): primary sources, applicability, and verification notes.
- [Research decision](RESEARCH.md): why original skills were created instead of installing a rendering-oriented package.

Install by copying each complete directory under `skills/` to your agent's local skills directory (Codex typically `~/.codex/skills/`). Restart or start a new task. For Codex, use the skill installer with this repository's paths `skills/interior-design`, `skills/kitchen-design`, `skills/cad-furnishing-library`, `skills/landscape-design-library`, `skills/cad-site-grading`, `skills/cad-hatching`, and `skills/cad-layout-driving`.

No paid services, external APIs, credentials, project data or third-party executable code required. The illustrative examples are synthetic. All measurements are in millimetres unless noted. Local codes and manufacturer documentation control; use regional guidance only where appropriate. Do not use the repository to publish client information.

Version 0.3.0 | Original CAD libraries with 89 asset records and 191 named block definitions, plus site grading, hatching and sheet presentation skills.

## CAD libraries
- [Furniture gallery DXF](skills/cad-furnishing-library/assets/furnishing-library.dxf) and [catalog](skills/cad-furnishing-library/assets/catalog.json)
- [Landscape gallery DXF](skills/landscape-design-library/assets/landscape-library.dxf) and [catalog](skills/landscape-design-library/assets/catalog.json)
These are full-scale millimetre sample galleries with reusable block definitions. Import the required named definition rather than inserting the entire gallery. Furniture plan/front/side variants use suffixes _P, _F and _S; landscape has plan symbols only. All sizes are nominal review placeholders; actual products and site/plant specifications govern. Generator needs local Python and ezdxf, e.g. `python skills/cad-furnishing-library/scripts/build_library.py --asset FURN_BED_QUEEN --output queen-review.dxf`. Original assets MIT; external libraries referenced in sourcing guidance, none redistributed. No paid API required.

## Site grading and layout example
[Two-sheet synthetic grading/material DXF](skills/cad-layout-driving/assets/synthetic-grading-and-materials.dxf) is a modelspace and two A3 layouts at 1:100 using per-viewport frozen layers, spot levels and an associated hatch island. Entirely synthetic; no survey/authority approval or actual project. See the three skills' references for native drawing, setup and proof checks. Python and ezdxf locally are sufficient for the DXF readback scripts; they do not certify actual native printing or geometric associations. Run `python -m unittest discover -s tests` to validate the synthetic geometric and clearance examples.
Native verification: [two-page synthetic AutoCAD 2026 A3 plot proof](skills/cad-layout-driving/assets/synthetic-native-plot-proof.pdf). Both sheets were visually checked after correcting printer-margin clipping and hatch island style. The 5 m graphic bar measured 141.72 pt (49.995 mm) and 30 m plan edge about 850.56 pt (300.06 mm), consistent with 1:100. This proves this sample/plot configuration only, not construction approval or universal printer results.
