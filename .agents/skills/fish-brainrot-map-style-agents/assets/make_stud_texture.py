"""Tileable neutral stud texture with visible per-stud tonal variation (multiplied by Part.Color in Roblox)."""
import random
import sys
from PIL import Image

N, CELL = 8, 64  # 8x8 cells over StudsPerTile 16 -> one cell per 2 studs
rng = random.Random(20261010)
raw = [[rng.random() for _ in range(N)] for _ in range(N)]
# light torus blur so tones form soft patches, like the reference sand/cliff patchwork
val = [[(2 * raw[y][x] + raw[(y + 1) % N][x] + raw[y][(x + 1) % N] + raw[y - 1][x] + raw[y][x - 1]) / 6 for x in range(N)] for y in range(N)]
lo, hi = min(map(min, val)), max(map(max, val))
img = Image.new("L", (N * CELL, N * CELL))
px = img.load()
S0, S1, BEV = 18, 46, 3  # stud square inside the cell, bevel width
for cy in range(N):
    for cx in range(N):
        base = 206 + 44 * (val[cy][cx] - lo) / (hi - lo) + rng.uniform(-4, 4)
        for y in range(CELL):
            for x in range(CELL):
                v = base
                if S0 <= x < S1 and S0 <= y < S1:
                    v = base + 6
                    if x < S0 + BEV or y < S0 + BEV:
                        v = base + 14
                    elif x >= S1 - BEV or y >= S1 - BEV:
                        v = base - 12
                px[cx * CELL + x, cy * CELL + y] = max(0, min(255, round(v)))
out = sys.argv[1]
img.convert("RGB").save(out)
print(out, "range", lo, hi)
