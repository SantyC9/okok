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

# ---------------- palette: navy back, steel flanks, violet band, pale belly; amber eye ----------------
PAL = {'dorsal': '2c3750', 'steel': '7f8ea6', 'patch': '6a7891', 'purple': '9b5cf2', 'purple_d': '6b39c9', 'light': 'c6cfdb', 'belly': 'f1f3f7',
       'white': 'fbfaf5', 'iris': 'f2a51c', 'pupil': '15111a', 'socket': '1c2130', 'hi': 'ffffff', 'brow': '232c44', 'mouth': '1a1220', 'lip': 'a9b5c6', 'jaw': 'e9edf3',
       'cheek': 'b4bfcd', 'gill': '38445e', 'seam': '1e2434'}
KEYS = list(PAL); hexf = lambda h: [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
def shade(k, f): c = hexf(PAL[k]); return '%02x%02x%02x' % tuple(int(max(0, min(1, x * f)) * 255) for x in c)
def col(k, f=1.0):
    if f == 1.0: return k
    key = k + '@%.2f' % f
    if key not in PAL: PAL[key] = shade(k, f); KEYS.append(key)
    return key

V, F, FUV, W, COMP, PLATE_V = [], [], [], [], [], []
def add_box(c, u, w, hu, hv, hw, k, weights, name, top_uv=True, taper=1.0):
    u = Vector(u).normalized(); w = Vector(w); w = (w - u * w.dot(u)).normalized(); v = w.cross(u).normalized(); w = u.cross(v); c = Vector(c)
    if name in BLADES: return blade(c, u, v, w, hu, hv, hw, k, weights, name)
    if name in CHAMF: return cbox(c, u, v, w, hu, hv, hw, k, weights, name)
    base = len(V)
    for i in (-1, 1):
        for j in (-1, 1):
            for kk in (-1, 1):
                t = taper if i > 0 else 1.0
                V.append(c + u * (i * hu) + v * (j * hv * t) + w * (kk * hw * (t if taper < 1 else 1))); W.append(weights)
    if name == 'BodyPlate': PLATE_V.extend(range(base, base + 8))
    idx = lambda i, j, kk: base + ((i > 0) * 4 + (j > 0) * 2 + (kk > 0))
    quads = [((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)), ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)),
             ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)), ((-1, -1, 1), (-1, 1, 1), (-1, 1, -1), (-1, -1, -1)),
             ((-1, 1, -1), (-1, 1, 1), (1, 1, 1), (1, 1, -1)), ((1, -1, -1), (1, -1, 1), (-1, -1, 1), (-1, -1, -1))]
    first = len(F)
    for n, q in enumerate(quads):
        F.append([idx(*p) for p in q]); FUV.append((k, None))
    COMP.append({'name': name, 'first_face': first, 'face_count': 6})

BLADES = {'PectoralFanBlade', 'PelvicFanBlade', 'CaudalFanBlade', 'DorsalFinBlade', 'PectoralInnerRay', 'CaudalCenterRay'}
CHAMF = {'PelvicRootMass', 'PelvicJointMass', 'DorsalRidgeMass'}
def blade(c, u, v, w, hu, hv, hw, k, wts, name):   # mane-like blade: hexagonal section, ridge, tapers to an angled tip
    s0 = c - u * hu; rings = []
    for t, wf, tf, sk in ((0, .75, 1, 0), (.3, 1, .85, 0), (.72, .8, .6, .12), (1, .12, .25, .35)):
        cc = s0 + u * (2 * hu * t) + v * (hv * sk); W_, T_ = hv * wf, hw * tf
        rings.append([cc + v * (W_ * a) + w * (T_ * b) for a, b in ((1, 0), (.45, 1), (-.45, 1), (-1, 0), (-.45, -1), (.45, -1))])
    loft(rings, k, wts, name)
def cbox(c, u, v, w, hu, hv, hw, k, wts, name):   # chamfered octagon mass, narrower ends (dragon-leg logic)
    rings = []
    for t, sc in ((-1, .75), (-.7, 1), (.7, 1), (1, .75)):
        cc = c + u * (hu * t); a_, b_ = hv * sc, hw * sc; ch = .35 * min(a_, b_)
        rings.append([cc + v * p + w * q for p, q in ((a_, b_ - ch), (a_ - ch, b_), (-a_ + ch, b_), (-a_, b_ - ch), (-a_, -b_ + ch), (-a_ + ch, -b_), (a_ - ch, -b_), (a_, -b_ + ch))])
    loft(rings, k, wts, name)
CHAIN = [('Head', -4.48), ('Body', 3.42), ('RearBody', 8.36), ('TailBase', 13.56), ('Tail', 18.48)]
def chain(y):
    if y <= CHAIN[0][1]: return {'Head': 1.0}
    for (a, ya), (b, yb) in zip(CHAIN, CHAIN[1:]):
        if y <= yb: t = (y - ya) / (yb - ya); return {a: 1 - t, b: t}
    return {'Tail': 1.0}

# ---------------- anatomy shell: thick trunk, sloped forehead, fused snout (y forward=-, z up) ----------------
ST = [(-16.0, 1.5, 1.15, 1.05, -.55), (-15.4, 2.1, 1.7, 1.5, -.42), (-14.4, 2.6, 2.3, 2.2, -.3), (-12.4, 3.7, 3.8, 3.3, .1), (-9.6, 4.8, 5.0, 4.3, .3),
      (-6.0, 5.5, 5.9, 5.0, .3), (-2.0, 5.8, 6.2, 5.3, .2), (3.0, 5.4, 5.8, 4.8, .1), (8.0, 4.2, 4.4, 3.7, 0), (12.0, 3.0, 3.1, 2.7, 0), (15.0, 2.3, 2.5, 2.1, 0), (17.8, 2.0, 2.1, 1.85, 0)]
def prof(y):
    if y <= ST[0][0]: return ST[0][1:]
    for a, b in zip(ST, ST[1:]):
        if y <= b[0]: t = (y - a[0]) / (b[0] - a[0]); t = t * t * (3 - 2 * t); return tuple(a[i] + (b[i] - a[i]) * t for i in range(1, 5))
    return ST[-1][1:]
