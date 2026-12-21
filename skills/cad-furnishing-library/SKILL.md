---
name: cad-furnishing-library
description: Create, select, import, organize and audit scale-correct CAD furnishing blocks and corresponding elevations for residential or light commercial layouts, with known footprints, clearances, asset licenses and revision metadata. Use for furniture, sanitary fixtures, kitchen and office assets, and drawing-library management.
---

# CAD furnishing library

1. Determine intended view, actual drawing units, scale and latest source. Work in an isolated review or authorized draft and preserve originals. Use the generic metric catalog [assets/catalog.json](assets/catalog.json) and ready-made [assets/furnishing-library.dxf](assets/furnishing-library.dxf), or select a real product with manufacturer verified dimensions. All supplied original items are concept placeholders, not certified product dimensions.
2. Read [CAD block conventions and import QA](references/cad-workflow.md) and [furniture arrangement and clearance](references/planning.md). For cabinetry and kitchens use kitchen-design; for full room function use interior-design. Do not replace native project assets indiscriminately.
3. Use [asset sourcing and provenance](references/sourcing.md) for permission checks. Prefer original symbols or demonstrably permitted CC0 assets; keep attribution and source URLs for externally licensed items. Do not aggregate restricted 3D Warehouse components into a redistributable library, or assume free download implies public redistribution.
4. Use named plan, front and side blocks, at physical units. Attach plan insertion to the physical center of the back edge, and document orientation. Furniture blocks are not viewport annotations. Insert or import selected named definitions (not the entire sample gallery).
5. Check actual closed footprint, occupied/user envelope, swing/drawer/door clearances, maintenance approach, window/door access, circulation and safety. Model actual product where specified. Never shrink furniture simply to pass a room dimension. Coordinate any moved windows/fixtures/cabinetry across views and schedules.
6. Retain unique asset IDs, version and local manifest with source, license, actual measured bounds, dimensional confidence and provenance. Only update project block instances when authorized and compare prior footprint before mass replacement.
7. To regenerate or export individual blocks, see [scripts/build_library.py](scripts/build_library.py): dependency ezdxf, run on a designated empty output directory. No network services. Validate DXF readback before importing. Send a drawing proof plus a list of asset substitutions and unresolved sizes.
