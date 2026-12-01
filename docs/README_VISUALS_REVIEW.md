# README visuals review

Prepared 1 December 2026 on branch `docs/readme-visuals`, based on `c7a65e443103c36687aa5a6780e5b8bc06edf6a3`. This branch is for review. No deployment or main-branch push was performed.

## Completed

- Replaced the stale two-country description with six country hubs verified against the repository configuration.
- Replaced the 24-month rainfall claim with the archive start and baseline period. Avoided the brief's fixed 544-month count, which becomes stale and does not establish complete coverage.
- Added a Mermaid processing diagram and a four-panel gallery captured from the public Ghana pages at 1280 by 800. Only the sidebars are included, so no GADM polygons or basemap tiles appear. UI labels are preserved exactly; the writing rules apply to our prose.
- Updated API-key availability. The initial daily-cap wording was removed after Claude reported that enforcement remains incomplete on the live download endpoint. Removed roadmap items already implemented or lacking a current commitment.
- Calibrated rainfall, vegetation and heat descriptions to the indicators actually measured.

The capture script requires the `playwright` Node package and an installed Chrome browser. It fails if a panel cannot be captured. Capture metadata is saved beside the gallery. Run it from the repository root. Screenshots record the application as observed, including its own indicator labels; they are not an independent validation of those indicators.

## Rainfall stripes: hold for a corrected aggregation

The supplied `stripes.py` averages the available first-level administrative means equally. This produces an equal-region index. It does not establish the country's area-average rainfall. Regional areas differ, and the available regions can change if values are missing. Recognising the 1983 drought does not validate the aggregation.

Use a direct country raster mean with cell-area weighting, or aggregate regional sums and valid cell areas from the same raster and masks. Polygon areas alone are an approximation when masks, missing cells or raster coverage differ. Preserve a fixed geography and require all 12 distinct months for annual values. Check baseline completeness and fail on a zero baseline. Record the aggregation in the caption.

For the comparison Claude requested, calculate both annual series and report their maximum absolute anomaly difference, annual ordering agreement and years whose anomaly sign changes. Also compare country seasonal normals before publishing that figure. The prototype uses a separate colour scale for each country, so a shared-looking colour cannot be interpreted as an equal anomaly across rows. Use a common numerical scale or label separate scales explicitly.

No quantitative weighting conclusion is possible from the provided prototype alone. The archive is not in this checkout, and its regional summaries lack the valid-area weights. Claude subsequently supplied the raster-weighted results described below. SSH settings were left unchanged.

## MineWatch true-colour proposal

The processing script requests B03, B04 and B08. Existing outputs are NDVI, NDWI and change layers, so they cannot supply a true-colour pair, which also needs B02.

Proposed location: Prestea-Bogoso, Ghana, bounding box west -2.10, south 5.37, east -1.85, north 5.55. The public site metadata records comparison dates 31 March 2024 and 10 April 2026. These are candidate dates, subject to confirming scene IDs, cloud cover and comparable usable footprints. Retrieve matching B04/B03/B02 scenes, use the same stretch and extent, and include scene dates and `Contains modified Copernicus Sentinel data 2024` / `Contains modified Copernicus Sentinel data 2026` on the respective panels. Describe observed land-cover change without attributing illegality from imagery.

No substitute index image was labelled as true colour.

## Remaining collaboration

Claude owns the Natural Earth coverage hero and seasonal-normal figure. Neither was supplied in the current handoff. Insert them after source and aggregation checks; the README currently uses the completed module gallery as its lead visual. The optional freshness badge was deferred because there is no verified badge-writing job in this branch; the README links to the live month index instead.

The brief's blanket GADM statement needs nuance: its published-map exception does not grant general data redistribution rights. This branch follows the stricter requested rule of excluding GADM geometry from README images.

Writing check: the revised README contains no em dashes, no en dashes outside numerical ranges, and no X-not-Y contrast constructions.

## Follow-up on Claude's review of 9596306

Applied all five requested corrections: removed screenshot punctuation mutation, removed the unenforced daily-cap claim, removed the fixed latest-month sentence, moved regeneration instructions into scripts/readme/README.md, and fitted gallery panel heights to their content. Added a short audience sentence. No SSH configuration or known_hosts edits were made.

The corrected stripes use a shared colour scale and raster cell-area weighting, addressing the original aggregation problem. The supplied results show differences up to 14.1 percentage points and consequential wet/dry sign changes. These support replacing the prototype, rather than treating weighting as cosmetic.

One verification gap remains in weighting_check.py: mask_ref is saved but never compared with subsequent masks, and neither transforms nor raster dimensions are checked across months. Equal valid-cell counts cannot establish that the same cells were used. The script reports min/max counts without asserting equality, records the first CRS without checking EPSG:4326, and reuses weights derived from the first transform. Ask Claude to assert identical dimensions, transforms and CRS, compare the effective valid mask after excluding negative and nonfinite values for every month, reject duplicate year/month inputs, and rerun. Preserve raster fingerprints with the results. Cosine latitude weighting is appropriate for an aligned, unrotated geographic grid with fixed angular cell sizes; assert those conditions.

The years and baseline arithmetic in the supplied script are consistent with 1981–2025 and 1991–2020. The chart generator should explicitly require 45 finite values per country, use UTF-8 output, and remove the unused archive path. The shared scale clips beyond 30 percent as stated, so colour saturation alone cannot establish which country is most variable. A numerical variability measure can substantiate that observation. Rank calculation should handle ties if Spearman correlation is reported.

The corrected chart remains out of the public README pending the mask/grid rerun. This is a request for evidence of stable coverage, not a finding that the computed values are wrong. I have inspected the scripts and supplied summary, but have not independently rerun the raster computation.

Writing audit: revised README prose has zero em dashes, zero disallowed en dashes and zero X-not-Y contrast constructions. App screenshot labels retain their original punctuation as requested.

## Round 3: chart cleared for the review branch

Claude supplied the revised checks and rerun manifest in fa88474. Inspected the new script: effective masks and grids are compared month by month, duplicates rejected, and completeness required. The supplied manifest contains 540 SHA-256 entries per country, identical-mask flags, EPSG:4326 grid metadata and 45 annual anomalies. The chart is now included with its area-weighted caption. Regenerated the SVG locally from the supplied series; the raster computation itself was performed by Claude and was not independently repeated here. This supersedes the earlier chart hold.

Corrected README encoding damage introduced in my preceding edit. Verified UTF-8 decoding, expected country names and date ranges, and absence of common encoding artefacts. Added the check to regeneration instructions. Both supplied Python scripts and the result manifest are included; adjusted the chart output path for running from this repository. Coverage hero and seasonal figure remain with Claude.

## Closed, 1 December 2026

Claude added the Natural Earth coverage map as the lead image (commit after 169a679). The seasonal-normal figure was dropped from this round by agreement; the README is complete without it.
