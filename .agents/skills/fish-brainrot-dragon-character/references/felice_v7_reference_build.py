# blender -b --factory-startup --python felice.py -- <OUT>
# Felice volcanino plate rebuild: anatomy first (lofted trunk, head, beak), plates second (brick-offset overlapping rows that follow
# the body), blade-plate fins/tail, sharp small eyes. Reuses the v7 armature + clips; new mesh re-skinned (plates rigid per bone blend).
import bpy, sys, json, math, os, subprocess, numpy as np
from pathlib import Path
from mathutils import Vector, Matrix
OUT = Path(sys.argv[sys.argv.index('--') + 1]); [(OUT / d).mkdir(parents=True, exist_ok=True) for d in ('blend', 'fbx', 'glb', 'previews', 'previews/frames', 'textures', 'manifests')]
SRC = r'C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/brainrot_models/revisions/anatomy_v7_volume_surface/blend/Pesce Volante Felice volcanino (Felice volcanino).blend'
NAME = 'Pesce Volante Felice volcanino (Felice volcanino)'
FFMPEG = r'C:/Users/User/Downloads/ffmpeg-master-latest-win64-gpl/ffmpeg.exe'
bpy.ops.wm.open_mainfile(filepath=SRC)
old = next(o for o in bpy.data.objects if o.get('component_face_ranges')); rig = next(o for o in bpy.data.objects if o.type == 'ARMATURE'); root = old.parent
v7_tris = sum(len(p.vertices) - 2 for p in old.data.polygons)

# ====== v7: ONE lofted skin from hand-shaped cross-sections; head features are vertex edits of that skin, not attached boxes ======
PAL = {'dorsal': '2c3750', 'steel': '7f8ea6', 'purple': '9b5cf2', 'purple_d': '6b39c9', 'light': 'c6cfdb', 'belly': 'f1f3f7',
       'white': 'fbfaf5', 'iris': 'f2a51c', 'pupil': '15111a', 'socket': '1c2130', 'hi': 'ffffff', 'brow': '232c44', 'mouth': '170f1d', 'jaw': 'e9edf3',
       'cheek': 'b4bfcd', 'gill': '38445e', 'snout': 'a3b0c2'}
KEYS = list(PAL); hexf = lambda h: [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def shade(k, f): c = hexf(PAL[k]); return '%02x%02x%02x' % tuple(int(max(0, min(1, x * f)) * 255) for x in c)
def col(k, f=1.0):
    if f == 1.0: return k
    key = k + '@%.2f' % f
    if key not in PAL: PAL[key] = shade(k, f); KEYS.append(key)
    return key
V, F, FUV, W, COMP, PLATE_V = [], [], [], [], [], []
R_ = math.radians
CHAIN = [('Head', -4.48), ('Body', 3.42), ('RearBody', 8.36), ('TailBase', 13.56), ('Tail', 18.48)]
def chain(y):
    if y <= CHAIN[0][1]: return {'Head': 1.0}
    for (a, ya), (b, yb) in zip(CHAIN, CHAIN[1:]):
        if y <= yb: t = (y - ya) / (yb - ya); return {a: 1 - t, b: t}
    return {'Tail': 1.0}
def wget(wt, p): return wt(p.y) if callable(wt) else wt
def frame(u, w):
    u = Vector(u).normalized(); w = Vector(w); w = (w - u * w.dot(u)).normalized(); v = w.cross(u).normalized(); return u, v, u.cross(v)

def add_box(c, u, w, hu, hv, hw, k, weights, name, top_uv=True, taper=1.0, plate=False):   # small detail pieces only (eye parts, plates)
    u, v, w = frame(u, w); c = Vector(c); base = len(V)
    for i in (-1, 1):
        for j in (-1, 1):
            for kk in (-1, 1):
                t = taper if i > 0 else 1.0; p = c + u * (i * hu) + v * (j * hv * t) + w * (kk * hw * (t if taper < 1 else 1)); V.append(p); W.append(wget(weights, p))
    if plate: PLATE_V.extend(range(base, base + 8))
    idx = lambda i, j, kk: base + ((i > 0) * 4 + (j > 0) * 2 + (kk > 0))
    quads = [((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)), ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)),
             ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)), ((-1, -1, 1), (-1, 1, 1), (-1, 1, -1), (-1, -1, -1)),
             ((-1, 1, -1), (-1, 1, 1), (1, 1, 1), (1, 1, -1)), ((1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, -1, -1))]
    first = len(F)
    for n, q in enumerate(quads):
        F.append([idx(*p) for p in q]); FUV.append((k, (min(1, hu * 2 / 6.4), min(1, hv * 2 / 6.4)) if (n == 0 and top_uv) else None))
    COMP.append({'name': name, 'first_face': first, 'face_count': 6})

