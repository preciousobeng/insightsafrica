"""Rainfall stripes: one stripe per year 1981-2025, coloured by annual rainfall vs the 1991-2020 mean.
Series come from weighting_check.py: cell-area-weighted mean of every valid cell in the clipped CHIRPS raster."""
import json, math
from pathlib import Path

NAMES = {"ghana": "Ghana", "nigeria": "Nigeria", "senegal": "Senegal", "ivorycoast": "Côte d'Ivoire",
         "capeverde": "Cabo Verde", "southafrica": "South Africa"}
Y0, Y1 = 1981, 2025
DRY, MID, WET = (140, 81, 10), (245, 245, 240), (1, 102, 94)


SERIES = json.loads((Path(__file__).parent / "weighting_check.json").read_text(encoding="utf-8"))
LIM = 30  # one shared scale for every row: +/-30% or beyond is full colour


def country_series(c):
    v = SERIES[c]["B_anomaly_pct"]
    assert len(v) == Y1 - Y0 + 1 and all(math.isfinite(x) for x in v), (c, "series must be 45 finite values")
    return dict(zip(range(Y0, Y1 + 1), v))


def colour(a, lim):
    t = max(-1, min(1, a / lim))
    end = WET if t > 0 else DRY
    t = abs(t)
    return "#%02x%02x%02x" % tuple(round(m + (e - m) * t) for m, e in zip(MID, end))


W, ROW, LAB, TOP = 1200, 46, 150, 70
sw = (W - LAB - 20) / (Y1 - Y0 + 1)
parts = []
for i, (c, name) in enumerate(NAMES.items()):
    an = country_series(c)
    lim = LIM
    y = TOP + i * (ROW + 8)
    parts.append(f'<text x="{LAB - 12}" y="{y + ROW / 2 + 6}" text-anchor="end" font-size="17" fill="#1b2a2f">{name}</text>')
    for yr in range(Y0, Y1 + 1):
        if yr in an:
            parts.append(f'<rect x="{LAB + (yr - Y0) * sw:.2f}" y="{y}" width="{sw + 0.6:.2f}" height="{ROW}" fill="{colour(an[yr], lim)}"/>')
    print(name, len(an), f"range {min(an.values()):+.1f}%..{max(an.values()):+.1f}%")
yb = TOP + len(NAMES) * (ROW + 8) + 4
for yr in (1981, 1991, 2001, 2011, 2021):
    parts.append(f'<text x="{LAB + (yr - Y0) * sw:.1f}" y="{yb + 14}" font-size="14" fill="#5b6b70">{yr}</text>')
H = yb + 60
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" font-family="Helvetica,Arial,sans-serif">
<rect width="{W}" height="{H}" fill="#fbfaf6"/>
<text x="{LAB}" y="34" font-size="22" font-weight="700" fill="#1b2a2f">Forty-five years of rainfall, one stripe per year</text>
<text x="{LAB}" y="56" font-size="15" fill="#5b6b70">Annual rainfall against each country's 1991–2020 mean · brown drier, teal wetter · CHIRPS v2.0, 1981–2025</text>
{"".join(parts)}
<text x="{LAB}" y="{H - 14}" font-size="13" fill="#8a989c">InsightsAfrica · one scale for all rows, full colour at ±30% or more · country means weighted by cell area</text>
</svg>'''
(Path(__file__).resolve().parents[2] / "docs/img/rainfall_stripes.svg").write_text(svg, encoding="utf-8")