P = .72
sp = lambda x: math.copysign(abs(x) ** P, x)
G_ = lambda x, m, sd: max(0.0, 1 - abs(x - m) / (1.6 * sd))   # tent falloff -> flat planes with hard creases (not soft bulges)
HEAD_BUMPS = [(-12.9, 1.0, 58, 12, 1.05), (-12.4, .8, 82, 9, -.85), (-11.0, 1.9, 120, 16, .9), (-13.6, 1.1, 104, 12, .5), (-10.0, 1.4, 148, 12, .5)]   # y0, sy, ang0, sang, outward
MOUTH_Z = -.5
def mouth_lim(y): return MOUTH_Z if y < -11.8 else MOUTH_Z - (y + 11.8) * 5   # flat upper-jaw underside, rising back into the throat
def ring_pt(y, th, k=1.0):
    hw, ht, hb, zc = prof(y); s, c = math.sin(th), math.cos(th)
    sp_ = (lambda q: math.copysign(abs(q) ** .5, q)) if y < -8.6 else sp   # boxier head section: broad flat sides
    x = hw * k * sp_(s); z = zc + (ht if c > 0 else hb) * k * sp_(c)
    if y < -8.6:
        a = abs((math.degrees(th) + 180) % 360 - 180); d = math.hypot(x, z - zc) or 1
        off = k * sum(amp * G_(y, y0, sy) * G_(a, a0, sa) for y0, sy, a0, sa, amp in HEAD_BUMPS)
        x += x / d * off; z += (z - zc) / d * off
        z += k * G_(a, 0, 26) * (.6 * G_(y, -11.2, 1.6) + .3 * G_(y, -14.6, .9))   # crown + nasal ridge
        if y < -10.6: z = max(z, mouth_lim(y))
    return Vector((x, y, z))
def ring_n(y, th):
    a = ring_pt(y, th + .02) - ring_pt(y, th - .02); b = ring_pt(y + .05, th) - ring_pt(y - .05, th); n = b.cross(a).normalized()
    hw, ht, hb, zc = prof(y); return n if n.dot(ring_pt(y, th) - Vector((0, y, zc))) > 0 else -n
GILL_Y = -8.4
def band(th_deg, row, y):   # colour regions; shell and plates share them so seams read as the band, never as holes
    a = abs(th_deg)
    if y < GILL_Y: return col('brow') if (46 < a < 70 and -14.2 < y < -11.6) else col('dorsal') if a < 32 else col('steel') if a < 62 else col('cheek') if a < 150 else col('jaw')
    if a < 34: return col('dorsal')
    if a < 62: return col('steel')
    if a < 86: return col('purple')
    if a < 120: return col('light')
    return col('belly')

R_ = math.radians
def surf_plate(y0, y1, th0, th1, k, name, T=.4, lift=0., tilt=6, weights=None, taper=.92):   # large plate(s) fitted to a surface patch; wide arcs split so plates hug the curve
    nseg = max(1, math.ceil(abs(th1 - th0) / R_(34)))
    if nseg > 1:
        for q in range(nseg): surf_plate(y0, y1, th0 + (th1 - th0) * q / nseg, th0 + (th1 - th0) * (q + 1) / nseg, k, name, T, lift + .03 * (q % 2), tilt, weights, taper)
        return
    ym, tm = (y0 + y1) / 2, (th0 + th1) / 2; p = ring_pt(ym, tm); n = ring_n(ym, tm); fwd = (ring_pt(ym + .3, tm) - ring_pt(ym - .3, tm)).normalized()
    a = math.radians(tilt); u = (fwd * math.cos(a) + n * math.sin(a)).normalized(); w = (n * math.cos(a) - fwd * math.sin(a)).normalized()
    hw, ht, hb, zc = prof(ym); arc = abs(th1 - th0) * (hw + (ht + hb) / 2) / 2
    add_box(p + n * (T * .5 + lift), u, w, (y1 - y0) / 2 * 1.04, arc / 2 * 1.06, T / 2, k, weights or chain(ym), name, taper=taper)

# ---------------- HEAD: large anatomical masses (no tiling) ----------------
H = {'Head': 1.0}

# ---------------- HEAD: low-poly designed loft — flat planes + hard creases (dragon head logic) ----------------
# per station: y, half-width, top z, bottom z, brow out, cheek out ; half-profile = top, forehead edge, brow ridge, eye socket (inset), cheek, jaw angle, bottom
HST = [(-16.0, 1.5, .8, -.55, 0, 0), (-15.2, 2.2, 1.6, -.6, .1, .15), (-14.2, 2.8, 2.4, -.65, .35, .3), (-13.0, 3.4, 3.3, -.8, .55, .55), (-11.6, 3.95, 4.0, -1.1, .45, .85), (-10.0, 4.5, 4.7, -3.6, .2, .6), (-8.4, 4.7, 5.3, -4.0, 0, .2), (-7.7, 4.2, 4.7, -3.4, 0, 0)]
HST = [((-8.2 + (h[0] + 8.2) * .88),) + h[1:] if h[0] < -8.2 else h for h in HST]   # shorter head, less wedge
def hprof(y0, w, top, bot, brow, cheek):
    h = top - bot; mid = bot + h * .55
    half = [(w * .38, top), (w * .68, top - .14 * h), (w * .92 + brow, top - .32 * h + brow * .4), (w * .8, mid + .06 * h), (w * 1.0 + cheek, mid - .3 * h), (w * .72, bot + .08 * h)]
    pts = [(0, top)] + half + [(0, bot)] + [(-x, z) for x, z in half[::-1]]
    return [Vector((x, y0, z)) for x, z in pts]
HCOL = ['dorsal', 'gill', 'steel', 'brow', 'cheek', 'cheek', 'jaw', 'jaw', 'cheek', 'cheek', 'brow', 'steel', 'gill', 'dorsal']   # face j between vertex j and j+1
hr = [hprof(*h) for h in HST]; K = 14; base = len(V); first = len(F)
for r_, h in zip(hr, HST):
    for p in r_: V.append(p); W.append({'Head': 1.0})
for i in range(len(hr) - 1):
    for j in range(K):
        a_ = base + i * K + j; b_ = base + i * K + (j + 1) % K; F.append([a_, b_, b_ + K, a_ + K])
        under = j in (6, 7) and i == 0   # mouth interior only at the very front   # underside of the upper jaw at the front = dark mouth interior
        hc = HCOL[j]; ym = (HST[i][0] + HST[i + 1][0]) / 2
        if hc in ('dorsal', 'gill') and ym < -11.0: hc = 'patch' if hc == 'dorsal' else 'steel'
        if hc == 'brow' and not (-12.6 < ym < -10.6): hc = 'patch'
        FUV.append((col('mouth') if under else col(hc), None))