def loft(rings, colfn, wts, name, caps=(True, True)):   # rings: list of equal-length lists of Vectors; colfn(i, j, face_centre, ring_centre) -> swatch key
    K = len(rings[0]); base = len(V); first = len(F)
    for r in rings:
        for p in r: V.append(p); W.append(wget(wts, p))
    for i in range(len(rings) - 1):
        cen = sum(rings[i], Vector()) / K
        for j in range(K):
            a = base + i * K + j; b = base + i * K + (j + 1) % K; q = [a, b, b + K, a + K]
            fc = sum((V[x] for x in q), Vector()) / 4; nrm = (V[q[1]] - V[q[0]]).cross(V[q[3]] - V[q[0]]) + (V[q[2]] - V[q[1]]).cross(V[q[0]] - V[q[1]])
            if nrm.dot(fc - Vector((0, fc.y, cen.z))) < 0 or (abs(nrm.x) + abs(nrm.z) < 1e-9 and nrm.dot(fc - cen) < 0): q = q[::-1]
            Lj = (V[q[1]] - V[q[0]]).length; Li = (V[q[3]] - V[q[0]]).length
            F.append(q); FUV.append((colfn(i, j, fc, cen), (min(1, Li / 6.4), min(1, Lj / 6.4))))
    for e, (do, ri) in enumerate(((caps[0], 0), (caps[1], len(rings) - 1))):
        if not do: continue
        cv = len(V); cen = sum(rings[ri], Vector()) / K; V.append(cen); W.append(wget(wts, cen))
        for j in range(K):
            a = base + ri * K + j; b = base + ri * K + (j + 1) % K; tri = [cv, b, a] if ri == 0 else [cv, a, b]
            nrm = (V[tri[1]] - V[tri[0]]).cross(V[tri[2]] - V[tri[0]]); out = Vector((0, -1 if ri == 0 else 1, 0))
            if nrm.dot(out) < 0: tri = tri[::-1]
            F.append(tri); FUV.append((colfn(-1, j, V[cv], cen), None))
    COMP.append({'name': name, 'first_face': first, 'face_count': len(F) - first})
def seg_angle(fc, cen): return math.degrees(math.atan2(fc.x - cen.x, fc.z - cen.z))

# ---------------- shape model ----------------
P = .8; sp = lambda x: math.copysign(abs(x) ** P, x)
ST = [(-16.6, .55, .4, .45, -.75), (-15.8, 1.3, .95, 1.1, -.6), (-14.6, 2.3, 1.9, 1.9, -.4), (-13.2, 3.3, 3.1, 2.7, -.05), (-12.0, 4.0, 3.9, 3.35, .1), (-10.6, 4.6, 4.6, 3.9, .22),
      (-8.6, 5.1, 5.35, 4.45, .3), (-6.0, 5.4, 5.9, 4.9, .3), (-2.0, 5.8, 6.2, 5.3, .2), (3.0, 5.4, 5.8, 4.8, .1), (8.0, 4.2, 4.4, 3.7, 0), (12.0, 3.0, 3.1, 2.7, 0), (15.0, 2.2, 2.4, 2.0, 0), (17.6, 1.85, 2.0, 1.75, 0)]
def prof(y):
    if y <= ST[0][0]: return ST[0][1:]
    for a, b in zip(ST, ST[1:]):
        if y <= b[0]: t = (y - a[0]) / (b[0] - a[0]); t = t * t * (3 - 2 * t); return tuple(a[i] + (b[i] - a[i]) * t for i in range(1, 5))
    return ST[-1][1:]
