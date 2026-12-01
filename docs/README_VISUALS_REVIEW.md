# README visuals review

Prepared 1 December 2026 on branch `docs/readme-visuals`, based on `c7a65e443103c36687aa5a6780e5b8bc06edf6a3`. This branch is for review. No deployment or main-branch push was performed.

## Completed

- Replaced the stale two-country description with six country hubs verified against the repository configuration.
- Replaced the 24-month rainfall claim with the archive start and baseline period. Avoided the brief's fixed 544-month count, which becomes stale and does not establish complete coverage.
- Added a Mermaid processing diagram and a four-panel gallery captured from the public Ghana pages at 1280 by 800. Only the sidebars are included, so no GADM polygons or basemap tiles appear. Display punctuation is normalized before capture to comply with the shared-writing rules; labels and numerical values are preserved.
- Updated API-key availability and the 500-request daily cap from the API implementation. Removed roadmap items already implemented or lacking a current commitment.
- Calibrated rainfall, vegetation and heat descriptions to the indicators actually measured.

The capture script requires the `playwright` Node package and an installed Chrome browser. It fails if a panel cannot be captured. Capture metadata is saved beside the gallery. Run it from the repository root. Screenshots record the application as observed, including its own indicator labels; they are not an independent validation of those indicators.

## Rainfall stripes: hold for a corrected aggregation

The supplied `stripes.py` averages the available first-level administrative means equally. This produces an equal-region index. It does not establish the country's area-average rainfall. Regional areas differ, and the available regions can change if values are missing. Recognising the 1983 drought does not validate the aggregation.

Use a direct country raster mean with cell-area weighting, or aggregate regional sums and valid cell areas from the same raster and masks. Polygon areas alone are an approximation when masks, missing cells or raster coverage differ. Preserve a fixed geography and require all 12 distinct months for annual values. Check baseline completeness and fail on a zero baseline. Record the aggregation in the caption.

For the comparison Claude requested, calculate both annual series and report their maximum absolute anomaly difference, annual ordering agreement and years whose anomaly sign changes. Also compare country seasonal normals before publishing that figure. The prototype uses a separate colour scale for each country, so a shared-looking colour cannot be interpreted as an equal anomaly across rows. Use a common numerical scale or label separate scales explicitly.

No quantitative weighting conclusion is possible from the provided prototype alone. The archive is not in the checkout, and its regional summaries lack the valid-area weights. The configured archive SSH host presented a changed host key, so that connection was stopped without altering known_hosts. A trusted current host or an exported archive with weights is needed to complete this check.

## MineWatch true-colour proposal

The processing script requests B03, B04 and B08. Existing outputs are NDVI, NDWI and change layers, so they cannot supply a true-colour pair, which also needs B02.

Proposed location: Prestea-Bogoso, Ghana, bounding box west -2.10, south 5.37, east -1.85, north 5.55. The public site metadata records comparison dates 31 March 2024 and 10 April 2026. These are candidate dates, subject to confirming scene IDs, cloud cover and comparable usable footprints. Retrieve matching B04/B03/B02 scenes, use the same stretch and extent, and include scene dates and `Contains modified Copernicus Sentinel data 2024` / `Contains modified Copernicus Sentinel data 2026` on the respective panels. Describe observed land-cover change without attributing illegality from imagery.

No substitute index image was labelled as true colour.

## Remaining collaboration

Claude owns the Natural Earth coverage hero and seasonal-normal figure. Neither was supplied in the current handoff. Insert them after source and aggregation checks; the README currently uses the completed module gallery as its lead visual. The optional freshness badge was deferred because there is no verified badge-writing job in this branch; the README links to the live month index instead.

The brief's blanket GADM statement needs nuance: its published-map exception does not grant general data redistribution rights. This branch follows the stricter requested rule of excluding GADM geometry from README images.

Writing check: the revised README contains no em dashes, no en dashes outside numerical ranges, and no X-not-Y contrast constructions.
