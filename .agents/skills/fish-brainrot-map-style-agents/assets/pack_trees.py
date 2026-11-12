"""Pack the Blender voxel trees into a compact string per tree (greedy boxes, 6 base64 chars each) for Roblox."""
import json
import sys

B64 = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
SHADES = [(226, 208, 6), (233, 215, 6), (240, 221, 6), (246, 227, 6), (251, 231, 6), (254, 234, 10), (255, 237, 15), (255, 240, 19)]

src, dst = sys.argv[1], sys.argv[2]
data = json.load(open(src))
lines = []
for name, t in data.items():
    leaves = t["leaves"]
    v = leaves[0]["s"]
    c0 = [min(l["c"][i] for l in leaves) for i in range(3)]
    cells = {}
    for l in leaves:
        k = tuple(round((l["c"][i] - c0[i]) / v) for i in range(3))
        cells[k] = l["col"]
    assert max(max(k) for k in cells) < 64
    used, out = set(), []
    for k in sorted(cells, key=lambda k: (k[1], k[2], k[0])):
        if k in used:
            continue
        x, y, z = k
        x1 = x
        while x1 - x < 5 and (x1 + 1, y, z) in cells and (x1 + 1, y, z) not in used:
            x1 += 1
        z1 = z
        while z1 - z < 5 and all((xx, y, z1 + 1) in cells and (xx, y, z1 + 1) not in used for xx in range(x, x1 + 1)):
            z1 += 1
        for xx in range(x, x1 + 1):
            for zz in range(z, z1 + 1):
                used.add((xx, y, zz))
        g = cells[k][1]
        shade = min(range(8), key=lambda i: abs(SHADES[i][1] - g))
        out.append(B64[x] + B64[y] + B64[z] + B64[x1 - x] + B64[z1 - z] + B64[shade])
    trunk = ";".join(",".join(f"{round(n, 2):g}" for n in (*s["c"], *s["t"], s["w"])) for s in t["trunk"])
    lines.append(f'\t{name} = {{v = {v}, o = Vector3.new({c0[0]:g}, {c0[1]:g}, {c0[2]:g}), trunk = "{trunk}", boxes = "{"".join(out)}"}},')
    print(name, len(out), "boxes")
open(dst, "w").write("-- Packed from VoxelTrees.blend by pack_trees.py (2026-10-10). Roblox studs, Y up.\nreturn {\n" + "\n".join(lines) + "\n}\n")