G = lambda x, m, s: math.exp(-((x - m) / s) ** 2)
HEAD_BUMPS = [(-12.8, .95, 58, 13, .95), (-12.3, .75, 85, 9, -.8), (-11.0, 1.8, 122, 16, .85), (-13.4, 1.1, 106, 12, .45), (-9.9, 1.5, 150, 12, .5), (-14.2, 1.0, 38, 14, .3)]   # y0, sy, ang0, sang, outward amp
MOUTH_Z = -.5
def ring_xz(y, a, scale=1.0):
    hw, ht, hb, zc = prof(y); s, c = math.sin(R_(a)), math.cos(R_(a)); x = hw * sp(s) * scale; z = zc + (ht if c > 0 else -hb) * abs(sp(c)) * scale * (1 if c > 0 else 1)
    z = zc + (ht * sp(c) if c > 0 else hb * sp(c)) * scale
    if y < -8.5:
        d = math.hypot(x, z - zc) or 1
        off = sum(amp * G(y, y0, sy) * G(abs(a), a0, sa) for y0, sy, a0, sa, amp in HEAD_BUMPS)
        x += x / d * off; z += (z - zc) / d * off
        if abs(a) < 1: z += .6 * G(y, -11.2, 1.7) + .35 * G(y, -14.3, 1.0)    # crown/forehead + nasal ridge on the top line
        lim = MOUTH_Z if y < -11.4 else MOUTH_Z + (y + 11.4) * 6    # upper jaw is cut flat: mouth opening
        if y < -10.2: z = max(z, lim)
    else:
        if abs(a) < 1: z += .55 * G(y, -3.5, 3.4) + .35 * G(y, 4.5, 3.2)             # dorsal keel built into the skin
        if abs(abs(a) - 180) < 1: z -= .45 * G(y, -1.5, 4.0) + .3 * G(y, 5, 3.0)       # belly keel
    return x, z
ANGS = [0, 14, 38, 62, 84, 106, 128, 152, 180, -152, -128, -106, -84, -62, -38, -14]
def ring(y, scale=1.0): return [Vector((ring_xz(y, a, scale)[0], y, ring_xz(y, a, scale)[1])) for a in ANGS]

def skin_col(i, j, fc, cen):
    a = abs(seg_angle(fc, cen)); y = fc.y
    if y < -8.5:
        if fc.z <= MOUTH_Z + .05 and y < -11.0: return col('mouth')
        if 46 < a < 72 and -13.9 < y < -11.7: return col('brow')                   # dark only on the actual brow ridge
        return col('dorsal') if a < 30 else col('cheek') if a < 150 else col('jaw')
    if y > 17.55: return col('purple_d') if y > 18.3 else col('dorsal')
    if y < -7.6 and 70 < a < 135: return col('socket')    # gill slit
    return col('dorsal') if a < 24 else col('steel') if a < 52 else col('purple') if a < 80 else col('light') if a < 112 else col('belly')
rings = [ring(y) for y in (-16.6, -15.8, -14.6, -13.2, -12.0, -10.6, -8.6)]     # head
SEGS = [(-8.6, -4.6), (-4.6, -.6), (-.6, 3.6), (3.6, 7.6), (7.6, 11.2), (11.2, 14.4), (14.4, 17.6)]; STEP = .91
for y0, y1 in SEGS: rings += [ring(y0, STEP), ring(y1, 1.0)]                       # stepped scale-band ledges facing the tail
rings += [ring(17.6, 1.14), ring(18.5, 1.14), ring(18.5, .8), ring(19.4, .78)]     # tail collar + root
loft(rings, skin_col, chain, 'LoftedFishSkin')

# lower jaw: its own loft, set below the cut upper jaw and sunk into the skull
def jr(y, hw, zt, zb, ch=.35):
    pts = [(0, zt), (hw * .45, zt), (hw * (1 - ch * .5), zt - (zt - zb) * ch * .6), (hw, (zt + zb) / 2), (hw * (1 - ch * .5), zb + (zt - zb) * ch * .6), (hw * .5, zb), (0, zb), (-hw * .5, zb), (-hw * (1 - ch * .5), zb + (zt - zb) * ch * .6), (-hw, (zt + zb) / 2), (-hw * (1 - ch * .5), zt - (zt - zb) * ch * .6), (-hw * .45, zt)]
    return [Vector((x, y, z)) for x, z in pts]
jaw = [jr(-16.0, .85, -.95, -1.75), jr(-14.9, 1.55, -.95, -2.05), jr(-13.5, 2.2, -.95, -2.4), jr(-12.2, 2.9, -.95, -2.75), jr(-10.9, 3.4, -.8, -2.9)]
loft(jaw, lambda i, j, fc, cen: col('jaw') if fc.z < -1.5 or True else col('jaw'), {'Head': 1.0}, 'LowerJawLoft')