for ri, ck in ((0, 'cheek'), (len(hr) - 1, 'steel')):
    cv = len(V); V.append(sum(hr[ri], Vector()) / K); W.append({'Head': 1.0})
    for j in range(K): F.append([cv, base + ri * K + j, base + ri * K + (j + 1) % K]); FUV.append((col(ck), None))
COMP.append({'name': 'LowPolyHeadLoft', 'first_face': first, 'face_count': len(F) - first})
def head_socket(y):   # eye socket vertex (index 3) interpolated along the head
    for a_, b_ in zip(HST, HST[1:]):
        if a_[0] <= y <= b_[0]:
            t = (y - a_[0]) / (b_[0] - a_[0]); pa, pb = hprof(*a_)[4], hprof(*b_)[4]; return pa.lerp(pb, t)
    return hprof(*HST[0])[4]
EYE_Y = -11.9
def eye_pt(s): p = head_socket(EYE_Y); return Vector((s * (p.x + .2), EYE_Y, p.z - .3))
EYE_C = [eye_pt(-1), eye_pt(1)]
# lower jaw: its own loft under the cut upper jaw, sunk into the skull (mouth slightly open, no teeth)
def loft(rings, colkey, wts, name):
    K = len(rings[0]); base = len(V); first = len(F)
    for r_ in rings:
        for p in r_: V.append(p); W.append(wts(p.y) if callable(wts) else wts)
    for i in range(len(rings) - 1):
        for j in range(K):
            a_ = base + i * K + j; b_ = base + i * K + (j + 1) % K; F.append([a_, b_, b_ + K, a_ + K]); FUV.append((colkey, None))
    for ri in (0, len(rings) - 1):
        cv = len(V); cen = sum(rings[ri], Vector()) / K; V.append(cen); W.append(wts(cen.y) if callable(wts) else wts)
        for j in range(K): F.append([cv, base + ri * K + j, base + ri * K + (j + 1) % K]); FUV.append((colkey, None))
    COMP.append({'name': name, 'first_face': first, 'face_count': len(F) - first})   # winding fixed later by the normals pass
def jr(y, hw, zt, zb, n=16, p=.7):
    out = []
    for t in range(n):
        g = 2 * math.pi * (t + .5) / n; out.append(Vector((hw * math.copysign(abs(math.sin(g)) ** p, math.sin(g)), y, (zt + zb) / 2 + (zt - zb) / 2 * math.copysign(abs(math.cos(g)) ** p, math.cos(g)))))
    return out
jr8 = lambda y, hw, zt, zb: jr(y, hw, zt, zb, n=8, p=.4)   # chamfered octagon jaw: crisp planes, not a pill
def wb(y):
    for a_, b_ in zip(HST, HST[1:]):
        if a_[0] <= y <= b_[0]:
            t = (y - a_[0]) / (b_[0] - a_[0]); return hprof(*a_)[6].x + (hprof(*b_)[6].x - hprof(*a_)[6].x) * t
    return hprof(*HST[0])[6].x
def wz(y):   # z of the head's lower side corner (same vertex wb uses)
    for a_, b_ in zip(HST, HST[1:]):
        if a_[0] <= y <= b_[0]:
            t = (y - a_[0]) / (b_[0] - a_[0]); return hprof(*a_)[6].z + (hprof(*b_)[6].z - hprof(*a_)[6].z) * t
    return hprof(*HST[0])[6].z
MOUTH_C, MOUTH_F = HST[0][0] + 1.4, HST[0][0] + .15   # mouth corner, jaw tip just behind the snout tip
gape = lambda y: .07 * min(1, max(0, (MOUTH_C - y) / (MOUTH_C - MOUTH_F)))   # tip only, barely open   # slightly parted at the front, closed at the corner
# lower jaw continues the head's side planes: same width as the head's lower corner, top just under it (the parted line), no step
def hpv(y, idx):   # head profile vertex idx (+x side) along the head
    for a_, b_ in zip(HST, HST[1:]):
        if a_[0] <= y <= b_[0]: t = (y - a_[0]) / (b_[0] - a_[0]); return hprof(*a_)[idx].lerp(hprof(*b_)[idx], t)
    return hprof(*HST[0])[idx]
def jawring(y, e):   # jaw top edge = the head's cheek line (vertex 5): the jaw continues the cheek plane, mouth line sits there
    ck = hpv(y, 5); w, zt = ck.x, ck.z - gape(y); d = zt - hpv(y, 7).z + e
    half = [(w, zt), (w * .97, zt - d * .45), (w * .8, zt - d * .85), (w * .42, zt - d)]
    return [Vector((x, y, z)) for x, z in half] + [Vector((-x, y, z)) for x, z in half[::-1]]
loft([jawring(y_, e_) for y_, e_ in ((MOUTH_F, .2), (-14.0, .3), (-13.0, .4), (-12.0, .45), (-11.0, .35), (-10.0, .2), (-9.2, .1), (-8.4, .03), (-7.9, .0))], col('cheek'), {'Head': 1.0}, 'LowerJawLoft')   # flows back into the throat and the body, like a real fish jaw
# dark mouth interior behind the parted line (only visible through the gap)
loft([jr8(y_, hpv(y_, 5).x * .82, hpv(y_, 5).z + .1, hpv(y_, 5).z - gape(y_) - .1) for y_ in (MOUTH_F + .1, MOUTH_C)], col('mouth'), {'Head': 1.0}, 'MouthInterior')

# eyes: small, sharp, slit pupil, heavy brow
def hp(y, idx):   # head profile vertex idx (+x side) interpolated along the head
    for a_, b_ in zip(HST, HST[1:]):
        if a_[0] <= y <= b_[0]: t = (y - a_[0]) / (b_[0] - a_[0]); return hprof(*a_)[idx].lerp(hprof(*b_)[idx], t)
    return hprof(*HST[0])[idx]
def octring(c, rt, up, hw, hh):
    ch = .32 * min(hw, hh); pts = [(hw, hh - ch), (hw - ch, hh), (-hw + ch, hh), (-hw, hh - ch), (-hw, -hh + ch), (-hw + ch, -hh), (hw - ch, -hh), (hw, -hh + ch)]
    return [c + rt * x + up * z for x, z in pts]
def head_ring(y):   # head loft ring at y (linear between stations, exactly like the loft faces)
    for (a_, ra), (b_, rb) in zip(zip(HST, hr), zip(HST[1:], hr[1:])):
        if a_[0] <= y <= b_[0]: t = (y - a_[0]) / (b_[0] - a_[0]); return [p.lerp(q, t) for p, q in zip(ra, rb)]
    return hr[-1]
