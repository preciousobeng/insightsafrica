# InsightsAfrica

[![Licence: MIT code](https://img.shields.io/badge/code-MIT-lightgrey.svg)](https://opensource.org/licenses/MIT)

**Satellite observations for environmental monitoring in six African countries.**

Explore rainfall, vegetation change, crop condition and urban surface heat at [insightsafrica.org](https://insightsafrica.org).

![Four Ghana module panels showing monthly rainfall, vegetation change at a monitored mining site, crop NDVI and urban land surface temperature.](docs/img/modules.png)

The panels above were captured on 1 December 2026, with display punctuation normalized. Each module has its own observation dates; the website shows these alongside the results.

## Explore the platform

| Country | Open its hub |
|---|---|
| Ghana | [Ghana hub](https://insightsafrica.org/ghana/hub.html) |
| Nigeria | [Nigeria hub](https://insightsafrica.org/nigeria/hub.html) |
| Senegal | [Senegal hub](https://insightsafrica.org/senegal/hub.html) |
| Côte d'Ivoire | [Côte d'Ivoire hub](https://insightsafrica.org/ivorycoast/hub.html) |
| Cabo Verde | [Cabo Verde hub](https://insightsafrica.org/capeverde/hub.html) |
| South Africa | [South Africa hub](https://insightsafrica.org/southafrica/hub.html) |

Coverage and observation dates vary by module and location.

| Module | What you can explore | How to interpret it |
|---|---|---|
| **FloodWatch** | Monthly CHIRPS rainfall, historical anomalies, SPI and ranks, with an archive beginning in January 1981 and 1991–2020 normals. | Rainfall provides context for wet and dry conditions. Flood extent and depth require additional evidence. |
| **MineWatch** | Sentinel-2 vegetation and water indices, and changes around selected monitoring sites. | Changes can support investigation. Imagery alone does not establish their cause or a site's legal status. |
| **CropWatch** | MODIS vegetation condition and its seasonal development. | NDVI is a vegetation indicator; interpretation depends on land cover and season. |
| **HeatWatch** | Landsat-derived urban land surface temperature. | Surface temperature differs from air temperature and personal heat exposure. |

## How it works

```mermaid
flowchart TD
    C[CHIRPS rainfall] --> P[Python processing and refresh jobs]
    S[Sentinel-2 imagery] --> P
    M[MODIS vegetation] --> P
    L[Landsat 9 thermal imagery] --> P
    P --> A[Processed layers and historical archive]
    A --> F[FastAPI]
    F --> CF[Cloudflare Tunnel and CDN]
    CF --> W[Interactive website]
    CF --> API[Data API]
```

Python handles raster processing and regional summaries. The website uses Leaflet and JavaScript; Supabase supports accounts and API keys.

## Data and access

| Source | Native resolution | Used for |
|---|---|---|
| [CHIRPS v2](https://www.chc.ucsb.edu/data/chirps) | 0.05 degrees | Monthly rainfall |
| Sentinel-2 MSI | 10 m for the bands used here | Vegetation and water indices |
| MODIS MOD13Q1 | 250 m | Vegetation composites |
| Landsat 9 TIRS | 100 m thermal, distributed on a 30 m grid | Land surface temperature |

The latest Ghana rainfall month observed during this README review was October 2026. Check the [live rainfall month index](https://insightsafrica.org/api/ghana/flood/anomaly) for current availability. Register through the platform for an API key; the free tier allows 500 requests per day. Historical download access depends on authentication and endpoint limits.

CHIRPS v2 production ends after the December 2026 release, according to the [Climate Hazards Center](https://www.chc.ucsb.edu/data/chirps). Migration to v3 is planned.

## Reproduce the README visuals

The panel gallery deliberately excludes map geometry. Its capture script and review notes are in [scripts/readme](scripts/readme/) and [docs/README_VISUALS_REVIEW.md](docs/README_VISUALS_REVIEW.md).

With Node.js, Playwright and Google Chrome installed, run from the repository root:

```sh
node scripts/readme/capture.cjs
```

Install Playwright in your development environment first. Set `README_BROWSER=msedge` to use Microsoft Edge instead. The script visits public pages without signing in and writes the gallery plus capture metadata to `docs/img/`.

## Licence and contact

The code is licensed under [MIT](https://opensource.org/licenses/MIT). Dataset and imagery terms apply separately. Credit CHIRPS to the Climate Hazards Center and follow each provider's attribution requirements.

Administrative boundaries may include GADM data. Its [licence](https://gadm.org/license.html) restricts redistribution and commercial use; check those terms before reusing boundaries or deploying with them. The code licence grants no rights to third-party datasets.

Research, data access and partnership enquiries: **info@insightsafrica.org**.