# eyes sit inside the socket recess made by the skin
H = {'Head': 1.0}; eyes = {}
for s, side in ((-1, 'L'), (1, 'R')):
    x, z = ring_xz(-12.3, s * 84); ec = Vector((x, -12.3, z + .05)); d = Vector((s * .88, -.46, .08)).normalized(); up = Vector((0, 0, 1)); eyes[side] = ec
    E = {'Eye' + side: 1.0}; G_ = {'Gaze' + side: 1.0}
    add_box(ec + d * .06, d, up, .22, .85, .72, col('white'), E, 'EyeWhite', top_uv=False)
    ic = ec + d * .2 + Vector((0, -.06, -.02))
    add_box(ic, d, up, .08, .52, .52, col('iris'), E, 'AmberIris', top_uv=False)
    add_box(ic + d * .08, d, up, .05, .13, .45, col('pupil'), G_, 'SlitPupil', top_uv=False)
    add_box(ic + d * .13 + up * .24 + Vector((0, -.1, 0)), d, up, .03, .08, .08, col('hi'), G_, 'PixelHighlight', top_uv=False)

# ---------------- surface sampler for the selected plates ----------------
def surf(y, a):
    p = Vector((ring_xz(y, a)[0], y, ring_xz(y, a)[1])); p = Vector((p.x, y, p.z))
    ta = Vector((ring_xz(y, a + 2)[0] - ring_xz(y, a - 2)[0], 0, ring_xz(y, a + 2)[1] - ring_xz(y, a - 2)[1])); tf = Vector((ring_xz(y + .3, a)[0] - ring_xz(y - .3, a)[0], .6, ring_xz(y + .3, a)[1] - ring_xz(y - .3, a)[1]))
    n = tf.cross(ta).normalized(); hw, ht, hb, zc = prof(y); n = n if n.dot(p - Vector((0, y, zc))) > 0 else -n; return p, n
# ---------------- SELECTIVE PLATES: back + upper sides only, tapered trapezoid blades following the body (none on head/belly) ----------------
nplates = 0
for bi, (a0, a1, ck, tap, lf) in enumerate([(24, 52, 'steel', .78, 1.0), (54, 80, 'purple', .6, 1.25)]):
    for s in (-1, 1):
        yy = -6.8 + bi * .9; j = 0
        while yy < 15.2:
            L = (3.0 if yy < 6 else 2.3 if yy < 11.5 else 1.8) * lf; ym = yy + L / 2; a = s * (a0 + a1) / 2; p, n = surf(ym, a)
            fwd = Vector((0, 1, 0)); fwd = (fwd - n * fwd.dot(n)).normalized(); t_ = R_(9); u = (fwd * math.cos(t_) + n * math.sin(t_)).normalized(); wv = (n * math.cos(t_) - fwd * math.sin(t_)).normalized()
            wd = 1.5 + .25 * math.sin(j * 1.7)
            add_box(p + n * (.17 + .03 * (j % 2)), u, wv, L * .55, wd, .16, col(ck, 1.0 if j % 2 == 0 else .93), chain(ym), 'ScalePlate', taper=tap, plate=True); nplates += 1
            yy += L * .96; j += 1
for i in range(5):   # spine wedges on the dorsal keel
    yy = -5.6 + i * 2.35; p, n = surf(yy, 0); d = (Vector((0, 1, 0)) * .6 + n).normalized()
    add_box(p + n * .55 + d * .25, d, Vector((1, 0, 0)).cross(d), .8 - .06 * i, .24, .38 - .03 * i, col('purple'), chain(yy), 'SpineWedge', taper=.3, plate=True); nplates += 1

# ---------------- FINS: lofted bent roots with irregular sections + bevelled tapered blades ----------------
def oct_irr(a, b, ch, sk=0.):   # irregular chamfered polygon (v,w), skewed so sections are not axis-aligned boxes
    c = ch * min(a, b); return [(a - sk, b - c), (a - c, b), (-a + c + sk, b), (-a + sk, b - c), (-a + sk, -b + c), (-a + c + sk, -b), (a - c, -b), (a - sk, -b + c)]