def head_pt(y, s_):   # point on the head surface: s_ = arc length from the crown centre (+ toward +x, - toward -x)
    ring = head_ring(y); order = list(range(0, 8)) if s_ >= 0 else [0] + list(range(13, 6, -1)); left = abs(s_)
    for i_, j_ in zip(order, order[1:]):
        seg = (ring[j_] - ring[i_]).length
        if left <= seg: return ring[i_].lerp(ring[j_], left / seg)
        left -= seg
    return ring[order[-1]]
def head_n(y, s_):
    a = head_pt(y + .05, s_) - head_pt(y - .05, s_); b = head_pt(y, s_ + .05) - head_pt(y, s_ - .05); n = a.cross(b).normalized()
    p = head_pt(y, s_); return n if n.dot(Vector((p.x, 0, p.z - .4))) > 0 else -n
def head_block(y0, y1, s0, s1, T, colkey):   # small stud block on the head surface, bottom sunk into the head
    base = len(V); first = len(F); C_ = .04; L, Wd = y1 - y0, abs(s1 - s0); cu, cv = C_ / L, C_ / Wd
    for h, iu, iv in ((-.06, 0, 0), (T - C_, 0, 0), (T, cu, cv)):
        for i in range(2):
            for j in range(2):
                u = iu + (1 - 2 * iu) * i; v = iv + (1 - 2 * iv) * j; y = y0 + L * u; s_ = s0 + (s1 - s0) * v
                V.append(head_pt(y, s_) + head_n(y, s_) * h); W.append({'Head': 1.0})
    idx = lambda l, i, j: base + l * 4 + i * 2 + j
    q = [(0, 0), (0, 1), (1, 1), (1, 0)]; F.append([idx(2, *p) for p in q]); FUV.append((colkey, {idx(2, *p): ((cu + (1 - 2 * cu) * p[0]) * L / 1.2, (cv + (1 - 2 * cv) * p[1]) * Wd / 1.2) for p in q}))
    for l in (0, 1):
        for a0, a1 in zip(q, q[1:] + q[:1]): F.append([idx(l, *a0), idx(l, *a1), idx(l + 1, *a1), idx(l + 1, *a0)]); FUV.append((colkey, None))
    COMP.append({'name': 'HeadTransitionBlock', 'first_face': first, 'face_count': len(F) - first})
nhb = 0
for (y0, y1, cell, T_, skip) in ((-9.0, -8.47, 1.0, .2, 0), (-9.5, -9.05, .8, .15, 0), (-9.95, -9.55, .6, .1, 1)):   # rows shrink toward the face
    smax = (head_pt(y1, 99).x * 0 + 1) and sum((head_ring((y0 + y1) / 2)[j + 1] - head_ring((y0 + y1) / 2)[j]).length for j in range(0, 3))   # crown to brow ridge
    for sgn in (1, -1):
        n_ = int(smax / cell); off = (cell / 2 if (skip or y0 < -9.2) else 0)
        for k_ in range(n_):
            if skip and k_ % 2: continue
            s0, s1 = off + k_ * cell + .03, off + (k_ + 1) * cell - .03
            if s1 > smax: break
            if sgn < 0 and s0 < .05: continue   # centre cell placed once
            ck = 'dorsal' if s0 < .45 * smax else 'steel'
            a0, a1 = (s0, s1) if sgn > 0 else (-s1, -s0)
            if sgn > 0 and s0 < .05: a0 = -s1   # centre cell straddles the crown
            head_block(y0, y1, a0, a1, T_, ck); nhb += 1
eyes = {}
for s, side in ((-1, 'L'), (1, 'R')):
    mir = lambda v: Vector((s * v.x, v.y, v.z))
    P4, P5 = mir(hp(EYE_Y, 4)), mir(hp(EYE_Y, 5)); up = (P4 - P5).normalized()   # flat face between socket edge and cheek
    ty = (mir(hp(EYE_Y + .3, 4)) - mir(hp(EYE_Y - .3, 4))).normalized(); n = ty.cross(up).normalized()
    if n.x * s < 0: n = -n
    rt = n.cross(up).normalized(); ec = P5.lerp(P4, .45); eyes[side] = ec
    E = {'Eye' + side: 1.0}; G = {'Gaze' + side: 1.0}
    loft([octring(ec - n * .15, rt, up, .62, .55), octring(ec + n * .05, rt, up, .62, .55)], col('socket'), H, 'EyeRim')   # dark rim, sunk into the face
    loft([octring(ec + n * .02, rt, up, .5, .44), octring(ec + n * .1, rt, up, .5, .44)], col('white'), E, 'EyeWhite')
    ic = ec + rt * (.07 if rt.y < 0 else -.07)   # iris nudged toward the snout: looks forward
    loft([octring(ic + n * .08, rt, up, .34, .36), octring(ic + n * .14, rt, up, .34, .36)], col('iris'), E, 'AmberIris')
    loft([octring(ic + n * .12, rt, up, .08, .29), octring(ic + n * .17, rt, up, .08, .29)], col('pupil'), G, 'SlitPupil')
    loft([octring(ic + n * .15 + up * .2 + rt * (.12 if rt.y < 0 else -.12), rt, up, .06, .06), octring(ic + n * .19 + up * .2 + rt * (.12 if rt.y < 0 else -.12), rt, up, .06, .06)], col('hi'), G, 'PixelHighlight')

# ---------------- FINS: segmented root masses (dragon-leg logic) + thick stepped fan blades ----------------

def web(origin, tips, up, thick, colkey, wts, name):
    up = Vector(up).normalized(); pts = [origin] + tips; base = len(V); first = len(F); n = len(pts)
    for p in pts: V.append(p + up * thick / 2); W.append(wts)
    for p in pts: V.append(p - up * thick / 2); W.append(wts)
    for i in range(1, n - 1): F.append([base, base + i, base + i + 1]); FUV.append((colkey, None)); F.append([base + n, base + n + i + 1, base + n + i]); FUV.append((colkey, None))
    for i in range(n):
        j = (i + 1) % n; F.append([base + i, base + n + i, base + n + j, base + j]); FUV.append((colkey, None))
    COMP.append({'name': name, 'first_face': first, 'face_count': len(F) - first})
