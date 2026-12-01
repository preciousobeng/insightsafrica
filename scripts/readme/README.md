# README visual generation

Run from the repository root with Node.js, the Playwright package and Google Chrome installed:

```sh
node scripts/readme/capture.cjs
```

Set `README_BROWSER=msedge` to use Microsoft Edge instead. The script captures public Ghana module panels at 1280 by 800 without signing in. It preserves the app labels and excludes the maps. The gallery uses panel heights fitted to their content and is saved to `docs/img/modules.png`, with capture metadata alongside it. Inspect the result before committing: live layouts and observation dates can change.

See [the review note](../../docs/README_VISUALS_REVIEW.md) for outstanding chart and imagery checks.