def bent_loft(path, dirs, secs, k, wts, name, up=(0, 0, 1)):
    rr = []
    for c, d, (a, b, ch, sk) in zip(path, dirs, secs):
        u, v, w = frame(d, up); rr.append([c + v * pv + w * pw for pv, pw in oct_irr(a, b, ch, sk)])
    loft(rr, lambda i, j, fc, cen: col(k), wts, name)
def blade(base, d, L, wd, th, k, wts, name, up=(0, 0, 1)):
    u, v, w = frame(d, up); rr = []
    for t, f, g in ((0, 1, 1), (.35, .85, .8), (.75, .5, .45), (1.0, .08, .12)):
        a, b = wd * f, th * g; hexp = [(-a, 0), (-a * .5, b), (a * .5, b), (a, 0), (a * .5, -b), (-a * .5, -b)]; rr.append([base + u * (L * t) + v * pv + w * pw for pv, pw in hexp])
    loft(rr, lambda i, j, fc, cen: col(k), wts, name)
fin_roots = {}
for s, side in ((-1, 'L'), (1, 'R')):
    x, z = ring_xz(-4.8, s * 96); R = Vector((x, -4.8, z)); fin_roots[side] = R; Fb = {'Fin' + side: 1.0}
    out = Vector((s, .1, -.04)).normalized(); path = [R - out * .4, R + out * 1.1 + Vector((0, .2, .05)), R + out * 2.4 + Vector((0, .5, .12)), R + out * 3.6 + Vector((0, .8, .12)), R + out * 4.4 + Vector((0, 1.0, .1))]
    dirs = [out, (path[2] - path[0]).normalized(), (path[3] - path[1]).normalized(), (path[4] - path[2]).normalized(), out]
    bent_loft(path, dirs, [(2.0, 1.75, .38, 0), (1.85, 1.45, .4, .25), (1.45, 1.1, .4, .35), (1.1, .78, .4, .3), (.9, .6, .4, .2)], 'dorsal', {'Body': .55, 'Fin' + side: .45}, 'FinRootLoft')
    base = path[-1]
    for i in range(6):
        phi = R_(10 + i * 13); L = 10.0 - abs(i - 1.5) * 1.0; dvec = Vector((s * math.cos(phi), math.sin(phi), .04 - .012 * i)).normalized()
        blade(base + Vector((0, 0, .1 * i - .3)), dvec, L, 1.3 - .05 * i, .3, ('purple', 'light', 'purple', 'steel', 'purple_d', 'light')[i], Fb, 'FinBlade')
    x2, z2 = ring_xz(7.0, s * 140); p2 = Vector((x2, 7.0, z2)); Pw = {'Body': .3, 'RearBody': .7}; dn = Vector((s * .45, .55, -.7)).normalized()
    pp = [p2 - dn * .3, p2 + dn * .9, p2 + dn * 1.9, p2 + dn * 2.5]
    bent_loft(pp, [dn, dn, dn, dn], [(1.1, .8, .4, 0), (.95, .65, .4, .1), (.75, .5, .4, .15), (.6, .42, .4, .1)], 'light', Pw, 'PelvicRootLoft', up=(s, 0, 0))
    for i in range(4):
        phi = R_(28 + i * 15); dvec = Vector((s * math.cos(phi) * .75, math.sin(phi), -.42)).normalized(); L = 5.0 - abs(i - 1.5) * .45
        blade(pp[-1] + Vector((0, 0, .08 * i)), dvec, L, .95, .24, ('purple', 'light', 'purple', 'steel')[i], Pw, 'PelvicBlade', up=(s * .2, 0, 1))
for i in range(5):
    yy = 6.6 + i * 1.1; p, n = surf(yy, 0); dvec = Vector((0, .5, 1)).normalized(); L = 4.0 - i * .45
    blade(p + Vector((0, 0, .45)), dvec, L, .8, .22, ('purple', 'light', 'purple', 'purple_d', 'light')[i], chain(yy + 1), 'DorsalBlade', up=(1, 0, 0))
# ---------------- TAIL FAN: bevelled blades from the lofted root ----------------
for lobe, (a0_, a1_, n_, Lb) in enumerate([(14, 46, 4, 8.0), (-16, -56, 5, 9.4)]):
    for i in range(n_):
        a = R_(a0_ + (a1_ - a0_) * i / (n_ - 1)); dvec = Vector((0, math.cos(a), math.sin(a))); L = Lb - abs(i - (n_ - 1) / 2) * .6
        blade(Vector((.06 * (i % 2), 19.3, 0)), dvec, L, 1.15, .34, ('purple', 'light', 'purple', 'steel', 'purple_d')[i], {'Tail': 1.0}, 'TailBlade', up=(1, 0, 0))

