# 30 Sheet release and proof

Checklist for each sheet, not a generic model-level PASS:
- page index/title/revision/number/logo/address and issue status; no conflicting dates, stale project-specific notes or omitted required sheets; approvals identified separately.
- physical paper size/orientation, correct plot scale and CTB/STB, no unintended crop/offset; title block/notes inside printable area, white margins checked.
- intended model area visible, no blank views, overlapping duplicate viewports, leaked neighboring graphics, misaligned inset, incorrect north/twist or viewport scale; locks and freeze states read back.
- annotations, dimensions, tags, arrows, markers, title text, hatches, lineweights, legibility on actual rendered paper. Check true geometry and dimension values with control measurements, actual associated references and no fake text override. Verify duplicate dimension labels and stray lines/invalid wall borders.
- every adjusted window/door/room/site line impacts specific plans, elevations, sections, schedules, model and takeoff; reconcile each using corresponding views (not a cosmetic tag change). Scale and datum consistent.
- Plot each expected sheet using native plot where intended, inspect all pages visually and count, extract page dimensions and targeted title text where possible; compare expected and actual. PDFs with wrong page or missing logo not accepted. If fallback rendering uses approximation, label clearly and do not claim native proof.
- record per sheet PASS (tested criteria), FAIL (measured issue), HOLD (uncertain/needed approval), N/A (reason). Issue review vs authority-approved/construction release separately. No external sharing without explicit request. Archive exact previous issue.

### Tested printer-margin pitfall
The synthetic demonstration's first native A3 output clipped the heading even though its viewport scale and page bounds were valid. Core Console reported a 410 x 263 mm effective plot area on 420 x 297 mm media. The sample was redesigned within those measured printable margins; this is an example for that particular PC3 configuration, not a universal printer margin. Measure the actual target device's effective plot area and inspect the PDF.
