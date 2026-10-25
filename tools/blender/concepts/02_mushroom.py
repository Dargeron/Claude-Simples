"""Concept 02: cute mushroom house.

The inside of a giant toadstool: a round room in the stalk, the strawberry
cap overhead with gill ribs, round windows, a round door, a loft. Everything
chunky and toy-like; soft two-band toon shading with warm brown outlines.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/02_mushroom.py -- out.png 1600 [preview]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import lib as L

PREVIEW = len(L.ARGS) > 2 and L.ARGS[2] == "preview"
L.reset()
RR = random.Random(22)

# ------------------------------------------------------------------ palette
PINK = "f2899f"      # strawberry cap
PINK_L = "f9b8c6"
CREAM = "fdf1dc"
MINT = "9fe3c8"
MINT_D = "6fcaa8"
BUTTER = "ffe08a"
LILAC = "c9a4f2"
HONEY = "efc78e"
PEACH = "f7c29b"
PLUM = "6c5a8c"
LINE = "9a6250"

_mats = {}
SOFT = [(0.0, (0.70, 0.60, 0.84)), (0.18, (0.82, 0.74, 0.90)), (0.40, (1.0, 1.0, 1.0))]


def T(col):
	"""Soft two-band toon, cached per colour."""
	if col not in _mats:
		_mats[col] = L.toon(col, stops=SOFT, interp="LINEAR", name="t_" + col)
	return _mats[col]


def E(col, s=1.0):
	k = "e_%s_%.2f" % (col, s)
	if k not in _mats:
		_mats[k] = L.emit(col, s, name=k)
	return _mats[k]


def soft(o, lv=2):
	return L.subsurf(o, lv)


def polar(r, th, z=0.0):
	return (r * math.cos(th), r * math.sin(th), z)


def ring_pts(c, u, v, rad, n=40):
	c, u, v = Vector(c), Vector(u), Vector(v)
	return [c + rad * (math.cos(2 * math.pi * i / n) * u + math.sin(2 * math.pi * i / n) * v) for i in range(n + 1)]


def torus(c, u, v, rad, thick, mat, n=40):
	return L.tube(ring_pts(c, u, v, rad, n), thick, mat, seg=10, name="torus")


def blob(r, loc, mat, scale=(1, 1, 1), sub=2):
	return L.sphere(r, loc, mat, scale=scale, sub=sub, name="blob")


def heart(loc, size, mat, yaw):
	pts = []
	for i in range(48):
		t = 2 * math.pi * i / 48
		x = 16 * math.sin(t) ** 3
		y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
		pts.append((x * size / 32, y * size / 32))
	pts.reverse()
	o = L.poly_prism(pts, -size * 0.18, size * 0.18, mat, name="heart")
	L.bevel(o, size * 0.16, 4)
	soft(o, 2)
	o.location = loc
	o.rotation_euler = (math.pi / 2, 0, yaw)
	return o


def arc_prism(r0, r1, a0, a1, z0, z1, mat, n=24):
	pts = [polar(r1, a0 + (a1 - a0) * i / n)[:2] for i in range(n + 1)]
	pts += [polar(r0, a1 - (a1 - a0) * i / n)[:2] for i in range(n + 1)]
	return L.poly_prism(pts, z0, z1, mat, name="arc")


def catenary(p0, p1, sag, n=24):
	p0, p1 = Vector(p0), Vector(p1)
	return [p0.lerp(p1, i / n) - Vector((0, 0, sag * 4 * (i / n) * (1 - i / n))) for i in range(n + 1)]


# ------------------------------------------------------------------ the room
RW = 3.6      # stalk radius
WH = 3.0      # wall height
wall_prof = [(RW, -0.05), (RW + 0.08, 0.8), (RW + 0.02, 1.8), (RW + 0.1, 2.6), (RW + 0.35, WH)]
wall = L.lathe(wall_prof, (0, 0, 0), T(CREAM), seg=72, name="wall")
sol = wall.modifiers.new("sol", "SOLIDIFY")
sol.thickness = 0.35
sol.offset = 1.0

# round windows (holes, frames, cross mullions)
WINDOWS = [(math.radians(98), 1.75, 0.62), (math.radians(38), 1.35, 0.5), (math.radians(200), 1.95, 0.45)]
for th, zc, rad in WINDOWS:
	c = L.lathe([(0, -1), (rad, -1), (rad, 1), (0, 1)], (RW * math.cos(th), RW * math.sin(th), zc), None, seg=40, rot=(math.pi / 2, 0, th + math.pi / 2), name="wcut")
	c.hide_render = c.hide_viewport = True
	m = wall.modifiers.new("win", "BOOLEAN")
	m.operation = "DIFFERENCE"
	m.object = c
	u = (-math.sin(th), math.cos(th), 0)
	cen = polar(RW - 0.02, th, zc)
	torus(cen, u, (0, 0, 1), rad + 0.06, 0.09, T(MINT))
	cen2 = polar(RW + 0.15, th, zc)
	L.tube([Vector(cen2) - Vector(u) * rad, Vector(cen2) + Vector(u) * rad], 0.035, T(MINT))
	L.tube([Vector(cen2) - Vector((0, 0, rad)), Vector(cen2) + Vector((0, 0, rad))], 0.035, T(MINT))
	# sill with a tiny pot
	sill = polar(RW - 0.12, th, zc - rad - 0.08)
	o = L.box((0.5, 0.75, 0.08), sill, T(HONEY), rot=(0, 0, th), round_=0.035)

# lower wall band (mint wainscot) with a butter trim
band = L.lathe([(RW - 0.03, 0.0), (RW + 0.05, 0.8), (RW + 0.05, 0.9)], (0, 0, 0), T(MINT), seg=72, name="band")
band.scale = (0.985, 0.985, 1)
L.tube([polar(RW - 0.02, 2 * math.pi * i / 72, 0.9) for i in range(73)], 0.045, T(BUTTER), seg=8)

# cap: ceiling dome and gill ribs
cap_prof = [(RW + 0.35, WH), (RW + 0.1, 3.7), (3.1, 4.4), (2.2, 4.95), (1.2, 5.3), (0.0, 5.42)]
dome = L.lathe(cap_prof, (0, 0, 0), T(PINK), seg=72, name="dome")


def cap_point(t):
	"""Point along the cap profile (t from 0 at the rim to 1 at the top)."""
	n = len(cap_prof) - 1
	f = t * n
	i = min(int(f), n - 1)
	a, b = cap_prof[i], cap_prof[i + 1]
	k = f - i
	return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k


NRIB = 40
for i in range(NRIB):
	th = 2 * math.pi * i / NRIB
	pts = []
	for s in range(12):
		t = 0.02 + 0.82 * s / 11
		r, z = cap_point(t)
		pts.append(polar(r * 0.975, th, z - 0.05))
	L.tube(pts, 0.05, T(PINK_L), r_end=0.025, seg=8, name="rib")
# the cap's centre boss
blob(0.45, (0, 0, 5.3), T(PINK_L), scale=(1, 1, 0.45))
# a butter rim where the wall meets the cap
L.tube([polar(RW + 0.25, 2 * math.pi * i / 72, WH + 0.02) for i in range(73)], 0.08, T(BUTTER), seg=8)

# floor: a tree-ring disc
L.cyl(RW + 0.4, 0.05, (0, 0, -0.05), T(HONEY), seg=72, name="floor")
for k, rr in enumerate([0.5, 1.1, 1.75, 2.4, 3.05]):
	L.lathe([(rr, 0.004), (rr + 0.05, 0.004), (rr + 0.05, 0.006), (rr, 0.006)], (0, 0, 0), T("e2b47c"), seg=72, name="grain")

# outside, seen through the windows: grass, a hill, little mushrooms, clouds
L.cyl(60, 0.02, (0, 0, -0.12), T("bfe6a8"), seg=48, name="grass")
blob(9, (4, 22, -6), T("a8dc98"), scale=(2.2, 1, 1))
blob(8, (16, 12, -5), T("b5e3a3"), scale=(1.6, 1, 1))
blob(8, (-16, -6, -5), T("b5e3a3"), scale=(1.6, 1, 1))
for (x, y, s) in [(1.5, 9, 1.0), (-2.2, 11, 0.7), (7.5, 6.5, 0.8), (-9, -3, 1.0)]:
	L.lathe([(0, 0), (0.3 * s, 0), (0.25 * s, 1.0 * s), (0, 1.0 * s)], (x, y, -0.1), T(CREAM), seg=24)
	blob(0.7 * s, (x, y, 1.0 * s - 0.1), T(PINK), scale=(1, 1, 0.55))
for (x, y, z, s) in [(3, 30, 7, 2.0), (-4, 28, 6, 1.4), (20, 18, 6, 1.6), (-20, -2, 5, 1.6)]:
	for j in range(4):
		blob(s * (0.7 + 0.2 * (j % 2)), (x + j * s * 0.7, y, z + 0.25 * s * (j % 2)), E("ffffff", 1.0))

# ------------------------------------------------------------------ round door
DTH = math.radians(140)
dc = polar(RW - 0.05, DTH, 0.98)
du = (-math.sin(DTH), math.cos(DTH), 0)
door = L.cyl(0.92, 0.12, dc, T("e8b77e"), seg=48, rot=(math.pi / 2, 0, DTH + math.pi / 2), name="door")
door.location = Vector(dc) - Vector(polar(0.06, DTH))
torus(polar(RW - 0.14, DTH, 0.98), du, (0, 0, 1), 0.95, 0.11, T(MINT_D), n=48)
for k in (-0.45, -0.15, 0.15, 0.45):
	p = Vector(polar(RW - 0.16, DTH, 0.98)) + Vector(du) * k
	h = math.sqrt(max(0.0, 0.88 ** 2 - k ** 2))
	L.tube([p - Vector((0, 0, h)), p + Vector((0, 0, h))], 0.012, T("cf9a63"), seg=6)
blob(0.08, Vector(polar(RW - 0.22, DTH, 0.9)) + Vector(du) * -0.55, T(BUTTER))
dw = Vector(polar(RW - 0.17, DTH, 1.35))
torus(dw, du, (0, 0, 1), 0.2, 0.045, T(MINT_D), n=28)
L.cyl(0.2, 0.01, dw, E("e9fbff", 1.0), seg=24, rot=(math.pi / 2, 0, DTH + math.pi / 2))
# doormat
L.cyl(0.55, 0.03, polar(RW - 0.8, DTH, 0.0), T(LILAC), seg=40).scale = (1, 0.7, 1)

# ------------------------------------------------------------------ hearth + cauldron
CX, CY = -1.45, 0.95
for i in range(14):
	a = 2 * math.pi * i / 14
	blob(0.17, (CX + 0.78 * math.cos(a), CY + 0.78 * math.sin(a), 0.08), T(["e9a48c", "f0b89f"][i % 2]), scale=(1, 1, 0.7))
L.cyl(0.75, 0.04, (CX, CY, 0.0), T("d9cbbd"), seg=40)
for i, (dx, dy, s) in enumerate([(0, -0.2, 1.0), (-0.22, 0.0, 0.8), (0.22, 0.02, 0.85), (0.0, 0.15, 0.7)]):
	L.flame((CX + dx, CY + dy, 0.02), E("ffb15c", 2.5), E("fff2a8", 3.0), s=0.75 * s, seed=i)
point_fire = L.point((CX, CY - 0.1, 0.35), energy=60, color="ffb070", radius=0.3)
# the fat little cauldron
prof = [(0, 0), (0.3, 0.0), (0.55, 0.1), (0.72, 0.32), (0.75, 0.55), (0.66, 0.78), (0.58, 0.86), (0.64, 0.9), (0.64, 0.97), (0.55, 0.97), (0.52, 0.9), (0.5, 0.76), (0, 0.76)]
cz = 0.3
c = L.lathe(prof, (CX, CY, cz), T("7a68a3"), seg=48, sharp=80, name="cauldron")
soft(c, 1)
for i in range(3):
	a = 2 * math.pi * i / 3 + 0.5
	blob(0.13, (CX + 0.42 * math.cos(a), CY + 0.42 * math.sin(a), 0.16), T(PLUM), scale=(1, 1, 1.3))
# little round handles
for s_ in (-1, 1):
	torus((CX + s_ * 0.7, CY, cz + 0.72), (0, 1, 0), (0, 0, 1), 0.1, 0.03, T("8d7aa8"), n=20)
brew = L.cyl(0.54, 0.04, (CX, CY, cz + 0.8), E("d9b8ff", 1.25), seg=48, name="brew")
for i in range(9):
	a = RR.uniform(0, 6.28)
	r = RR.uniform(0.05, 0.42)
	blob(RR.uniform(0.04, 0.08), (CX + r * math.cos(a), CY + r * math.sin(a), cz + 0.9), E("efe0ff", 1.8), scale=(1, 1, 0.6))
L.point((CX, CY, cz + 1.4), energy=90, color="c9a0ff", radius=0.4)
# a heart of steam, with little puffs under it
STEAM = E("eedcff", 1.0)
for (dz, dx, r) in [(1.15, 0.05, 0.12), (1.45, -0.08, 0.16), (1.8, 0.04, 0.2)]:
	blob(r, (CX + dx, CY, cz + dz), STEAM)
heart((CX + 0.02, CY + 0.05, cz + 2.4), 0.85, STEAM, math.radians(16))
blob(0.07, (CX + 0.55, CY - 0.1, cz + 2.0), STEAM)
blob(0.05, (CX - 0.5, CY + 0.05, cz + 2.9), STEAM)
# long wooden spoon in the pot
L.tube([(CX + 0.2, CY + 0.1, cz + 0.8), (CX + 0.55, CY + 0.25, cz + 1.75)], 0.035, T(HONEY))
blob(0.07, (CX + 0.2, CY + 0.1, cz + 0.83), T(HONEY), scale=(1, 1, 0.5))

# toy shine on the cauldron belly
_cam = Vector((-0.2, -3.15, 3.0))
_d = (_cam - Vector((CX, CY, 0))); _d.z = 0; _d.normalize()
_t = Vector((-_d.y, _d.x, 0))
for (off, zz, sx) in [(-0.28, 0.62, 0.16), (-0.42, 0.42, 0.07)]:
	_a = math.atan2(_d.y, _d.x) + off
	o = blob(1.0, (CX + 0.73 * math.cos(_a), CY + 0.73 * math.sin(_a), cz + zz), E("f3ecff", 1.0), scale=(0.05, 0.06, sx))
	o.rotation_euler = (0, 0, _a)

# round frames on the wall: pressed flowers and a little sun clock
for (deg, z, r, col, inner) in [(120, 2.25, 0.26, PINK, "f6efe0"), (78, 2.35, 0.2, MINT_D, "fff6e0"), (66, 1.75, 0.14, LILAC, "fff6e0")]:
	th = math.radians(deg)
	u = (-math.sin(th), math.cos(th), 0)
	c0 = polar(RW - 0.0, th, z)
	torus(c0, u, (0, 0, 1), r, 0.045, T(col), n=32)
	L.cyl(r, 0.02, polar(RW + 0.01, th, z), T(inner), seg=32, rot=(math.pi / 2, 0, th + math.pi / 2))
	for k in range(5):
		a = 2 * math.pi * k / 5
		p = Vector(polar(RW - 0.04, th, z)) + Vector(u) * (r * 0.45 * math.cos(a)) + Vector((0, 0, r * 0.45 * math.sin(a)))
		blob(r * 0.22, p, T([PINK_L, BUTTER, LILAC, MINT, "f6a9bb"][k]), scale=(1, 1, 1), sub=1)
	blob(r * 0.2, polar(RW - 0.05, th, z), T(BUTTER), sub=1)

# ------------------------------------------------------------------ curved bench + cushions + cat
B0, B1 = math.radians(70), math.radians(122)
bench = arc_prism(RW - 0.75, RW - 0.05, B0, B1, 0.0, 0.48, T(HONEY))
L.bevel(bench, 0.1, 4)
soft(bench, 1)
seat = arc_prism(RW - 0.78, RW - 0.08, B0 + 0.01, B1 - 0.01, 0.46, 0.6, T(PINK_L))
L.bevel(seat, 0.06, 4)
soft(seat, 1)
cush_cols = [MINT, BUTTER, LILAC, PINK, MINT]
for i in range(5):
	a = B0 + (B1 - B0) * (i + 0.5) / 5
	o = blob(0.32, polar(RW - 0.25, a, 0.95), T(cush_cols[i]), scale=(0.45, 1.0, 0.9))
	o.rotation_euler = (0, 0.25, a)
# the sleeping round cat (on the seat, middle)
ca = math.radians(92)
cc = Vector(polar(RW - 0.5, ca, 0.78))
fw = Vector(polar(1, ca + math.pi / 2))   # along the bench
CAT, CAT_D = T(PEACH), T("e9a477")
body = blob(0.32, cc, CAT, scale=(1.15, 0.95, 0.62))
body.rotation_euler = (0, 0, ca + math.pi / 2)
hc = cc + fw * 0.3 + Vector((0, 0, 0.05)) - Vector(polar(0.12, ca))
blob(0.19, hc, CAT, scale=(1, 1, 0.85))
for s_ in (-1, 1):
	ep = hc + Vector(polar(0.11 * s_, ca)) + Vector((0, 0, 0.13)) + fw * 0.02
	e = L.cyl(0.065, 0.12, ep, CAT, seg=12, r2=0.0)
	soft(e, 1)
for k in range(3):
	blob(0.05, cc + fw * (-0.1 - 0.12 * k) + Vector((0, 0, 0.17)) - Vector(polar(0.05, ca)), CAT_D, scale=(0.6, 1, 0.4))
# closed eyes and a pink nose, facing into the room
face = hc - Vector(polar(0.17, ca))
for s_ in (-1, 1):
	ec = face + fw * (0.07 * s_) + Vector((0, 0, 0.03))
	L.tube([ec - fw * 0.035 + Vector((0, 0, 0.008)), ec, ec + fw * 0.035 + Vector((0, 0, 0.008))], 0.008, T("7a4a3a"), seg=6)
blob(0.025, face + Vector((0, 0, -0.02)), T("f28aa0"))
tail = [cc + fw * (-0.33) + Vector((0, 0, -0.05)), cc + fw * (-0.38) - Vector(polar(0.2, ca)) + Vector((0, 0, -0.08)), cc + fw * (-0.1) - Vector(polar(0.33, ca)) + Vector((0, 0, -0.1)), cc + fw * 0.2 - Vector(polar(0.3, ca)) + Vector((0, 0, -0.1))]
L.tube(tail, 0.07, CAT, r_end=0.05, seg=10)
blob(0.06, tail[-1], CAT_D)

# ------------------------------------------------------------------ loft + ladder
LA0, LA1 = math.radians(-30), math.radians(55)
LZ = 2.25
loft = arc_prism(1.95, RW + 0.05, LA0, LA1, LZ, LZ + 0.18, T(HONEY))
L.bevel(loft, 0.06, 3)
for i in range(9):
	a = LA0 + (LA1 - LA0) * i / 8
	p = polar(2.0, a, LZ + 0.18)
	L.tube([p, (p[0], p[1], p[2] + 0.5)], 0.035, T(CREAM), seg=8)
	blob(0.06, (p[0], p[1], p[2] + 0.52), T(PINK))
L.tube([polar(2.0, LA0 + (LA1 - LA0) * i / 30, LZ + 0.7) for i in range(31)], 0.045, T(MINT), seg=8)
# strand of lights along the loft rail
for i in range(13):
	a = LA0 + (LA1 - LA0) * (i + 0.5) / 13
	blob(0.045, polar(2.0, a, LZ + 0.62 - 0.05 * math.sin(math.pi * ((i * 2) % 3) / 2)), E([BUTTER, "ffd0dc", "d8fff0"][i % 3], 3.0))
# loft clutter: big round pillow, books, a basket
blob(0.4, polar(3.0, math.radians(28), LZ + 0.42), T(LILAC), scale=(1, 0.8, 0.55))
blob(0.32, polar(3.05, math.radians(45), LZ + 0.4), T(BUTTER), scale=(1, 0.8, 0.5))
L.cyl(0.25, 0.3, polar(2.75, math.radians(12), LZ + 0.18), T("e3b06f"), seg=24)
for k, col in enumerate(["e98aa0", MINT_D, "a98bd8"]):
	L.box((0.32, 0.24, 0.07), polar(2.65, math.radians(-10), LZ + 0.22 + 0.075 * k), T(col), rot=(0, 0, 0.3 * k), round_=0.02)
# the ladder
lb = Vector(polar(1.4, math.radians(-6), 0.0))
lt = Vector(polar(1.95, math.radians(-6), LZ + 0.75))
side = Vector(polar(0.3, math.radians(-6) + math.pi / 2))
for s_ in (-1, 1):
	L.tube([lb + side * s_, lt + side * s_], 0.05, T("e2ad74"), seg=10)
	blob(0.07, lt + side * s_, T(PINK))
for k in range(1, 8):
	p = lb.lerp(lt, k / 8.5)
	L.tube([p - side, p + side], 0.035, T("eec08d"), seg=8)

# ------------------------------------------------------------------ toadstool table + stools
TX, TY = 1.3, -0.55
L.lathe([(0, 0), (0.42, 0), (0.3, 0.12), (0.24, 0.4), (0.27, 0.66), (0, 0.66)], (TX, TY, 0), T(CREAM), seg=32, name="tstem")
top = L.lathe([(0, 0), (0.9, 0.0), (0.95, 0.07), (0.88, 0.15), (0, 0.17)], (TX, TY, 0.64), T(PINK), seg=48, sharp=70, name="ttop")
for i in range(8):
	a = 2 * math.pi * i / 8 + 0.3
	L.cyl(0.08, 0.01, (TX + 0.92 * math.cos(a) * 0.98, TY + 0.92 * math.sin(a) * 0.98, 0.7), T(CREAM), seg=16, rot=(0, math.pi / 2 * 0.9, a)).scale = (1, 1, 1)
TZ = 0.81
for (sx, sy, col) in [(TX + 1.15, TY + 0.55, MINT), (TX - 0.9, TY - 0.75, BUTTER)]:
	L.lathe([(0, 0), (0.22, 0), (0.17, 0.3), (0, 0.3)], (sx, sy, 0), T(CREAM), seg=24)
	blob(0.33, (sx, sy, 0.33), T(col), scale=(1, 1, 0.42))
	for k in range(5):
		a = 2 * math.pi * k / 5
		blob(0.045, (sx + 0.2 * math.cos(a), sy + 0.2 * math.sin(a), 0.44), T(CREAM), scale=(1, 1, 0.5))

# on the table: open herbal, mortar, jars, candle, teacup, mushrooms, pilea
GLASS = L.glass("eafaf4", opacity=0.22, name="glass")


def round_jar(loc, r, fill, lid, s_=1.0):
	x, y, z = loc
	L.lathe([(0, 0), (r * 0.75, 0), (r, r * 0.6), (r * 0.95, r * 1.35), (r * 0.7, r * 1.7), (r * 0.65, r * 1.8), (0, r * 1.8)], loc, GLASS, seg=32, name="rjar")
	f = L.lathe([(0, 0), (r * 0.68, 0), (r * 0.88, r * 0.55), (r * 0.86, r * 1.0), (0, r * 1.0)], (x, y, z + 0.01), T(fill), seg=24, name="rfill")
	ld = L.lathe([(0, 0), (r * 0.78, 0), (r * 0.82, r * 0.18), (r * 0.6, r * 0.42), (0, r * 0.48)], (x, y, z + r * 1.72), T(lid), seg=24, sharp=80, name="lid")
	for k in range(6):
		a = 2 * math.pi * k / 6 + RR.uniform(0, 1)
		rr = r * (0.42 if k % 2 else 0.6)
		blob(r * 0.11, (x + rr * math.cos(a), y + rr * math.sin(a), z + r * 1.72 + r * (0.36 if k % 2 else 0.24)), T(CREAM), scale=(1, 1, 0.5), sub=1)
	blob(r * 0.13, (x, y, z + r * 2.22), T(CREAM), sub=1)


def pilea(loc, h, n, seed, leaf_col=MINT_D, s_=1.0):
	rr = random.Random(seed)
	base = Vector(loc)
	for i in range(n):
		a = 2 * math.pi * i / n + rr.uniform(-0.3, 0.3)
		out = rr.uniform(0.25, 0.55) * h
		up = rr.uniform(0.55, 1.0) * h
		end = base + Vector((out * math.cos(a), out * math.sin(a), up))
		mid = base + Vector((out * 0.3 * math.cos(a), out * 0.3 * math.sin(a), up * 0.6))
		L.tube([base, mid, end], 0.012 * s_, T("8fcf9a"), seg=6, name="pstem")
		lr = rr.uniform(0.08, 0.12) * (h ** 0.5) * s_
		lf = blob(lr, end, T([leaf_col, MINT, "86d6a8"][i % 3]), scale=(1, 1, 0.22), sub=2)
		lf.rotation_euler = (rr.uniform(-0.5, 0.5), rr.uniform(-0.6, 0.6), 0)


def potted(loc, pr, ph, col, h, n, seed, leaf_col=MINT_D, dots=True):
	x, y, z = loc
	o = L.lathe([(0, 0), (pr * 0.75, 0), (pr * 0.98, ph * 0.55), (pr, ph * 0.8), (pr * 1.12, ph * 0.84), (pr * 1.12, ph), (pr * 0.92, ph), (0, ph * 0.93)], loc, T(col), seg=32, sharp=70, name="cpot")
	if dots:
		for k in range(7):
			a = 2 * math.pi * k / 7
			blob(pr * 0.12, (x + pr * 0.93 * math.cos(a), y + pr * 0.93 * math.sin(a), z + ph * 0.45), T(CREAM), scale=(1, 1, 1), sub=1)
	L.cyl(pr * 0.92, 0.02, (x, y, z + ph * 0.9), T("a37a5c"), seg=24)
	pilea((x, y, z + ph * 0.9), h, n, seed, leaf_col)


# open book
bk = Vector((TX - 0.15, TY - 0.2, TZ))
for s_ in (-1, 1):
	pg = L.box((0.32, 0.42, 0.04), bk + Vector((s_ * 0.17, 0, 0.03)), T(CREAM), rot=(0, s_ * -0.12, 0.25), round_=0.015)
L.box((0.7, 0.46, 0.035), bk + Vector((0, 0, 0.005)), T("e07c95"), rot=(0, 0, 0.25), round_=0.012)
for k in range(4):
	L.box((0.2, 0.012, 0.004), bk + Vector((-0.17, -0.12 + 0.07 * k, 0.065)), T("c8a7de"), rot=(0, 0.12, 0.25))
L.tube([bk + Vector((0.12, -0.05, 0.07)), bk + Vector((0.3, -0.18, 0.11))], 0.012, T(LILAC))
# mortar
mx, my = TX + 0.45, TY + 0.15
L.lathe([(0, 0), (0.15, 0), (0.2, 0.1), (0.21, 0.2), (0.17, 0.2), (0.15, 0.12), (0, 0.11)], (mx, my, TZ), T(MINT), seg=32, sharp=70)
L.tube([(mx, my, TZ + 0.12), (mx + 0.12, my - 0.1, TZ + 0.38)], 0.035, T(CREAM), r_end=0.05)
round_jar((TX + 0.25, TY - 0.5, TZ), 0.11, "f6a7c0", MINT)
round_jar((TX + 0.5, TY - 0.25, TZ), 0.09, BUTTER, PINK)
# candle in a round holder
L.cyl(0.11, 0.04, (TX - 0.45, TY + 0.35, TZ), T(BUTTER), seg=24)
L.cyl(0.05, 0.2, (TX - 0.45, TY + 0.35, TZ + 0.04), T(CREAM), seg=16)
blob(0.04, (TX - 0.45, TY + 0.35, TZ + 0.29), E("ffd27a", 3.0), scale=(0.8, 0.8, 1.5))
L.point((TX - 0.45, TY + 0.35, TZ + 0.45), energy=25, color="ffc880", radius=0.1)
# teacup
L.lathe([(0, 0), (0.06, 0), (0.09, 0.07), (0.085, 0.09), (0, 0.08)], (TX + 0.1, TY + 0.5, TZ), T(LILAC), seg=24)
torus((TX + 0.19, TY + 0.5, TZ + 0.05), (1, 0, 0), (0, 0, 1), 0.03, 0.012, T(LILAC), n=14)
L.cyl(0.13, 0.015, (TX + 0.1, TY + 0.5, TZ - 0.005), T(CREAM), seg=24)
# picked mushrooms and herb sprigs
for k in range(3):
	p = (TX - 0.55 + 0.11 * k, TY - 0.3 + 0.05 * k, TZ)
	L.cyl(0.025, 0.07, p, T(CREAM), seg=10)
	blob(0.06, (p[0], p[1], p[2] + 0.08), T(["e98aa0", BUTTER, "e98aa0"][k]), scale=(1, 1, 0.6))
for k in range(4):
	a = 0.4 + k * 0.2
	L.tube([(TX + 0.3, TY + 0.3, TZ + 0.02), (TX + 0.3 + 0.25 * math.cos(a), TY + 0.3 + 0.25 * math.sin(a), TZ + 0.03)], 0.01, T("7cc79a"), seg=6)
	blob(0.03, (TX + 0.3 + 0.25 * math.cos(a), TY + 0.3 + 0.25 * math.sin(a), TZ + 0.04), T(MINT_D), scale=(1, 0.6, 0.4))

# ------------------------------------------------------------------ shelves with polka-dot jars (left wall)
SA0, SA1 = math.radians(160), math.radians(188)
for z, n in [(1.1, 4), (1.6, 3)]:
	sh = arc_prism(RW - 0.42, RW - 0.02, SA0, SA1, z - 0.06, z, T(HONEY))
	L.bevel(sh, 0.025, 2)
	cols = [("f7a8bf", MINT), (BUTTER, LILAC), ("b7e8d2", PINK), (LILAC, BUTTER), ("f7a8bf", MINT_D)]
	for k in range(n):
		a = SA0 + (SA1 - SA0) * (k + 0.5) / n
		rr = 0.1 + 0.025 * ((k + n) % 3)
		round_jar(polar(RW - 0.22, a, z), rr, cols[(k + n) % 5][0], cols[(k + n) % 5][1])
# shelf brackets as little round knobs
for z in (1.04, 1.54):
	for a in (SA0 + 0.04, SA1 - 0.04):
		blob(0.06, polar(RW - 0.08, a, z - 0.05), T(PINK))
# a pot on the right-hand window sill (behind the cauldron's steam)
for th, zc, rad in WINDOWS[:2]:
	potted(polar(RW - 0.12, th + 0.12, zc - rad - 0.04), 0.1, 0.16, BUTTER, 0.3, 5, int(th * 10))

# ------------------------------------------------------------------ floor plants and mushrooms
potted(polar(RW - 0.55, math.radians(170), 0.0), 0.3, 0.42, PINK, 1.1, 9, 3)
potted(polar(RW - 0.5, math.radians(126) - 0.02, 0.0), 0.2, 0.3, MINT, 0.7, 6, 4, leaf_col="7fcf9e")
potted(polar(RW - 0.65, math.radians(58), 0.0), 0.26, 0.36, LILAC, 0.95, 8, 5)
potted((TX + 0.95, TY - 1.15, 0), 0.22, 0.32, BUTTER, 0.8, 7, 6)
# a hanging pot with trailing round leaves
hp = Vector(polar(2.3, math.radians(70), 3.1))
L.tube([hp + Vector((0, 0, 0.3)), Vector(polar(2.45, math.radians(70), 4.7))], 0.012, T(LINE), seg=6)
L.lathe([(0, 0), (0.15, 0.02), (0.22, 0.2), (0.24, 0.3), (0, 0.3)], hp, T(PINK_L), seg=24)
for k in range(9):
	a = 2 * math.pi * k / 9
	for j in range(4):
		p = hp + Vector((0.22 * math.cos(a) * (1 + 0.15 * j), 0.22 * math.sin(a) * (1 + 0.15 * j), 0.25 - 0.22 * j - 0.05 * (k % 3)))
		blob(0.06, p, T([MINT_D, MINT][(j + k) % 2]), scale=(1, 1, 0.3), sub=1)
# little toadstools along the wall foot
for k in range(16):
	a = math.radians(RR.choice([RR.uniform(140, 160), RR.uniform(186, 230), RR.uniform(40, 66), RR.uniform(-60, -10)]))
	r = RW - RR.uniform(0.15, 0.4)
	s = RR.uniform(0.6, 1.2)
	p = polar(r, a, 0.0)
	L.lathe([(0, 0), (0.05 * s, 0), (0.04 * s, 0.16 * s), (0, 0.16 * s)], p, T(CREAM), seg=12)
	blob(0.1 * s, (p[0], p[1], 0.16 * s), T(RR.choice(["f08aa0", "f6a9bb", BUTTER, LILAC])), scale=(1, 1, 0.55), sub=2)
# round rug
RX, RY = 0.45, 1.45
for k, (rr, col) in enumerate([(1.25, LILAC), (1.0, CREAM), (0.78, MINT), (0.5, "f6a9bb"), (0.22, BUTTER)]):
	L.cyl(rr, 0.02 + 0.004 * k, (RX, RY, 0.0), T(col), seg=48).scale = (1, 0.85, 1)
# a basket of picked herbs by the rug
bx, by = -0.25, 2.2
L.lathe([(0, 0), (0.25, 0), (0.33, 0.25), (0.3, 0.27), (0, 0.24)], (bx, by, 0), T("e6b47a"), seg=32)
torus((bx, by, 0.4), (1, 0, 0), (0, 0, 1), 0.3, 0.025, T("d9a066"), n=24)
for k in range(10):
	a = RR.uniform(0, 6.28)
	blob(0.07, (bx + 0.15 * math.cos(a), by + 0.15 * math.sin(a), 0.3), T(RR.choice([MINT_D, MINT, LILAC, "f6a9bb"])), scale=(1, 1, 0.5), sub=1)

# ------------------------------------------------------------------ hanging herbs from the ribs
for k, deg in enumerate([150, 172, 196, 218, 245]):
	th = math.radians(deg)
	r, z = cap_point(0.32)
	top = polar(r * 0.94, th, z - 0.1)
	bot = (top[0], top[1], top[2] - 0.55)
	L.tube([top, bot], 0.008, T(LINE), seg=6)
	for j in range(6):
		a = 2 * math.pi * j / 6
		tip = (bot[0] + 0.1 * math.cos(a), bot[1] + 0.1 * math.sin(a), bot[2] - 0.32)
		L.tube([bot, tip], 0.012, T("9ad1a5"), seg=6)
		blob(0.045, tip, T([LILAC, BUTTER, "f6a9bb", MINT_D, LILAC][k]), scale=(1, 1, 1.4), sub=1)
	blob(0.04, bot, T(PINK))

# ------------------------------------------------------------------ paper lantern + strings of lights
LZC = 3.55
blob(0.42, (0, 0, LZC), E("fff1c2", 1.3), scale=(1, 1, 0.9))
for k in range(5):
	L.lathe([(0.0, 0), (0.43 * math.sin(math.pi * (k + 1) / 6), 0), (0.43 * math.sin(math.pi * (k + 1) / 6), 0.01), (0, 0.01)], (0, 0, LZC - 0.38 + 0.76 * (k + 1) / 6 - 0.02), E("f5d79a", 1.1), seg=40)
L.cyl(0.14, 0.08, (0, 0, LZC + 0.36), T(PINK), seg=20)
L.cyl(0.12, 0.06, (0, 0, LZC - 0.43), T(PINK), seg=20)
L.tube([(0, 0, LZC + 0.44), (0, 0, 5.2)], 0.015, T(LINE), seg=6)
L.point((0, 0, LZC), energy=900, color="ffe2b0", radius=0.45)
BULBS = [E(BUTTER, 3.0), E("ffc3d2", 3.0), E("c8ffe8", 3.0), E("e8d4ff", 3.0)]
for i in range(8):
	th = 2 * math.pi * i / 8 + 0.2
	if math.sin(th) < -0.6:
		continue   # the strands overhead of the camera would only be big blurs
	p0 = (0.15 * math.cos(th), 0.15 * math.sin(th), 5.05)
	p1 = polar(RW + 0.15, th, WH + 0.15)
	pts = catenary(p0, p1, 0.55, n=30)
	L.tube(pts, 0.008, T(LINE), seg=5)
	for j in range(3, 30, 3):
		blob(0.04, pts[j] - Vector((0, 0, 0.05)), BULBS[(i + j) % 4], sub=2)
# a swag around the wall top
pts = [polar(RW + 0.05, 2 * math.pi * i / 160, WH - 0.12 - 0.18 * abs(math.sin(i * math.pi / 10))) for i in range(161)]
L.tube(pts, 0.008, T(LINE), seg=5)
for j in range(5, 160, 5):
	blob(0.045, Vector(pts[j]) - Vector((0, 0, 0.04)), BULBS[j % 4], sub=1)

# ------------------------------------------------------------------ lights, camera
L.sun((-0.35, -0.75, -0.45), strength=4.0, color="fff3d6", angle=3)
L.area((0, -2.0, 3.2), (0.2, 0.8, 0.8), size=3.0, energy=250, color="fff0e0")
L.world("f4e6f0", 0.55)
cam = L.camera((-0.2, -3.3, 3.0), (0.0, 1.0, 1.7), lens=18, shift=(0.0, 0.04))
L.engine_eevee(samples=16 if PREVIEW else 48, transform="Standard")
sc = bpy.context.scene
sc.view_settings.look = "None"
sc.render.film_transparent = False

L.freestyle(thickness=1.4, color=LINE, crease=140)
fs = bpy.context.view_layer.freestyle_settings
ls = fs.linesets[0]
ls.select_crease = False
ls.select_border = False
ls.linestyle.alpha = 0.85

# compositor: a soft fog glow on the emissive lights
sc.use_nodes = True
nt = sc.node_tree
for n in list(nt.nodes):
	nt.nodes.remove(n)
rl = nt.nodes.new("CompositorNodeRLayers")
gl = nt.nodes.new("CompositorNodeGlare")
gl.glare_type = "FOG_GLOW"
try:
	gl.inputs["Threshold"].default_value = 1.05
	gl.inputs["Strength"].default_value = 0.6
	gl.inputs["Size"].default_value = 0.6
except Exception as ex:
	print("glare inputs:", ex)
co = nt.nodes.new("CompositorNodeComposite")
nt.links.new(rl.outputs["Image"], gl.inputs["Image"])
nt.links.new(gl.outputs["Image"], co.inputs["Image"])
print("OBJECTS", len(bpy.data.objects))
L.render()