# ---------------- atlas: 64px swatch per colour, subtle flat studs (4x4) ----------------
SW = 64; img_w = SW * len(KEYS); px = np.zeros((SW, img_w, 4), np.float32); px[..., 3] = 1
yy_, xx_ = np.mgrid[0:SW, 0:SW]; cx, cy = (xx_ % 8) - 3.5, (yy_ % 8) - 3.5; dist = np.hypot(cx, cy)
stud = np.where(dist < 2.2, 1.075, np.where(dist < 3.0, .935, 1.0))   # flat printed dot, ~4% contrast: subtle, no geometry
lin = lambda c: np.array([x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c], np.float32)
for k, key in enumerate(KEYS):
    plain = key.split('@')[0] in ('white', 'iris', 'pupil', 'socket', 'hi', 'mouth')
    px[:, k * SW:(k + 1) * SW, :3] = lin(hexf(PAL[key]))[None, None, :] * (1 if plain else stud[..., None])
img = bpy.data.images.new('Felice Plate Atlas', img_w, SW, alpha=False); img.colorspace_settings.name = 'Linear Rec.709' if 'Linear Rec.709' in [c.name for c in bpy.types.ColorManagedInputColorspaceSettings.bl_rna.properties['name'].enum_items] else img.colorspace_settings.name
img.pixels.foreach_set(px[::-1].ravel()); img.filepath_raw = str(OUT / 'textures' / (NAME + '_plate_atlas.png')); img.file_format = 'PNG'; img.save(); img.pack()

# ---------------- mesh ----------------
me = bpy.data.meshes.new(NAME + ' Plates'); me.from_pydata([tuple(v) for v in V], [], F); me.update()
uvl = me.uv_layers.new(name='UVMap')
for fi, poly in enumerate(me.polygons):
    key, rect = FUV[fi]; k = KEYS.index(key); u0 = (k * SW + 1) / img_w; v0 = 1 / SW
    if rect is None: uvs = [((k * SW + 8) / img_w, 8 / SW)] * len(poly.loop_indices)   # stud-free corner pixel: flat colour
    else:
        du, dv = rect[0] * (SW - 2) / img_w, rect[1] * (SW - 2) / SW; uvs = [(u0, v0), (u0 + du, v0), (u0 + du, v0 + dv), (u0, v0 + dv)]
    for li, uv in zip(poly.loop_indices, uvs): uvl.data[li].uv = uv
for p in me.polygons: p.use_smooth = False
body = bpy.data.objects.new('Body', me); (root.users_collection[0] if root else bpy.context.scene.collection).objects.link(body); body.parent = root; body.matrix_parent_inverse = old.matrix_parent_inverse.copy()
for kk in ('id', 'rarity', 'original_name', 'fish_name', 'source_sha256'):
    if kk in old.keys(): body[kk] = old[kk]
body['component_face_ranges'] = json.dumps(COMP); body['construction'] = 'anatomy_first_plates_second_2026_10_09'
mat = bpy.data.materials.new(NAME + ' Plates'); mat.use_nodes = True; nt = mat.node_tree; bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Closest'; nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = .5; me.materials.append(mat)
bpy.data.objects.remove(old, do_unlink=True)
# ---------------- rig: move eye + fin bones onto the new parts, skin ----------------
bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); eb = rig.data.edit_bones; L_ = .9
for side in ('L', 'R'):
    for b in ('Eye' + side, 'Gaze' + side): eb[b].head = eyes[side]; eb[b].tail = eyes[side] + Vector((0, 0, L_))
    eb['Fin' + side].head = fin_roots[side]; eb['Fin' + side].tail = fin_roots[side] + Vector((0, 0, L_))
bpy.ops.object.mode_set(mode='OBJECT')
groups = {}
for vi, wts in enumerate(W):
    for b, x in wts.items():
        if x <= 1e-4: continue
        g = groups.get(b) or body.vertex_groups.new(name=b); groups[b] = g; g.add([vi], x, 'REPLACE')