fin_roots = {}
for s, side in ((-1, 'L'), (1, 'R')):
    R = ring_pt(-5.0, s * R_(96)); fin_roots[side] = R; Fb = {'Fin' + side: 1.0}
    out = Vector((s, .1, -.03)).normalized(); rr = []
    for t, a_, b_, sk, dy in ((-1.4, 2.3, 1.9, 0, 0), (0, 2.2, 1.75, .1, .1), (1.0, 1.85, 1.4, .3, .25), (2.0, 1.45, 1.05, .35, .45), (2.9, 1.1, .78, .25, .6)):
        u_, v_, w_ = out, out.cross(Vector((0, 0, 1))).normalized() * -s, Vector((0, 0, 1)); c_ = R + out * t + Vector((0, dy, .05 * t)); ch = .38 * min(a_, b_)
        poly = [(a_ - sk, b_ - ch), (a_ - ch, b_), (-a_ + ch + sk, b_), (-a_ + sk, b_ - ch), (-a_ + sk, -b_ + ch), (-a_ + ch + sk, -b_), (a_ - ch, -b_), (a_ - sk, -b_ + ch)]
        rr.append([c_ + Vector((0, 1, 0)) * pv + w_ * pw for pv, pw in poly])
    loft(rr, col('steel'), lambda yy, s_=side: {'Body': .5, 'Fin' + s_: .5} if False else {'Fin' + s_: 1.0}, 'FinRootLoft')
    base = R + Vector((s * 3.0, .3, -.1))
    tips = []
    for i in range(6):
        phi = R_(10 + i * 13); L = 10.8 - abs(i - 1.5) * 1.1; dvec = Vector((s * math.cos(phi), math.sin(phi), .04 - .012 * i)).normalized(); tips.append(base + dvec * L * .8 + Vector((0, 0, -.15)))
        add_box(base + dvec * (L / 2) + Vector((0, 0, .12 * i)), dvec, (0, 0, 1), L / 2, 1.45 - .07 * i, .4, col(('purple', 'light', 'purple', 'steel', 'purple_d', 'light')[i]), Fb, 'PectoralFanBlade', taper=.42)
    web(base + Vector((0, 0, -.15)), tips, (0, 0, 1), .26, col('purple_d'), Fb, 'PectoralFinWeb')
    for i in range(3):
        phi = R_(22 + i * 22); L = 5.4; dvec = Vector((s * math.cos(phi), math.sin(phi), 0)).normalized()
        add_box(base + dvec * (L / 2) + Vector((0, 0, -.42)), dvec, (0, 0, 1), L / 2, 1.1, .3, col('purple_d'), Fb, 'PectoralInnerRay', taper=.5)
    Rp = ring_pt(7.0, s * R_(142)); P_w = {'Body': .3, 'RearBody': .7}
    add_box(Rp, (s * .3, 1, -.4), (s * .8, 0, -.6), 1.05, 1.0, .7, col('light'), P_w, 'PelvicRootMass')
    add_box(Rp + Vector((s * .5, .9, -.55)), (s * .3, 1, -.5), (s * .8, 0, -.6), .7, .75, .55, col('purple_d'), P_w, 'PelvicJointMass')
    ptips = []; po = Rp + Vector((s * .7, 1.2, -.8))
    for i in range(4):
        phi = R_(28 + i * 15); dvec = Vector((s * math.cos(phi) * .75, math.sin(phi), -.42)).normalized(); L = 5.6 - abs(i - 1.5) * .5; ptips.append(po + dvec * L * .8)
        add_box(Rp + Vector((s * .7, 1.2, -.8)) + dvec * (L / 2) + Vector((0, 0, .09 * i)), dvec, (s * .2, 0, 1), L / 2, 1.1, .3, col(('purple', 'light', 'purple', 'steel')[i]), P_w, 'PelvicFanBlade', taper=.42)
    web(po, ptips, (s * .2, 0, 1), .2, col('purple_d'), P_w, 'PelvicFinWeb')
add_box(ring_pt(8.8, 0) + Vector((0, 0, .25)), (0, 1, 0), (0, 0, 1), 2.8, .55, .4, col('dorsal'), chain(8.8), 'DorsalRidgeMass')
for i in range(5):
    yy = 6.8 + i * 1.1; dvec = Vector((0, .5, 1)).normalized(); L = 4.0 - i * .45
    add_box(ring_pt(yy, 0) + dvec * (L / 2 - .1) + Vector((.03 * (i % 2), 0, .3)), dvec, (1, 0, 0), L / 2, .85, .26, col(('purple', 'light', 'purple', 'purple_d', 'light')[i]), chain(yy + 1), 'DorsalFinBlade', taper=.4)
# ---------------- TAIL: thick collar, root block, clean forked fan (lower lobe longer) ----------------
loft([jr8(16.6, 2.45, 2.6, -2.35), jr8(17.4, 2.0, 2.15, -1.95), jr8(17.9, 1.75, 1.85, -1.7), jr8(18.5, 1.35, 1.55, -1.4), jr8(19.3, .95, 1.2, -1.05)], col('steel'), lambda yy: chain(yy), 'TailPeduncleLoft')
loft([jr8(19.0, .95, 1.2, -1.05), jr8(19.7, .55, 2.0, -2.0), jr8(20.3, .32, 2.9, -3.1)], col('purple_d'), {'Tail': 1.0}, 'CaudalRootWedge')
for lobe, (a0, a1, n, Lb) in enumerate([(14, 46, 4, 8.0), (-16, -56, 5, 9.6)]):
    ttips = []
    for i in range(n):
        a = R_(a0 + (a1 - a0) * i / (n - 1)); dvec = Vector((0, math.cos(a), math.sin(a))); L = Lb - abs(i - (n - 1) / 2) * .6; ttips.append(Vector((0, 19.2, 0)) + dvec * L * .78)
        add_box(Vector((.08 * (i % 2), 19.2, 0)) + dvec * (L / 2), dvec, (1, 0, 0), L / 2, 1.2, .32, col(('purple', 'light', 'purple', 'steel', 'purple_d')[i]), {'Tail': 1.0}, 'CaudalFanBlade', taper=.34)
    web(Vector((0, 19.0, 0)), ttips, (1, 0, 0), .24, col('purple_d'), {'Tail': 1.0}, 'CaudalFinWeb')
for i in range(2):
    a = R_(-6 + i * 12); dvec = Vector((0, math.cos(a), math.sin(a))); add_box(Vector((-.1, 19.3, 0)) + dvec * 2.2, dvec, (1, 0, 0), 2.2, .9, .26, col('purple_d'), {'Tail': 1.0}, 'CaudalCenterRay', taper=.5)

