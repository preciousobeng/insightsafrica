"""README hero: Africa from Natural Earth 1:110m (public domain), the six covered countries highlighted.
Cabo Verde is absent at 110m, so it is drawn as a marker at its centre."""
import json
from pathlib import Path

HERE = Path(__file__).parent
GEO = json.loads((HERE / "ne_africa.geojson").read_text(encoding="utf-8"))
COVERED = {"GHA": "Ghana", "NGA": "Nigeria", "SEN": "Senegal", "CIV": "Côte d'Ivoire", "ZAF": "South Africa"}
CPV = (-23.9, 15.9)  # lon, lat
LON0, LON1, LAT0, LAT1 = -38, 54, -37, 39
W, H, PAD = 900, 860, 30
S = min((W - 2 * PAD) / (LON1 - LON0), (H - 2 * PAD - 60) / (LAT1 - LAT0))


def xy(lon, lat):
    return PAD + (lon - LON0) * S, PAD + 40 + (LAT1 - lat) * S


def path(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    out = []
    for poly in polys:
        for ring in poly:
            pts = [xy(*p) for p in ring]
            out.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    return "".join(out)


def centroid(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    ring = max((p[0] for p in polys), key=len)
    return sum(p[0] for p in ring) / len(ring), sum(p[1] for p in ring) / len(ring)


base, hit, labels = [], [], []
LABEL_AT = {"SEN": (-20.0, 22.5, "end"), "GHA": (-3.5, -1.0, "end"), "CIV": (-14.0, 2.5, "end"),
            "NGA": (14.5, 14.0, "start"), "ZAF": (32.0, -34.0, "start")}
for f in GEO["features"]:
    iso = f["properties"]["iso_a3"]
    d = path(f["geometry"])
    if iso in COVERED:
        hit.append(f'<path d="{d}" fill="#0f6b5f" stroke="#fbfaf6" stroke-width="1.2"/>')
        cx, cy = xy(*centroid(f["geometry"]))
        lx, ly, anchor = LABEL_AT[iso]
        tx, ty = xy(lx, ly)
        labels.append(f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{tx:.1f}" y2="{ty - 5:.1f}" stroke="#5b6b70" stroke-width="1"/>'
                      f'<text x="{tx + (-4 if anchor == "end" else 4):.1f}" y="{ty:.1f}" text-anchor="{anchor}" font-size="19" font-weight="600" fill="#1b2a2f">{COVERED[iso]}</text>')
    else:
        base.append(f'<path d="{d}" fill="#e4e1d8" stroke="#fbfaf6" stroke-width="0.8"/>')
found = {f["properties"]["iso_a3"] for f in GEO["features"]} & set(COVERED)
assert found == set(COVERED), set(COVERED) - found
cx, cy = xy(*CPV)
tx, ty = xy(-23.9, 11.8)
labels.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="7" fill="#0f6b5f" stroke="#fbfaf6" stroke-width="1.5"/>'
              f'<text x="{tx:.1f}" y="{ty + 12:.1f}" text-anchor="middle" font-size="19" font-weight="600" fill="#1b2a2f">Cabo Verde</text>')
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif">
<rect width="{W}" height="{H}" fill="#fbfaf6"/>
<text x="{PAD}" y="42" font-size="26" font-weight="700" fill="#1b2a2f">Six countries, monitored from orbit</text>
<text x="{PAD}" y="68" font-size="16" fill="#5b6b70">Monthly rainfall since January 1981 for all six, with vegetation, crop and urban heat layers where available</text>
{"".join(base)}{"".join(hit)}{"".join(labels)}
<text x="{PAD}" y="{H - 16}" font-size="13" fill="#8a989c">InsightsAfrica · boundaries: Natural Earth 1:110m (public domain), which shows de facto borders · Cabo Verde drawn as a marker</text>
</svg>'''
(HERE.resolve().parents[1] / "docs/img/coverage_map.svg").write_text(svg, encoding="utf-8")
print("ok", len(base), "context countries")