mod = body.modifiers.new('Underwater deformation', 'ARMATURE'); mod.object = rig
assert all(b in rig.data.bones for b in groups), 'weight to missing bone'
tris = sum(len(p.vertices) - 2 for p in me.polygons)
blend = OUT / 'blend' / (NAME + '.blend'); bpy.ops.wm.save_as_mainfile(filepath=str(blend), compress=True)

# ---------------- exports + re-import checks ----------------
clips = [a for a in bpy.data.actions if ' | ' in a.name]
for o in bpy.data.objects: o.select_set(False)
rig.select_set(True); body.select_set(True); bpy.context.view_layer.objects.active = rig
swim = next(a for a in clips if 'SwimLoop' in a.name); rig.animation_data.action = swim
bpy.ops.export_scene.fbx(filepath=str(OUT / 'fbx' / (NAME + '.fbx')), use_selection=True, object_types={'ARMATURE', 'MESH'}, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False, path_mode='COPY', embed_textures=True, axis_forward='-Z', axis_up='Y')
bpy.ops.export_scene.gltf(filepath=str(OUT / 'glb' / (NAME + '.glb')), export_format='GLB', use_selection=True, export_animations=True, export_animation_mode='ACTIONS', export_skins=True)

# ---------------- renders (clean + Epic shine), stress frames, swim video ----------------
sc = bpy.context.scene
for eng in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
    try: sc.render.engine = eng; break
    except TypeError: pass
sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = 560
for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o, do_unlink=True)
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.color = (.08, .1, .13)
def sun(n, rot, e):
    d = bpy.data.lights.new(n, 'SUN'); d.energy = e; d.angle = .35; o = bpy.data.objects.new(n, d); o.rotation_euler = [math.radians(a) for a in rot]; sc.collection.objects.link(o); return o
sun('key', (48, 0, -35), 3.4); sun('fill', (65, 0, 150), 1.2); sun('top', (5, 0, 0), .9)
sweep = bpy.data.lights.new('sweep', 'AREA'); sweep.shape = 'RECTANGLE'; sweep.size = 60; sweep.size_y = 1.4; sweep.energy = 0; sw = bpy.data.objects.new('EpicSweep', sweep); sc.collection.objects.link(sw)
cam = bpy.data.objects.new('cam', bpy.data.cameras.new('cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50
rig.animation_data.use_nla = False
def frame_box():
    ev = body.evaluated_get(bpy.context.evaluated_depsgraph_get()); pts = [body.matrix_world @ v.co for v in ev.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)]); return (lo + hi) / 2, (hi - lo).length / 2
def shot(path, yaw, pitch, zoom=3.0, target=None, rad=None):
    c, r = frame_box(); c = target or c; r = rad or r
    d = Vector((math.sin(math.radians(yaw)) * math.cos(math.radians(pitch)), -math.cos(math.radians(yaw)) * math.cos(math.radians(pitch)), math.sin(math.radians(pitch))))
    cam.location = c + d * r * zoom; cam.rotation_euler = (c - cam.location).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = str(path); bpy.ops.render.render(write_still=True)
def shine(on, phase=.5):
    bsdf.inputs['Roughness'].default_value = .2 if on else .5
    sweep.energy = 2500 if on else 0; c, r = frame_box(); sw.location = c + Vector((0, -r * .9 + r * 1.8 * phase, r * 1.6)); sw.rotation_euler = (math.radians(-20), 0, 0)