# ---------------- atlas: the strip-v3 torso atlas (identical keys/order/studs) + flat swatches for head/fin colours ----------------
STRIP_PAL = {'dorsal': '2c3750', 'steel': '7f8ea6', 'purple': '9b5cf2', 'purple_d': '6b39c9', 'light': 'c6cfdb', 'belly': 'eef1f6', 'cap': '1e2434'}
for k_ in list(STRIP_PAL)[:6]: STRIP_PAL[k_ + '_u'] = '%02x%02x%02x' % tuple(int(int(STRIP_PAL[k_][i:i + 2], 16) * .72) for i in (0, 2, 4))
STRIP_KEYS = list(STRIP_PAL); BCOL = STRIP_KEYS[:6]
for k_, h_ in STRIP_PAL.items(): PAL.setdefault(k_, h_)
ALL_KEYS = STRIP_KEYS + [k_ for k_ in KEYS if k_ not in STRIP_KEYS]
SW, TL = 64, 16; img_w = SW * len(ALL_KEYS); px = np.zeros((SW, img_w, 4), np.float32); px[..., 3] = 1
yy, xx = np.mgrid[0:SW, 0:SW]; tx, ty = xx % TL, yy % TL; f = np.zeros((SW, SW), np.float32)
f[(tx >= 6) & (tx <= 10) & (ty >= 6) & (ty <= 10)] = .035
f[(tx == 6) & (ty >= 6) & (ty <= 10)] = .10; f[(ty == 10) & (tx >= 6) & (tx <= 10)] = .10
f[(tx == 11) & (ty >= 5) & (ty <= 10)] = -.10; f[(ty == 5) & (tx >= 6) & (tx <= 11)] = -.10
lin_a = lambda a: np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4)
for k, key in enumerate(ALL_KEYS):
    px[:, k * SW:(k + 1) * SW, :3] = lin_a(np.clip(np.array(hexf(PAL[key]), np.float32)[None, None, :] + (f[..., None] if key in BCOL else 0), 0, 1))
img = bpy.data.images.new('Felice Atlas', img_w, SW, alpha=False); img.pixels.foreach_set(px.ravel())
img.filepath_raw = str(OUT / 'textures' / (NAME + '_atlas.png')); img.file_format = 'PNG'; img.save(); img.pack()

# ---------------- mesh ----------------
me = bpy.data.meshes.new(NAME + ' Plates'); me.from_pydata([tuple(v) for v in V], [], F); me.update()
import bmesh
n_before = [p.normal.copy() for p in me.polygons]
bm_ = bmesh.new(); bm_.from_mesh(me); bmesh.ops.recalc_face_normals(bm_, faces=bm_.faces); bm_.to_mesh(me); bm_.free(); me.update()
flipped_fixed = sum(1 for p, n in zip(me.polygons, n_before) if p.normal.dot(n) < 0)
bm_ = bmesh.new(); bm_.from_mesh(me); boundary_edges = sum(1 for e in bm_.edges if len(e.link_faces) == 1); bm_.free()
uvl = me.uv_layers.new(name='UVMap')
for fi, poly in enumerate(me.polygons):
    k = ALL_KEYS.index(FUV[fi][0]); m = FUV[fi][1]
    for li in poly.loop_indices:
        vi = me.loops[li].vertex_index; s_, t_ = m[vi] if m else (1 / TL, 1 / TL); uvl.data[li].uv = ((k * SW + s_ * TL) / img_w, (t_ * TL) / SW)   # studs on the head blocks, plain elsewhere
for p in me.polygons: p.use_smooth = False
body = bpy.data.objects.new('Body', me); (root.users_collection[0] if root else bpy.context.scene.collection).objects.link(body); body.parent = root; body.matrix_parent_inverse = old.matrix_parent_inverse.copy()
for kk in ('id', 'rarity', 'original_name', 'fish_name', 'source_sha256'):
    if kk in old.keys(): body[kk] = old[kk]
body['component_face_ranges'] = json.dumps(COMP); body['construction'] = 'anatomy_first_plates_second_2026_10_09'
mat = bpy.data.materials.new(NAME + ' Plates'); mat.use_nodes = True; nt = mat.node_tree; bsdf = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img; tex.interpolation = 'Closest'; nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = .5; me.materials.append(mat)
bpy.data.objects.remove(old, do_unlink=True)
TORSO_BLEND = r'C:/Users/User/Downloads/GPT/CHAT GPT/Fish a Brainrot/brainrot_models/revisions/lego_torso_strip_v3_2026_10_09/blend/felice_lego_torso_strip_v2.blend'
with bpy.data.libraries.load(TORSO_BLEND, link=False) as (src, dst): dst.objects = [n for n in src.objects if n == 'FeliceLegoStripV2']
tor = dst.objects[0]; bpy.context.scene.collection.objects.link(tor); tor.matrix_world = body.matrix_world.copy()
torso_src_tris = sum(len(p.vertices) - 2 for p in tor.data.polygons)
bm_ = bmesh.new(); bm_.from_mesh(tor.data); bm_.verts.ensure_lookup_table(); seen = set(); islands = []
for v0 in bm_.verts:
    if v0.index in seen: continue
    stack, isl = [v0], []; seen.add(v0.index)
    while stack:
        v = stack.pop(); isl.append(v)
        for e in v.link_edges:
            o = e.other_vert(v)
            if o.index not in seen: seen.add(o.index); stack.append(o)
    islands.append(isl)
def ang_of(p): return abs(math.degrees(math.atan2(p.x, p.z - .2)))
removed = {'fin_root': 0, 'pelvic_root': 0, 'spikes_under_dorsal_fin': 0}; kill = []
for isl in islands:   # minimal attachment edits: clear torso pieces where a fin root or the dorsal fin grows out of the body
    if len(isl) > 2000: continue
    c = sum((v.co for v in isl), Vector()) / len(isl); a_ = ang_of(c)
    Rf = fin_roots['L' if c.x < 0 else 'R']; Rq = ring_pt(7.0, (1 if c.x > 0 else -1) * R_(142))
    if ((c.y - Rf.y) / 2.3) ** 2 + ((c.z - Rf.z) / 1.8) ** 2 < 1: kill += isl; removed['fin_root'] += 1   # only the root's real footprint
    elif ((c.y - Rq.y - .4) / 1.3) ** 2 + ((c.z - Rq.z) / 1.1) ** 2 < 1: kill += isl; removed['pelvic_root'] += 1
    elif len(isl) == 8 and 6.0 < c.y < 12.2 and a_ < 12: kill += isl; removed['spikes_under_dorsal_fin'] += 1
