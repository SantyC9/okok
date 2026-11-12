"""Greedy-merge the Blender voxel trees into boxes and emit a Luau data module for Roblox."""
import json
import random
import sys

src, dst = sys.argv[1], sys.argv[2]
data = json.load(open(src))
out = ["-- Generated from VoxelTrees.blend via to_luau.py (2026-10-10). Roblox studs, Y up.", "return {"]
for name, t in data.items():
    leaves = t["leaves"]
    v = leaves[0]["s"]
    c0 = [min(l["c"][i] for l in leaves) for i in range(3)]
    cells = {}
    for l in leaves:
        k = tuple(round((l["c"][i] - c0[i]) / v) for i in range(3))
        cells[k] = l["col"]
    filled = set(cells)
    used = set()
    boxes = []
    for k in sorted(filled, key=lambda k: (k[1], k[2], k[0])):
        if k in used:
            continue
        x, y, z = k
        x1 = x
        while (x1 + 1, y, z) in filled and (x1 + 1, y, z) not in used and x1 - x < 5:
            x1 += 1
        z1 = z
        while z1 - z < 5 and all((xx, y, z1 + 1) in filled and (xx, y, z1 + 1) not in used for xx in range(x, x1 + 1)):
            z1 += 1
        for xx in range(x, x1 + 1):
            for zz in range(z, z1 + 1):
                used.add((xx, y, zz))
        cols = [cells[(xx, y, zz)] for xx in range(x, x1 + 1) for zz in range(z, z1 + 1)]
        col = random.Random(hash((x, y, z)) & 0xFFFF).choice(cols)
        cx = c0[0] + (x + x1) / 2 * v
        cz = c0[2] + (z + z1) / 2 * v
        cy = c0[1] + y * v
        boxes.append((cx, cy, cz, (x1 - x + 1) * v, v, (z1 - z + 1) * v, *col))
    out.append(f"\t{name} = {{")
    out.append("\t\ttrunk = {")
    for s in t["trunk"]:
        out.append("\t\t\t{%s}," % ",".join(f"{n:g}" for n in (*s["c"], *s["t"], s["w"], s["h"], *s["col"])))
    out.append("\t\t},")
    out.append("\t\tboxes = {")
    for b in boxes:
        out.append("\t\t\t{%s}," % ",".join(f"{round(n, 3):g}" for n in b))
    out.append("\t\t},")
    out.append("\t},")
    print(name, "voxels", len(leaves), "boxes", len(boxes), "trunk", len(t["trunk"]))
out.append("}")
open(dst, "w").write("\n".join(out) + "\n")