sc.frame_set(1); shine(False); P_ = OUT / 'previews'
shot(P_ / 'front.png', 0, 4); shot(P_ / 'side.png', -90, 4); shot(P_ / 'three_quarter_front.png', -38, 20); shot(P_ / 'three_quarter_rear.png', -140, 24); shot(P_ / 'top.png', 0, 86)
shot(P_ / 'face_closeup.png', -34, 12, 2.3, Vector((0, -12.8, .6)), 5.5); shot(P_ / 'mouth_snout_closeup.png', -60, -6, 2.0, Vector((0, -15.0, -.4)), 3.6)
shot(P_ / 'plate_transition_closeup.png', -80, 26, 2.1, Vector((-4.2, -6.5, 2.2)), 6.0); shot(P_ / 'fin_root_closeup.png', -120, 32, 2.1, Vector((-7.5, -3.0, .5)), 6.5)
shot(P_ / 'gameplay_distance.png', -38, 20, 8.0)
shot(P_ / 'head_construction_closeup.png', -55, 18, 2.2, Vector((0, -12.5, .4)), 6.0); shot(P_ / 'tail_closeup.png', -125, 15, 2.2, Vector((0, 18.5, 0)), 7.5)
shine(True, .45); shot(P_ / 'three_quarter_epic_shine.png', -38, 20); shine(False)
vg = body.vertex_groups.new(name='_PlateLayer'); vg.add(PLATE_V, 1.0, 'REPLACE'); mk = body.modifiers.new('_hide_plates', 'MASK'); mk.vertex_group = '_PlateLayer'; mk.invert_vertex_group = True
shot(P_ / 'shell_only_front.png', 0, 4); shot(P_ / 'shell_only_side.png', -90, 4); shot(P_ / 'shell_only_three_quarter.png', -38, 20); shot(P_ / 'shell_only_head.png', -34, 12, 2.3, Vector((0, -12.8, .6)), 6.0); shot(P_ / 'shell_only_head_front.png', -12, 6, 2.3, Vector((0, -13.5, .2)), 5.5); body.modifiers.remove(mk); body.vertex_groups.remove(vg)
stress = {}
for nm in ('SwimLoop', 'PersonalityAction', 'RareShowcase'):
    a = next((x for x in clips if nm in x.name), None)
    if not a: continue
    rig.animation_data.action = a; f0, f1 = [int(x) for x in a.frame_range]
    for k, fr in enumerate((f0 + (f1 - f0) // 4, f0 + (f1 - f0) // 2)):
        sc.frame_set(fr); shine(False); shot(P_ / ('stress_%s_%d.png' % (nm, k)), -38, 20); stress[nm] = stress.get(nm, []) + [fr]
rig.animation_data.action = swim; f0, f1 = [int(x) for x in swim.frame_range]; sc.render.resolution_x = sc.render.resolution_y = 400
for n_, fr in enumerate(range(f0, f1, 2)):
    sc.frame_set(fr); shine(True, (fr - f0) / max(1, f1 - f0)); shot(P_ / 'frames' / ('%04d.png' % n_), -38, 20)
subprocess.run([FFMPEG, '-y', '-v', 'error', '-framerate', '15', '-i', str(P_ / 'frames' / '%04d.png'), '-pix_fmt', 'yuv420p', '-vf', 'scale=400:400', str(P_ / 'swim_preview_epic_shine.mp4')], check=True)

# ---------------- verify exports ----------------
nb = len(rig.data.bones); nclips = len(clips); clip_names = [a.name for a in clips]; checks = {}
for kind in ('fbx', 'glb'):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    (bpy.ops.import_scene.fbx if kind == 'fbx' else bpy.ops.import_scene.gltf)(filepath=str(OUT / kind / (NAME + '.' + kind)))
    ms = [o for o in bpy.data.objects if o.type == 'MESH' and any(m.type == 'ARMATURE' for m in o.modifiers)]; ar = [o for o in bpy.data.objects if o.type == 'ARMATURE']
    t2 = sum(sum(len(p.vertices) - 2 for p in o.data.polygons) for o in ms); b2 = sum(len(a.data.bones) for a in ar)
    checks[kind] = {'tris': t2, 'bones': b2, 'actions': len(bpy.data.actions), 'textured': any(n.type == 'TEX_IMAGE' and n.image for o in ms for m in o.data.materials if m and m.use_nodes for n in m.node_tree.nodes), 'passed': t2 == tris and b2 == nb and len(bpy.data.actions) >= nclips}
rep = {'character': NAME, 'source_v7': SRC, 'construction': 'anatomy first (lofted trunk, beak head), plates second (brick-offset overlapping rows following the body, smaller where curvature is tight)',
       'v7_tris': v7_tris, 'tris': tris, 'plates': nplates, 'components': len(COMP), 'bones': nb, 'clips': clip_names, 'stress_frames': stress, 'exports': checks,
       'studs': 'flat printed texture, ~4% contrast, no geometry', 'epic_shine': 'preview = gloss + moving area-light sweep (Blender only); Roblox runtime equivalent = rarity_runtime_modules_2026_10_09/RarityShine.luau',
       'rigged': True, 'imported_to_studio': False, 'human_approved': False}
(OUT / 'manifests' / (NAME + '.json')).write_text(json.dumps(rep, indent=1), encoding='utf-8'); print('FELICE', json.dumps(rep))