bmesh.ops.delete(bm_, geom=list({v.index: v for v in kill}.values()), context='VERTS')
bm_.verts.ensure_lookup_table(); bm_.verts.index_update(); seen = set(); TW = {}
for v0 in bm_.verts:   # weights: pieces rigid (chain at their centre), the stepped underlayer per vertex
    if v0.index in seen: continue
    stack, isl = [v0], []; seen.add(v0.index)
    while stack:
        v = stack.pop(); isl.append(v)
        for e in v.link_edges:
            o = e.other_vert(v)
            if o.index not in seen: seen.add(o.index); stack.append(o)
    cy_ = sum(v.co.y for v in isl) / len(isl)
    for v in isl: TW[v.index] = chain(v.co.y) if len(isl) > 2000 else chain(cy_)
    if len(isl) > 2000: BIGSET = {v.index for v in isl}   # the stepped underlayer
bm_.to_mesh(tor.data); bm_.free(); tor.data.update()
torso_pieces = len(islands) - 1 - sum(removed.values())
# ---- side fill: strip-v3 pieces (same rows, heights, thickness, studs) only where the torso surface is bare (raycast-tested) ----
from mathutils.bvhtree import BVHTree
KCs = .9; ringS = lambda y, th: ring_pt(y, th, KCs)
def rad_s(y): hw, ht, hb, zc = prof(y); return KCs * (hw + (ht + hb) / 2) / 2
def g_s(y): sm_ = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1, max(0, t))); return .3 + .7 * sm_((y + 8.4) / 5.4) - .55 * sm_((y - 8) / 9)
ths_ = [math.pi * i / 720 for i in range(721)]; arc_ = [0.0]
for a_, b_ in zip(ths_, ths_[1:]): arc_.append(arc_[-1] + (ringS(3.5, b_) - ringS(3.5, a_)).length)
E_ = [ths_[next(i for i, x in enumerate(arc_) if x >= f_ * arc_[-1] - 1e-9)] for f_ in (0, .12, .30, .48, .62, .80, 1.0)]
NSUB_, SROW_, SBAND_, SF_ = [2, 3, 3, 2, 3, 3], .3, .55, [1, 1, 1, .8, .6]; LANE_ = .32 / rad_s(3.5); ROWS_ = []
for b_ in range(6):
    lo_ = max(E_[b_], LANE_) if b_ == 0 else E_[b_]; w_ = (E_[b_ + 1] - lo_) / NSUB_[b_]
    for j_ in range(NSUB_[b_]):
        st_ = SROW_ * (.6 if b_ == 5 else 1)
        if j_ == NSUB_[b_] - 1 and b_ < 5: st_ = SBAND_ * SF_[b_]
        ROWS_.append((lo_ + j_ * w_, lo_ + (j_ + 1) * w_, b_, st_))
def hrow_(r, a, y): a0, a1, b_, st_ = ROWS_[r]; return st_ * g_s(y) * min(1., max(0., (a - a0) / (a1 - a0)))
def surf_(r, y, th): return ringS(y, th) + ring_n(y, th) * hrow_(r, abs(th), y)
tv = [v.co.copy() for v in tor.data.vertices]; bigset = BIGSET
# BVH of everything that may cover the surface: torso pieces (not the stepped underlayer) + head/fin parts
polys = [list(p.vertices) for p in tor.data.polygons if not all(i in bigset for i in p.vertices)]
off = len(tv); allv = tv + [v.co.copy() for v in body.data.vertices]; polys += [[i + off for i in p.vertices] for p in body.data.polygons]
bvh = BVHTree.FromPolygons(allv, polys)
FV, FF, FFUV, FW = [], [], [], []; nfill = 0
def fill_piece(y0, y1, ta, tb, r, ck):
    base = len(FV); nu, nv = 3, 2; T_, C_, GAP_ = .26, .05, .03
    rr_ = rad_s((y0 + y1) / 2); dg = GAP_ / rr_; ta, tb = ta + dg, tb - dg; sag = rr_ * (1 - math.cos((tb - ta) / 2))
    L, Wd = y1 - y0, (tb - ta) * rr_; cu, cv = C_ / L, C_ / Wd; lu = L / 1.2
    for h, iu, iv in ((-.05, 0, 0), (T_ - C_, 0, 0), (T_, cu, cv)):
        for a_ in range(nu):
            for b_ in range(nv):
                uu = iu + (1 - 2 * iu) * a_ / (nu - 1); vv = iv + (1 - 2 * iv) * b_ / (nv - 1); y = y0 + L * uu; th = ta + (tb - ta) * vv
                FV.append(surf_(r, y, th) + ring_n(y, th) * (h + sag)); FW.append(chain((y0 + y1) / 2))
    idx = lambda l, a_, b_: base + l * nu * nv + a_ * nv + b_
    for a_ in range(nu - 1):
        q = [(a_, 0), (a_, 1), (a_ + 1, 1), (a_ + 1, 0)]
        FF.append([idx(2, *p) for p in q]); FFUV.append((ck, {idx(2, *p): ((cu + (1 - 2 * cu) * p[0] / (nu - 1)) * lu, (cv + (1 - 2 * cv) * p[1] / (nv - 1))) for p in q}))
    bd = [(a_, 0) for a_ in range(nu)] + [(a_, 1) for a_ in range(nu - 1, -1, -1)]
    for l in (0, 1):
        for q in range(len(bd)):
            (a0, b0), (a1, b1) = bd[q], bd[(q + 1) % len(bd)]; FF.append([idx(l, a0, b0), idx(l, a1, b1), idx(l + 1, a1, b1), idx(l + 1, a0, b0)]); FFUV.append((ck, None))
def covered(r, y, th):
    p = surf_(r, y, th); n = ring_n(y, th); hit = bvh.ray_cast(p - n * .02, n, .9)
    return hit[0] is not None
