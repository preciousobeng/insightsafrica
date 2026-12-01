"""Compare two country rainfall aggregations, 1981-2025:
A = unweighted mean of first-level region means (the stripes prototype)
B = cell-area-weighted mean of every valid cell in the clipped CHIRPS raster (cos(latitude) weights)."""
import hashlib, json, re, statistics, sys
from pathlib import Path
import numpy as np, rasterio

TIFS, STATS = Path(sys.argv[1]), Path.home() / "projects/insightsafrica/data/archive"
OUT = Path(sys.argv[2])
Y0, Y1 = 1981, 2025
res = {}


def ranks(v):
    o = np.argsort(np.argsort(v)); return o.astype(float)


for c in ["ghana", "nigeria", "senegal", "ivorycoast", "capeverde", "southafrica"]:
    month_b, ref, cells, prints = {}, None, set(), {}
    for f in sorted((TIFS / c / "tifs").glob("*.tif")):
        y, m = map(int, re.search(r"(\d{4})\.(\d{2})_", f.name).groups())
        if not Y0 <= y <= Y1:
            continue
        assert (y, m) not in month_b, (c, y, m, "duplicate month file")
        with rasterio.open(f) as r:
            t = r.transform
            assert t.b == 0 and t.d == 0, (f.name, "rotated grid")
            assert r.crs and r.crs.is_geographic, (f.name, "not a geographic CRS")
            a = r.read(1, masked=True).astype("float64")
            grid = (r.width, r.height, tuple(t)[:6], r.crs.to_string())
        a = np.ma.masked_invalid(a)
        a = np.ma.masked_where(a < 0, a)
        mask = np.ma.getmaskarray(a)
        if ref is None:
            ref = (grid, mask.copy())
            lat = t.f + (np.arange(r.height) + 0.5) * t.e
            w = np.repeat(np.cos(np.radians(lat))[:, None], r.width, axis=1)
            crs = r.crs
        assert grid == ref[0], (f.name, "grid differs from first month", grid, ref[0])
        assert np.array_equal(mask, ref[1]), (f.name, "valid-cell mask differs", int((mask != ref[1]).sum()), "cells")
        cells.add(int((~mask).sum()))
        prints[f.name] = hashlib.sha256(f.read_bytes()).hexdigest()
        month_b[(y, m)] = float((a * w).sum() / np.ma.masked_array(w, mask).sum())
    assert len(month_b) == (Y1 - Y0 + 1) * 12, (c, len(month_b), "months")
    month_a = {}
    for f in (STATS / c / "stats").glob("*.json"):
        d = json.loads(f.read_text())
        if Y0 <= d["year"] <= Y1:
            z = d["zonal_stats"]; regs = next(z[k] for k in ("regions", "states", "provinces", "islands") if k in z)
            month_a[(d["year"], d["month"])] = statistics.mean(v["mean"] for v in regs.values() if v.get("mean") is not None)
    yrs = list(range(Y0, Y1 + 1))
    out = {}
    for name, mm in (("A", month_a), ("B", month_b)):
        assert all(len({m for (yy, m) in mm if yy == y}) == 12 for y in yrs), (c, name, "missing months")
        ann = np.array([sum(mm[(y, m)] for m in range(1, 13)) for y in yrs])
        base = ann[10:40].mean(); assert base > 0
        out[name] = (ann - base) / base * 100
    diff = np.abs(out["A"] - out["B"])
    rho = np.corrcoef(ranks(out["A"]), ranks(out["B"]))[0, 1]
    flips = [y for y, a, b in zip(yrs, out["A"], out["B"]) if np.sign(a) != np.sign(b)]
    res[c] = {"max_abs_diff_pp": round(float(diff.max()), 1), "mean_abs_diff_pp": round(float(diff.mean()), 1),
              "spearman": round(float(rho), 3), "sign_flips": [(y, round(float(a), 1), round(float(b), 1)) for y, a, b in zip(yrs, out["A"], out["B"]) if y in flips],
              "valid_cells": min(cells), "grid": {"width": ref[0][0], "height": ref[0][1], "transform": ref[0][2], "crs": ref[0][3]},
              "mask_identical_all_months": True, "raster_sha256": prints,
              "B_anomaly_pct": [round(float(v), 2) for v in out["B"]]}
    print(f"{c:12s} max|diff| {diff.max():5.1f}pp  mean {diff.mean():4.1f}pp  spearman {rho:.3f}  sign flips {len(flips)} {res[c]['sign_flips']}  cells {min(cells)} identical mask+grid over {len(month_b)} months")
OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
