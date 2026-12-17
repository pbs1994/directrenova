"""Contours des départements d'Île-de-France en chemins SVG.
Source : france-geojson (départements, version simplifiée, licence ouverte).
Usage : python3 tools/tools_map.py departements-version-simplifiee.geojson > data/idf.json"""
import json, math, sys
CODES = ["75", "77", "78", "91", "92", "93", "94", "95"]
d = json.load(open(sys.argv[1]))
feats = {f["properties"]["code"]: f for f in d["features"] if f["properties"]["code"] in CODES}
lat0 = 48.75
kx = math.cos(math.radians(lat0))
def proj(lon, lat): return lon * kx, -lat
rings = {}
for c, f in feats.items():
    g = f["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    rings[c] = [[proj(*p) for p in poly[0]] for poly in polys]
xs = [x for r in rings.values() for poly in r for x, _ in poly]
ys = [y for r in rings.values() for poly in r for _, y in poly]
x0, y0 = min(xs), min(ys)
W = 1000
s = W / (max(xs) - x0)
H = round((max(ys) - y0) * s)
out = {"w": W, "h": H, "paths": {}, "labels": {}}
for c, r in rings.items():
    parts = []
    for poly in r:
        pts = [((x - x0) * s, (y - y0) * s) for x, y in poly]
        parts.append("M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z")
    out["paths"][c] = "".join(parts)
def to_xy(lon, lat):
    x, y = proj(lon, lat); return round((x - x0) * s, 1), round((y - y0) * s, 1)
out["cesson"] = to_xy(2.6036, 48.5633)
out["paris"] = to_xy(2.3488, 48.8534)
print(json.dumps(out))
