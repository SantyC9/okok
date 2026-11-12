"""Pack voxel_trees_v2.json into a Luau module: greedy X/Z runs per colour, 6 base64 chars per box (x,y,z,dx,dz,colour)."""
import json
import sys

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
src, dst = sys.argv[1], sys.argv[2]
data = json.load(open(src))
palette = []
lines = []
for name, t in data.items():
    cells = {}
    for x, y, z, r, g, b in t["vox"]:
        col = (r, g, b) if r < 236 or b > 30 else [(236, 218, 6), (248, 230, 8), (255, 240, 22)][y % 3]  # leaves: shade per layer so runs merge
        if col not in palette:
            palette.append(col)
        cells[(x, y, z)] = palette.index(col)
    mn = [min(k[i] for k in cells) for i in range(3)]
    cells = {(k[0] - mn[0], k[1] - mn[1], k[2] - mn[2]): c for k, c in cells.items()}
    assert max(max(k) for k in cells) < 64
    used, out = set(), []
    for k in sorted(cells, key=lambda k: (k[1], k[2], k[0])):
        if k in used:
            continue
        x, y, z = k
        c = cells[k]
        ok = lambda q: q in cells and q not in used and cells[q] == c
        x1 = x
        while x1 - x < 63 and ok((x1 + 1, y, z)):
            x1 += 1
        z1 = z
        while z1 - z < 63 and all(ok((xx, y, z1 + 1)) for xx in range(x, x1 + 1)):
            z1 += 1
        for xx in range(x, x1 + 1):
            for zz in range(z, z1 + 1):
                used.add((xx, y, zz))
        out.append(B64[x] + B64[y] + B64[z] + B64[x1 - x] + B64[z1 - z] + B64[c])
    lines.append(f'\t{name} = {{min = {{{mn[0]}, {mn[1]}, {mn[2]}}}, boxes = "{"".join(out)}"}},')
    print(name, len(out))
pal = ", ".join(f"Color3.fromRGB({r}, {g}, {b})" for r, g, b in palette)
open(dst, "w").write(f"-- Packed from VoxelTrees.blend v2 by pack_v2.py. Voxel 0.85 studs, Y up, origin = trunk base (sunk 2.6 below ground).\nreturn {{\n\tv = 0.85,\n\tpalette = {{{pal}}},\n\ttrees = {{\n" + "\n".join("\t" + l for l in lines) + "\n\t},\n}\n")
