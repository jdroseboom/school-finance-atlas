"""usage: python3 -I make-map.py folder-with-the-shapefile out.json
Statistics Sweden's county shapefile (SWEREF 99 TM, CC0) to GeoJSON, coordinates kept in meters, rounded to 100 m."""
import glob, json, struct, sys
src = sys.argv[1]
d = open(glob.glob(src + '/*.dbf')[0], 'rb').read()
n, hlen, rlen = struct.unpack('<IHH', d[4:12])
fields, p = [], 32
while d[p] != 13:
    fields.append((d[p:p+11].split(b'\0')[0].decode(), d[p+16])); p += 32
rows = []
for i in range(n):
    o, r = hlen + i * rlen + 1, {}
    for name, size in fields:
        r[name] = d[o:o+size]; o += size
    rows.append(r)
s, feats, o = open(glob.glob(src + '/*.shp')[0], 'rb').read(), [], 100
for r in rows:
    size = struct.unpack('>i', s[o+4:o+8])[0] * 2; b = s[o+8:o+8+size]; o += 8 + size
    kind, parts, pts = struct.unpack('<i', b[:4])[0], *struct.unpack('<2i', b[36:44])
    assert kind == 5, kind
    starts = [*struct.unpack(f'<{parts}i', b[44:44+4*parts]), pts]
    xy = struct.unpack(f'<{2*pts}d', b[44+4*parts:44+4*parts+16*pts])
    rings = []
    for a, z in zip(starts, starts[1:]):
        ring = []
        for x, y in zip(xy[2*a:2*z:2], xy[2*a+1:2*z:2]):
            q = [round(x, -2), round(y, -2)]; q = [int(q[0]), int(q[1])]
            if not ring or ring[-1] != q: ring.append(q)
        if len(ring) > 3: rings.append([ring])
    def text(v):
        try: return v.decode('utf-8').strip()
        except UnicodeDecodeError: return v.decode('latin-1').strip()
    vals = {k: text(v) for k, v in r.items()}
    name = next(v for k, v in vals.items() if 'namn' in k.lower())
    feats.append({'type': 'Feature', 'properties': {'name': name}, 'geometry': {'type': 'MultiPolygon', 'coordinates': rings}})
assert len(feats) == 21, len(feats)
json.dump({'type': 'FeatureCollection', 'features': feats}, open(sys.argv[2], 'w'), ensure_ascii=False, separators=(',', ':'))
print([f['properties']['name'] for f in feats])
