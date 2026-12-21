# Interior, kitchen, furnishing and landscape design skills
Four independent, metric-first agent skills for design development, CAD coordination, room-by-room QA, cabinetry and shop-drawing preparation. They are drafting aids, not engineering certification or permission to construct.

- [interior-design](skills/interior-design/SKILL.md): spatial planning, room function, aesthetics, bathrooms, bedrooms, lighting, furniture, schedules, field verification.
- [kitchen-design](skills/kitchen-design/SKILL.md): workflow, appliances, cabinet modules, hardware, clearances, services, fabrication and handover.
- [cad-furnishing-library](skills/cad-furnishing-library/SKILL.md): 51 original nominal furniture, appliance and fixture objects with 153 plan/front/side DXF definitions and a searchable metric catalog.
- [landscape-design-library](skills/landscape-design-library/SKILL.md): 38 original planting, outdoor furniture, paving, drainage, irrigation, lighting and utility symbols in a second DXF, with tropical landscape and site coordination guidance.
- [Source register](SOURCES.md): primary sources, applicability, and verification notes.
- [Research decision](RESEARCH.md): why original skills were created instead of installing a rendering-oriented package.

Install by copying each complete directory under `skills/` to your agent's local skills directory (Codex typically `~/.codex/skills/`). Restart or start a new task. For Codex, use the skill installer with this repository's paths `skills/interior-design`, `skills/kitchen-design`, `skills/cad-furnishing-library`, and `skills/landscape-design-library`.

No paid services, external APIs, credentials, project data or third-party executable code required. The illustrative examples are synthetic. All measurements are in millimetres unless noted. Local codes and manufacturer documentation control; use regional guidance only where appropriate. Do not use the repository to publish client information.

Version 0.2.0 | Original CAD libraries, 89 asset records and 191 named block definitions.

## CAD libraries
- [Furniture gallery DXF](skills/cad-furnishing-library/assets/furnishing-library.dxf) and [catalog](skills/cad-furnishing-library/assets/catalog.json)
- [Landscape gallery DXF](skills/landscape-design-library/assets/landscape-library.dxf) and [catalog](skills/landscape-design-library/assets/catalog.json)
These are full-scale millimetre sample galleries with reusable block definitions. Import the required named definition rather than inserting the entire gallery. Furniture plan/front/side variants use suffixes _P, _F and _S; landscape has plan symbols only. All sizes are nominal review placeholders; actual products and site/plant specifications govern. Generator needs local Python and ezdxf, e.g. `python skills/cad-furnishing-library/scripts/build_library.py --asset FURN_BED_QUEEN --output queen-review.dxf`. Original assets MIT; external libraries referenced in sourcing guidance, none redistributed. No paid API required.