for sgn_ in (1, -1):
    for r, (a0, a1, b_, st_) in enumerate(ROWS_):
        if a1 < .85 or a0 > 2.8: continue
        ysamp = [-8.4 + i * .2 for i in range(29)]   # gill line to y -2.8
        done = [False] * len(ysamp)
        for fa, fb in ((0., 1.), (0., .5), (.5, 1.)):   # full-width pieces first, then half-width beside a gill plate
            bare = [not done[k_] and all(not covered(r, y, sgn_ * (a0 + (a1 - a0) * (fa + (fb - fa) * f_))) for f_ in (.15, .5, .85)) for k_, y in enumerate(ysamp)]
            i = 0
            while i < len(ysamp):
                if not bare[i]: i += 1; continue
                j = i
                while j + 1 < len(ysamp) and bare[j + 1]: j += 1
                ys_, ye_ = ysamp[i] + (.12 if i else 0), ysamp[j] - .12   # keep clear of the covering neighbours
                if fa == 0. and fb == 1.: done[i:j + 1] = [True] * (j + 1 - i)
                while ye_ - ys_ >= .8:   # 2-3 stud pieces
                    L_ = min(ye_ - ys_, 3.6 if ye_ - ys_ > 4.4 else ye_ - ys_); ck_ = ['dorsal', 'steel', 'purple', 'purple_d', 'light', 'belly'][b_]
                    q0, q1 = a0 + (a1 - a0) * fa, a0 + (a1 - a0) * fb; ta_, tb_ = (q0, q1) if sgn_ > 0 else (-q1, -q0)
                    fill_piece(ys_, ys_ + L_ - .06, ta_, tb_, r, ck_); nfill += 1; ys_ += L_
                i = j + 1
fil = None
if FV:
    fm = bpy.data.meshes.new('SideFill'); fm.from_pydata([tuple(v) for v in FV], [], FF); fm.update(); ful = fm.uv_layers.new(name='UVMap')
    for fi, poly in enumerate(fm.polygons):
        key, m = FFUV[fi]; k = ALL_KEYS.index(key)
        for li in poly.loop_indices:
            vi = fm.loops[li].vertex_index; s_, t_ = m[vi] if m else (1 / TL, 1 / TL); ful.data[li].uv = ((k * SW + s_ * TL) / img_w, (t_ * TL) / SW)
    fil = bpy.data.objects.new('SideFill', fm); bpy.context.scene.collection.objects.link(fil); fil.matrix_world = body.matrix_world.copy(); fm.materials.append(mat)
    for vi_, wts in enumerate(FW):
        for bn, x in wts.items():
            if x > 1e-4: (fil.vertex_groups.get(bn) or fil.vertex_groups.new(name=bn)).add([vi_], x, 'REPLACE')
for vi_, wts in TW.items():
    for bn, x in wts.items():
        if x > 1e-4: (tor.vertex_groups.get(bn) or tor.vertex_groups.new(name=bn)).add([vi_], x, 'REPLACE')
for l_ in tor.data.uv_layers[0].data: l_.uv.x *= (SW * len(STRIP_KEYS)) / img_w   # torso UVs into the shared atlas (same keys, same order)
parts_faces = len(body.data.polygons)
for o in bpy.data.objects: o.select_set(False)
bpy.context.view_layer.objects.active = body; body.select_set(True); tor.select_set(True)
if fil: fil.select_set(True)
bpy.ops.object.join()
me = body.data
for p in me.polygons: p.material_index = 0
while len(me.materials) > 1: me.materials.pop(index=1)
COMP.append({'name': 'TorsoStripV3_approved', 'first_face': parts_faces, 'face_count': len(me.polygons) - parts_faces}); body['component_face_ranges'] = json.dumps(COMP)
body['construction'] = 'torso = lego_torso_strip_v3_2026_10_09 (as-is); head/fins/tail added 2026-10-10'
nplates = torso_pieces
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
        g = groups.get(b) or body.vertex_groups.get(b) or body.vertex_groups.new(name=b); groups[b] = g; g.add([vi], x, 'REPLACE')
mod = body.modifiers.new('Underwater deformation', 'ARMATURE'); mod.object = rig
assert all(b in rig.data.bones for b in groups), 'weight to missing bone'
tris = sum(len(p.vertices) - 2 for p in me.polygons)
assert all(g.name in rig.data.bones for g in body.vertex_groups), 'weight to missing bone'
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
shot(P_ / 'side.png', -90, 4); shot(P_ / 'opposite_side.png', 90, 4); shot(P_ / 'front.png', 0, 4); shot(P_ / 'rear.png', 180, 6)
shot(P_ / 'top.png', 0, 86); shot(P_ / 'three_quarter_front.png', -38, 20); shot(P_ / 'three_quarter_rear.png', -140, 24); shot(P_ / 'underside.png', 0, -80)
shot(P_ / 'face_closeup.png', -34, 12, 2.3, Vector((0, -12.3, .6)), 5.5); shot(P_ / 'gill_transition_closeup.png', -70, 14, 2.1, Vector((-4.5, -8.0, 1.0)), 6.0)
shot(P_ / 'fin_root_closeup.png', -120, 32, 2.1, Vector((-7.5, -3.0, .5)), 6.5); shot(P_ / 'tail_closeup.png', -60, 16, 1.9, Vector((0, 18.5, 0)), 6.0)
shot(P_ / 'gameplay_distance.png', -38, 20, 8.0); shot(P_ / 'mouth_closeup.png', -72, 2, 2.0, Vector((0, -13.6, -.9)), 3.2); shot(P_ / 'eye_closeup.png', -60, 6, 1.7, eyes['L'], 2.4); shot(P_ / 'head_closeup.png', -55, 8, 2.2, Vector((0, -12.6, .2)), 5.0); shot(P_ / 'head_torso_transition.png', -60, 30, 2.2, Vector((-2.0, -8.8, 3.0)), 5.0)
shine(True, .45); shot(P_ / 'three_quarter_epic_shine.png', -38, 20); shine(False)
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
       'mesh_audit': {'flipped_faces_fixed': flipped_fixed, 'boundary_edges': boundary_edges}, 'base': 'felice_full_v3_2026_10_10 + jaw into the throat, head transition blocks', 'head_blocks': nhb, 'torso_source_tris': torso_src_tris, 'torso_pieces_removed_for_attachment': removed, 'side_fill_pieces': nfill, 'v3g_changes': ['surface-conforming shingled plates, region shapes, chevron shear, gradient near head', 'head 12% shorter, brow/cheek peaks offset', 'gill cover flap replaces head-side boxes', 'lofted tapered fin blades', 'chamfered root masses', 'tail root wedge', 'jaw inside head width'], 'rigged': True, 'imported_to_studio': False, 'human_approved': False}
(OUT / 'manifests' / (NAME + '.json')).write_text(json.dumps(rep, indent=1), encoding='utf-8'); print('FELICE', json.dumps(rep))
