# README visual generation

Run from the repository root with Node.js, the Playwright package and Google Chrome installed:

```sh
node scripts/readme/capture.cjs
```

Set `README_BROWSER=msedge` to use Microsoft Edge instead. The script captures public Ghana module panels at 1280 by 800 without signing in. It preserves the app labels and excludes the maps. The gallery uses panel heights fitted to their content and is saved to `docs/img/modules.png`, with capture metadata alongside it. Inspect the result before committing: live layouts and observation dates can change.

See [the review note](../../docs/README_VISUALS_REVIEW.md) for outstanding chart and imagery checks.

To rebuild the rainfall comparison, install NumPy and rasterio, then run `python scripts/readme/weighting_check.py /path/to/raster-copy scripts/readme/weighting_check.json`. The raster copy needs `<country>/tifs/*.tif`; regional comparison JSON files are read from `~/projects/insightsafrica/data/archive/<country>/stats/`.
Run `python scripts/readme/stripes.py` from the repository root to rebuild `docs/img/rainfall_stripes.svg` from the supplied checked series. The raw raster computation has been run by Claude; the included SHA-256 manifest records its inputs.

Before handoff, decode text strictly as UTF-8 and check for encoding artefacts, including U+00C3, U+00C2 and U+FFFD, as well as punctuation and local links. Preserve proper country names and numerical ranges.

Run `python scripts/readme/coverage_map.py` to rebuild `docs/img/coverage_map.svg`. It reads `ne_africa.geojson` (Natural Earth 1:110m Admin 0 v5.1.1, public domain; see `ne_africa.provenance.json`). Natural Earth shows de facto borders and omits Cabo Verde at this scale, so Cabo Verde is drawn as a marker.
