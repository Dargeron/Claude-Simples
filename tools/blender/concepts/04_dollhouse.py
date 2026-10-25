"""Concept 04: Dollhouse cutaway, isometric.

The whole cottage sliced open like a toy dollhouse and floating on a soft
background: attic glasshouse, shop and hearth floor, cellar dug into a slab of
layered earth, and a slice of garden. Orthographic camera at a classic
isometric angle, Cycles with a bright sky for soft AO-like shading.

  xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
	--python tools/blender/concepts/04_dollhouse.py -- out.png 1600 [preview]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import lib as L

PREVIEW = len(L.ARGS) > 2 and L.ARGS[2]
RR = random.Random(4)
L.reset()

# ---------------------------------------------------------------- palette
CREAM = "f6e9cf"      # plaster
BRICK = "d4724a"      # wall core, chimney, pots
WOOD = "c98d52"       # honey wood
DWOOD = "8a5634"      # beams, frames
GRASS = "8cc63f"
LEAF = "5fae46"
TEAL = "2fb7a4"       # brew, accents
MUSTARD = "f2b641"
CORAL = "ec6d5b"
STONE = "c9bcaa"
BG = "cfe7e1"

_mc = {}


def m(col, rough=0.6, **kw):
	k = (col, rough, tuple(sorted(kw.items())))
	if k not in _mc:
		_mc[k] = L.lit(col, rough=rough, **kw)
		_mc[k].diffuse_color = L.lin(col)
	return _mc[k]


def bx(x0, x1, y0, y1, z0, z1, c, r=0.0):
	mm = m(c) if isinstance(c, str) else c
	return L.box((x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), mm, round_=r)


def rects_minus(a0, a1, c0, c1, holes):
	"""Cover [a0,a1]x[c0,c1] minus hole rects (ha0, ha1, hc0, hc1)."""
	cuts = sorted(set([a0, a1] + [h[0] for h in holes] + [h[1] for h in holes]))
	cuts = [c for c in cuts if a0 <= c <= a1]
	out = []
	for s, e in zip(cuts, cuts[1:]):
		mid = (s + e) / 2
		hs = sorted([h for h in holes if h[0] < mid < h[1]], key=lambda h: h[2])
		cur = c0
		for h in hs:
			if h[2] > cur:
				out.append((s, e, cur, h[2]))
			cur = max(cur, h[3])
		if cur < c1:
			out.append((s, e, cur, c1))
	return out


def wall_y(x0, x1, y0, y1, z0, z1, holes, c):
	"""Wall running along Y (thickness x0..x1), holes = (y0, y1, z0, z1)."""
	for a, b, p, q in rects_minus(y0, y1, z0, z1, holes):
		bx(x0, x1, a, b, p, q, c)


def wall_x(y0, y1, x0, x1, z0, z1, holes, c):
	"""Wall running along X (thickness y0..y1), holes = (x0, x1, z0, z1)."""
	for a, b, p, q in rects_minus(x0, x1, z0, z1, holes):
		bx(a, b, y0, y1, p, q, c)


def slab(x0, x1, y0, y1, z0, z1, holes, c):
	"""Horizontal slab with holes (hx0, hx1, hy0, hy1)."""
	for a, b, p, q in rects_minus(x0, x1, y0, y1, holes):
		bx(a, b, p, q, z0, z1, c)


def ico(r, loc, c, scale=(1, 1, 1), sub=1, rot=(0, 0, 0)):
	o = L.sphere(r, loc, m(c) if isinstance(c, str) else c, scale=scale, sub=sub)
	o.rotation_euler = rot
	if sub <= 1:
		for p in o.data.polygons:
			p.use_smooth = False
	return o


# ---------------------------------------------------------------- dimensions
W, D = 6.0, 4.2
T = 0.3                 # wall thickness
F0 = 0.3                # main floor top
F1 = 4.1                # main ceiling / attic floor bottom
A0 = 4.35               # attic floor top
KNEE = 4.85
RIDGE = 6.9
C0 = -3.0              # cellar floor top
GX0, GY1 = -5.4, 6.6    # garden extents

# ---------------------------------------------------------------- earth slab
LAYERS = [(-0.12, 0.0, GRASS), (-0.8, -0.12, "8b5a3a"), (-1.7, -0.8, "b8703f"), (-2.6, -1.7, "7a4b31"), (-3.6, -2.6, "5c3a29")]


def earth(x0, x1, y0, y1, grass=True):
	for z0, z1, c in LAYERS:
		if c == GRASS and not grass:
			continue
		bx(x0, x1, y0, y1, z0, z1, c)


earth(GX0, 0, 0, GY1)
earth(0, W, D, GY1)
bx(0, W, 0, D, -3.6, C0 - 0.25, "5c3a29")
bx(0, W, 0, D, C0 - 0.25, C0 - 0.1, "7a4b31")
# grass lip so the slab reads as a tile
for i in range(40):
	x = RR.uniform(GX0 + 0.1, -0.1)
	ico(RR.uniform(0.05, 0.12), (x, -0.02, RR.uniform(-0.3, -2.9)), RR.choice(["d9cbb4", "a89a87", "e3d6bf"]), scale=(1, 0.5, 0.8))
for i in range(14):
	y = RR.uniform(D + 0.1, GY1 - 0.1)
	ico(RR.uniform(0.05, 0.12), (W + 0.02, y, RR.uniform(-0.3, -3.0)), RR.choice(["d9cbb4", "a89a87"]), scale=(0.5, 1, 0.8))
# tree roots through the soil face
for k in range(4):
	x = -3.9 + k * 0.35
	pts = [(x, -0.02, -0.12)]
	for j in range(1, 6):
		pts.append((x + RR.uniform(-0.3, 0.3) + (k - 1.5) * 0.15 * j, -0.02, -0.12 - j * 0.32))
	L.tube(pts, 0.07, m("c79a63"), r_end=0.02, seg=6, name="root")

# ---------------------------------------------------------------- cellar
CS = "b5a58f"
bx(0, W, 0, D, C0 - 0.1, C0, "a99a85")
for i in range(12):
	for j in range(8):
		x, y = i * 0.5, j * 0.5
		bx(x + 0.02, x + 0.48, y + 0.02, y + 0.48, C0, C0 + 0.03, RR.choice(["c8baa3", "bfb099", "d1c4ae"]))
wall_y(0, T, 0, D, C0, 0.0, [], CS)
wall_x(D - T, D, 0, W, C0, 0.0, [], CS)
# stone courses on the cellar walls
for z in [C0 + 0.5 * k for k in range(1, 6)]:
	bx(T, T + 0.02, 0, D - T, z - 0.02, z, "9d8e79")
	bx(T, W, D - T - 0.02, D - T, z - 0.02, z, "9d8e79")
# barrels
def barrel(loc, s=1.0, lying=False):
	x, y, z = loc
	prof = [(0, 0), (0.3, 0), (0.36, 0.2), (0.38, 0.4), (0.36, 0.6), (0.3, 0.8), (0, 0.8)]
	rot = (0, math.pi / 2, 0) if lying else (0, 0, 0)
	L.lathe([(r * s, h * s) for r, h in prof], loc, m(WOOD), seg=18, rot=rot, name="barrel")
	for hz in (0.12, 0.68):
		hr = 0.33 * s
		if lying:
			L.lathe([(0, 0), (hr + 0.02, 0), (hr + 0.02, 0.05 * s), (0, 0.05 * s)], (x + hz * s, y, z), m("4d4a4a", 0.4), seg=18, rot=rot)
		else:
			L.lathe([(0, 0), (hr + 0.02, 0), (hr + 0.02, 0.05 * s), (0, 0.05 * s)], (x, y, z + hz * s), m("4d4a4a", 0.4), seg=18)


barrel((3.55, 3.35, C0), 1.3)
barrel((4.5, 3.4, C0), 1.3)
bx(1.45, 1.55, 2.9, 3.8, C0, C0 + 0.25, DWOOD)
bx(2.65, 2.75, 2.9, 3.8, C0, C0 + 0.25, DWOOD)
barrel((1.6, 3.35, C0 + 0.52), 1.4, lying=True)
L.cyl(0.04, 0.15, (1.57, 3.35, C0 + 0.52), m("8a8a8a", 0.3), rot=(0, -math.pi / 2, 0))
# mushroom rack against the left wall
for k, z in enumerate([C0 + 0.35, C0 + 1.0, C0 + 1.65]):
	bx(T + 0.05, T + 0.9, 0.5, 2.6, z, z + 0.06, DWOOD)
	bx(T + 0.08, T + 0.87, 0.55, 2.55, z + 0.06, z + 0.16, "5a3c2a")
	for i in range(18):
		mx, my = RR.uniform(T + 0.2, T + 0.78), RR.uniform(0.65, 2.45)
		cap = RR.choice(["f1e4c8", "e8d2a6", "d98b5f", "f2efe6"]) if k != 1 else RR.choice(["e94f3f", "f1e4c8"])
		h = RR.uniform(0.08, 0.16)
		L.cyl(0.025, h, (mx, my, z + 0.16), m("f4ecd8"), seg=8)
		L.lathe([(0, 0), (0.08, 0.0), (0.07, 0.04), (0.035, 0.07), (0, 0.075)], (mx, my, z + 0.16 + h - 0.01), m(cap), seg=12, scale=(1.2, 1.2, 1.2) if RR.random() < 0.3 else (1, 1, 1))
for y in (0.5, 2.55):
	bx(T + 0.05, T + 0.12, y, y + 0.06, C0, C0 + 1.9, DWOOD)
	bx(T + 0.83, T + 0.9, y, y + 0.06, C0, C0 + 1.9, DWOOD)
# fermenting crock
cx, cy = 2.6, 1.6
L.lathe([(0, 0), (0.38, 0), (0.5, 0.25), (0.52, 0.55), (0.42, 0.85), (0.3, 0.92), (0.32, 0.98), (0, 0.98)], (cx, cy, C0), m("9a5a32", 0.25, coat=0.6), seg=24)
L.lathe([(0, 0), (0.42, 0), (0.42, 0.05), (0.05, 0.12), (0, 0.12)], (cx, cy, C0 + 0.95), m(CREAM), seg=16)
L.lathe([(0, 0), (0.335, 0), (0.335, 0.04), (0, 0.04)], (cx, cy, C0 + 0.93), m(CORAL), seg=16)
for b in range(5):
	ico(0.04, (cx + RR.uniform(-0.2, 0.2), cy - 0.32, C0 + 1.1 + b * 0.12), m("e6f0d8", 0.2, transmission=0.0), sub=2)
# preserves shelf on the back wall
bx(3.2, 5.6, D - T - 0.4, D - T, C0 + 1.5, C0 + 1.56, DWOOD)
bx(3.2, 5.6, D - T - 0.4, D - T, C0 + 2.2, C0 + 2.26, DWOOD)
GL = L.glass("e8f4ef", opacity=0.2)
for i in range(7):
	for zz in (C0 + 1.56, C0 + 2.26):
		x = 3.4 + i * 0.32
		L.jar((x, D - T - 0.22, zz), GL, m(RR.choice([CORAL, MUSTARD, "9b5aa8", LEAF, "e2884a"])), m(WOOD), r=0.1, h=0.3)
# crates and root sacks
bx(4.4, 5.2, 1.9, 2.7, C0, C0 + 0.55, WOOD, 0.03)
bx(4.5, 5.1, 2.0, 2.6, C0 + 0.55, C0 + 0.56, "6f452c")
for i in range(9):
	ico(0.11, (4.55 + RR.uniform(0, 0.5), 2.05 + RR.uniform(0, 0.5), C0 + 0.62), RR.choice(["c7934f", "a8643d", "d9a85e"]), scale=(1.2, 1, 0.8))
for sx, sy in ((5.55, 2.95), (5.6, 2.2)):
	L.lathe([(0, 0), (0.3, 0), (0.36, 0.3), (0.3, 0.6), (0.15, 0.72), (0.2, 0.8), (0, 0.8)], (sx, sy, C0), m("d8c39a", 0.9), seg=14)
# hanging lantern
L.tube([(3.6, 2.6, 0.0), (3.6, 2.6, -0.6)], 0.012, m("333333"))
L.lathe([(0, 0), (0.12, 0), (0.12, 0.25), (0.08, 0.3), (0, 0.33)], (3.6, 2.6, -0.95), m("ffd27a", emission=6.0), seg=8)
L.point((3.6, 2.6, -0.85), 80, "ffb860", 0.15)
# ladder down from the trapdoor
def ladder(p0, p1, width=0.6, rungs=8, axis="x"):
	p0, p1 = Vector(p0), Vector(p1)
	off = Vector((width / 2, 0, 0)) if axis == "x" else Vector((0, width / 2, 0))
	for s in (-1, 1):
		L.tube([p0 + off * s, p1 + off * s], 0.04, m(DWOOD), seg=6)
	for k in range(1, rungs):
		t = k / rungs
		p = p0.lerp(p1, t)
		L.tube([p - off, p + off], 0.028, m(WOOD), seg=6)


ladder((5.25, 1.25, C0), (5.25, 0.95, 0.9), rungs=11)

# ---------------------------------------------------------------- main floor
# floor slab with planks and the trapdoor hole
TD = (4.85, 5.65, 0.45, 1.35)
LD = (2.35, 3.15, 3.0, 3.9)
slab(0, W, 0, D, 0.0, F0 - 0.04, [TD], "b98049")
for i in range(20):
	x = i * 0.3
	c = RR.choice(["d39a5c", "c98d52", "dca468"])
	for a, b, p, q in rects_minus(x + 0.01, x + 0.29, 0, D, [TD]):
		bx(a, b, p, q, F0 - 0.04, F0, c)
# beam ends on the cut face (cellar ceiling)
for x in (0.9, 2.2, 3.5, 4.6):
	bx(x - 0.12, x + 0.12, 0, D - T, -0.28, 0.0, DWOOD)
# trapdoor lid, open
bx(TD[0], TD[1], TD[3], TD[3] + 0.06, F0, F0 + 0.9, "a8703f")
bx(TD[0] + 0.05, TD[1] - 0.05, TD[3] - 0.02, TD[3], F0 + 0.1, F0 + 0.16, DWOOD)
# walls: brick core with plaster skins, so the cut ends show a sandwich
DOOR = (0.4, 1.45, F0, F0 + 2.3)
WIN = (1.0, 2.1, F0 + 1.2, F0 + 2.4)
for (a, b), c in (((0, 0.05), "fbf3e3"), ((0.05, T - 0.05), BRICK), ((T - 0.05, T), CREAM)):
	wall_y(a, b, 0, D - T, F0, F1, [DOOR], c)
	wall_x(D - b, D - a, 0, W, F0, F1, [WIN], c)
# foundation plinth
bx(-0.1, 0.0, 0.0, D + 0.1, -0.05, F0, STONE)
bx(0.0, W, D, D + 0.1, -0.05, F0, STONE)
# timber frames (interior)
bx(T, T + 0.08, DOOR[0] - 0.1, DOOR[0], F0, DOOR[3] + 0.1, DWOOD)
bx(T, T + 0.08, DOOR[1], DOOR[1] + 0.1, F0, DOOR[3] + 0.1, DWOOD)
bx(T, T + 0.08, DOOR[0] - 0.1, DOOR[1] + 0.1, DOOR[3], DOOR[3] + 0.12, DWOOD)
bx(T, T + 0.08, 0, D - T, F1 - 0.18, F1, DWOOD)
bx(0, W, D - T - 0.08, D - T, F1 - 0.18, F1, DWOOD)
bx(T, T + 0.1, D - T - 0.1, D - T, F0, F1, DWOOD)
for x in (3.0, W - 0.12):
	bx(x, x + 0.12, D - T - 0.08, D - T, F0, F1, DWOOD)
# window in the back wall: frame, glass, sill plants
wx = (WIN[0] + WIN[1]) / 2
bx(WIN[0] - 0.08, WIN[1] + 0.08, D - T - 0.14, D - T + 0.02, WIN[2] - 0.08, WIN[2], WOOD)
bx(WIN[0], WIN[1], D - 0.17, D - 0.13, WIN[2], WIN[3], GL)
bx(wx - 0.03, wx + 0.03, D - 0.19, D - 0.11, WIN[2], WIN[3], DWOOD)
bx(WIN[0], WIN[1], D - 0.19, D - 0.11, (WIN[2] + WIN[3]) / 2 - 0.03, (WIN[2] + WIN[3]) / 2 + 0.03, DWOOD)
bx(WIN[0] - 0.08, WIN[1] + 0.08, D - T - 0.06, D - T, WIN[3], WIN[3] + 0.08, WOOD)
for i, x in enumerate((WIN[0] + 0.2, wx + 0.25)):
	t = L.pot((x, D - T - 0.08, WIN[2]), m(BRICK), r=0.09, h=0.15, soil_mat=m("5a3c2a"))
	ico(0.12, (x, D - T - 0.08, t[2] + 0.1), m([LEAF, "7bc653"][i]), scale=(1, 1, 1.2), sub=1)
# door leaf, swung open inward against the front
door = L.box((0.08, 1.0, 2.25), (T + 0.5, DOOR[0] - 0.02, F0 + 1.13), m(TEAL), name="door")
door.rotation_euler = (0, 0, math.radians(84))
for zz in (0.5, 1.7):
	bx(T + 0.08, T + 0.9, DOOR[0] - 0.07, DOOR[0] - 0.03, F0 + zz, F0 + zz + 0.08, "2b2b2b")
ico(0.045, (T + 0.8, DOOR[0] - 0.12, F0 + 1.1), m(MUSTARD, 0.3, metal=0.8), sub=2)

# hearth with chimney (back wall, right half: the focal point)
HX0, HX1 = 3.35, 5.45
HM = (HX0 + HX1) / 2
bx(HX0 - 0.1, HX1 + 0.1, D - T - 0.85, D - T, F0, F0 + 0.12, "a89a87")
bx(HX0, HX0 + 0.35, D - T - 0.7, D - T, F0, F0 + 1.8, STONE, 0.03)
bx(HX1 - 0.35, HX1, D - T - 0.7, D - T, F0, F0 + 1.8, STONE, 0.03)
bx(HX0 + 0.35, HX1 - 0.35, D - T - 0.12, D - T, F0, F0 + 1.8, "3b2f2a")
bx(HX0 - 0.12, HX1 + 0.12, D - T - 0.8, D - T, F0 + 1.8, F0 + 1.96, WOOD, 0.03)
bx(HX0 + 0.12, HX1 - 0.12, D - T - 0.55, D - T, F0 + 1.96, F1, STONE)
for i in range(6):
	z = F0 + 0.2 + i * 0.28
	bx(HX0 - 0.01, HX0 + 0.36, D - T - 0.71, D - T - 0.69, z, z + 0.02, "a89a87")
	bx(HX1 - 0.36, HX1 + 0.01, D - T - 0.71, D - T - 0.69, z, z + 0.02, "a89a87")
for i in range(4):
	z = F0 + 2.25 + i * 0.4
	bx(HX0 + 0.11, HX1 - 0.11, D - T - 0.56, D - T - 0.54, z, z + 0.02, "a89a87")
# logs and fire
for i in range(2):
	L.tube([(HM - 0.35, D - T - 0.4 + 0.08 * i, F0 + 0.18 + 0.1 * i), (HM + 0.35, D - T - 0.35 - 0.05 * i, F0 + 0.18)], 0.08, m("7a4a2a"), seg=7)
L.flame((HM, D - T - 0.42, F0 + 0.12), m("ff8a2a", emission=8.0), m("ffe27a", emission=12.0), s=1.1, seed=2)
L.point((HM, D - T - 0.75, F0 + 0.6), 160, "ff9a40", 0.3)
# cauldron with glowing brew, bubbles and toy steam puffs
BREW = L.lit("35d6b8", rough=0.2, emission=3.0, name="brew")
top = L.cauldron((HM, D - T - 0.85, F0), m("3c3a40", 0.45), BREW, s=0.68)
for i in range(8):
	a = RR.uniform(0, 6.28)
	r = RR.uniform(0, 0.28)
	ico(RR.uniform(0.03, 0.07), (top[0] + r * math.cos(a), top[1] + r * math.sin(a), top[2]), m("8ff0d8", 0.2, emission=1.0), sub=2)
for i, (dx, dz, r) in enumerate(((0.0, 0.3, 0.17), (0.14, 0.55, 0.22), (-0.04, 0.9, 0.26), (0.16, 1.25, 0.2))):
	ico(r, (top[0] + dx - 0.1, top[1] + 0.05, top[2] + dz), m("c9f5e6", 0.9, emission=0.25), sub=2)
L.tube([(top[0] - 0.1, top[1] - 0.1, top[2] - 0.1), (top[0] - 0.45, top[1] - 0.5, top[2] + 0.55)], 0.03, m(WOOD), seg=6)
L.point((top[0], top[1] - 0.1, top[2] + 0.3), 30, "6ff0d0", 0.2)
# mantel things
for i, x in enumerate((HX0 + 0.15, HX0 + 0.45, HX1 - 0.45, HX1 - 0.15)):
	L.jar((x, D - T - 0.4, F0 + 1.96), GL, m([CORAL, MUSTARD, LEAF, "9b5aa8"][i]), m(WOOD), r=0.09, h=0.28)
L.candle((HM - 0.1, D - T - 0.4, F0 + 1.96), m("fff4e0"), m("ffd27a", emission=8.0), h=0.2)
L.candle((HM + 0.08, D - T - 0.45, F0 + 1.96), m("fff4e0"), m("ffd27a", emission=8.0), h=0.14)
# woodpile beside the hearth
for i in range(3):
	for j in range(3 - i):
		L.cyl(0.1, 0.6, (HX1 + 0.12, D - T - 0.75 + j * 0.21 + i * 0.1, F0 + 0.1 + i * 0.18), m(RR.choice(["9a6038", "b0743f"])), rot=(0, math.pi / 2, 0), seg=8)

# tall shelves on the left wall
SY0, SY1 = 1.85, 3.75
bx(T, T + 0.45, SY0 - 0.06, SY0, F0, F0 + 2.9, DWOOD)
bx(T, T + 0.45, SY1, SY1 + 0.06, F0, F0 + 2.9, DWOOD)
bx(T, T + 0.45, SY0, SY1, F0, F0 + 0.7, "b07a45")
for i in range(2):
	y = SY0 + 0.1 + i * 0.95
	bx(T + 0.45, T + 0.47, y, y + 0.85, F0 + 0.1, F0 + 0.6, WOOD)
	ico(0.03, (T + 0.49, y + 0.7, F0 + 0.35), m(MUSTARD, 0.3, metal=0.8), sub=2)
cols = [CORAL, MUSTARD, LEAF, "9b5aa8", TEAL, "e2884a", "4a7fc1"]
for row, z in enumerate((F0 + 0.7, F0 + 1.3, F0 + 1.9, F0 + 2.5)):
	bx(T, T + 0.45, SY0, SY1, z, z + 0.06, WOOD)
	y = SY0 + 0.15
	while y < SY1 - 0.15:
		k = RR.random()
		if k < 0.45:
			L.jar((T + 0.22, y, z + 0.06), GL, m(RR.choice(cols)), m(WOOD), r=0.1, h=RR.uniform(0.25, 0.4))
			y += 0.25
		elif k < 0.8:
			L.bottle((T + 0.22, y, z + 0.06), GL, m(RR.choice(cols), emission=0.4), m(WOOD), s=RR.uniform(0.6, 0.85))
			y += 0.25
		else:
			for b in range(3):
				bx(T + 0.05, T + 0.38, y - 0.05 + b * 0.09, y + 0.03 + b * 0.09, z + 0.06, z + 0.06 + RR.uniform(0.3, 0.42), RR.choice([CORAL, "4a7fc1", LEAF, MUSTARD]))
			y += 0.32

# worktable
TX, TY, TH = 3.35, 1.55, F0 + 1.0
bx(TX - 0.95, TX + 0.95, TY - 0.5, TY + 0.5, TH - 0.08, TH, WOOD, 0.03)
for sx in (-0.85, 0.85):
	for sy in (-0.4, 0.4):
		bx(TX + sx - 0.06, TX + sx + 0.06, TY + sy - 0.06, TY + sy + 0.06, F0, TH - 0.08, DWOOD)
bx(TX - 0.85, TX + 0.85, TY - 0.4, TY + 0.4, F0 + 0.25, F0 + 0.3, DWOOD)
for i in range(3):
	L.lathe([(0, 0), (0.18, 0), (0.22, 0.22), (0, 0.22)], (TX - 0.5 + i * 0.5, TY, F0 + 0.3), m("c9a66b", 0.9), seg=12)
	ico(0.13, (TX - 0.5 + i * 0.5, TY, F0 + 0.52), m(RR.choice([MUSTARD, LEAF, "b56db0"])), scale=(1.2, 1.2, 0.5), sub=1)
L.lathe([(0, 0), (0.14, 0), (0.17, 0.12), (0.16, 0.15), (0.12, 0.1), (0, 0.1)], (TX - 0.6, TY + 0.2, TH), m("a9a39a"), seg=16)
L.tube([(TX - 0.6, TY + 0.2, TH + 0.08), (TX - 0.5, TY + 0.25, TH + 0.35)], 0.025, m("8b8378"), seg=6)
bx(TX - 0.35, TX + 0.25, TY - 0.4, TY + 0.0, TH, TH + 0.04, "d9a868", 0.01)
for i in range(6):
	L.leaf(0.18, 0.06, (TX - 0.25 + i * 0.08, TY - 0.3 + RR.uniform(0, 0.15), TH + 0.05), (0, 0, RR.uniform(0, 6)), m(LEAF))
bx(TX - 0.3, TX - 0.24, TY - 0.35, TY - 0.05, TH + 0.04, TH + 0.06, "cccccc")
bx(TX + 0.2, TX + 0.75, TY + 0.05, TY + 0.45, TH, TH + 0.04, "7a2e2a", 0.01)
bx(TX + 0.23, TX + 0.47, TY + 0.08, TY + 0.42, TH + 0.04, TH + 0.07, "fdf6e3")
bx(TX + 0.48, TX + 0.72, TY + 0.08, TY + 0.42, TH + 0.04, TH + 0.07, "fdf6e3")
L.leaf(0.12, 0.04, (TX + 0.3, TY + 0.25, TH + 0.075), (0, 0, 0.3), m("4f9e3f"))
L.cyl(0.02, 0.4, (TX + 0.75, TY - 0.25, TH), m(MUSTARD, 0.3, metal=0.9))
L.tube([(TX + 0.55, TY - 0.25, TH + 0.4), (TX + 0.95, TY - 0.25, TH + 0.4)], 0.012, m(MUSTARD, 0.3, metal=0.9), seg=6)
for sx in (0.55, 0.95):
	L.lathe([(0, 0), (0.1, 0.0), (0.12, 0.04), (0, 0.04)], (TX + sx, TY - 0.25, TH + 0.2), m(MUSTARD, 0.3, metal=0.9), seg=14)
L.bottle((TX + 0.05, TY + 0.3, TH), GL, m(CORAL, emission=0.5), m(WOOD), s=0.6)
L.bottle((TX - 0.15, TY + 0.35, TH), GL, m(TEAL, emission=0.5), m(WOOD), s=0.5)
L.candle((TX - 0.85, TY - 0.35, TH), m("fff4e0"), m("ffd27a", emission=8.0), h=0.22)
# stool and rug
L.cyl(0.2, 0.05, (TX + 0.3, TY - 0.95, F0 + 0.65), m(WOOD))
for a in (0.5, 2.6, 4.7):
	L.tube([(TX + 0.3 + 0.12 * math.cos(a), TY - 0.95 + 0.12 * math.sin(a), F0 + 0.65), (TX + 0.3 + 0.2 * math.cos(a), TY - 0.95 + 0.2 * math.sin(a), F0)], 0.03, m(DWOOD), seg=6)
L.cyl(1.2, 0.02, (TX + 0.3, TY + 0.4, F0), m(MUSTARD, 0.95), seg=40)
L.cyl(0.95, 0.025, (TX + 0.3, TY + 0.4, F0), m(CORAL, 0.95), seg=40)
L.cyl(0.65, 0.03, (TX + 0.3, TY + 0.4, F0), m(MUSTARD, 0.95), seg=40)

# shop counter, bell, goods; the waiting villager
CX0, CX1 = 1.55, 2.0
bx(CX0, CX1, 0.0, 1.75, F0, F0 + 1.05, "b07a45", 0.02)
bx(CX0 - 0.1, CX1 + 0.05, -0.05, 1.8, F0 + 1.05, F0 + 1.12, WOOD, 0.02)
for y in (0.4, 1.25):
	bx(CX0 - 0.02, CX0, y - 0.3, y + 0.3, F0 + 0.15, F0 + 0.9, "c98d52")
L.lathe([(0, 0), (0.08, 0), (0.07, 0.06), (0.04, 0.12), (0, 0.14)], (1.77, 1.5, F0 + 1.12), m(MUSTARD, 0.25, metal=0.9), seg=14)
for i, c in enumerate((CORAL, TEAL, "9b5aa8")):
	L.bottle((1.77, 0.25 + i * 0.22, F0 + 1.12), GL, m(c, emission=0.5), m(WOOD), s=0.5)
L.lathe([(0, 0), (0.17, 0), (0.21, 0.15), (0, 0.15)], (1.75, 1.08, F0 + 1.12), m("c9a66b", 0.9), seg=14)
for i in range(5):
	ico(0.06, (1.75 + RR.uniform(-0.09, 0.09), 1.08 + RR.uniform(-0.09, 0.09), F0 + 1.3), m(CORAL), sub=2)


def capsule_person(x, y, z, body, head="f2c9a0", hat=None, s=1.0, face=0.0):
	L.lathe([(0, 0), (0.24 * s, 0.0), (0.3 * s, 0.25 * s), (0.28 * s, 0.85 * s), (0.18 * s, 1.08 * s), (0, 1.12 * s)], (x, y, z), m(body), seg=24)
	ico(0.2 * s, (x, y, z + 1.3 * s), m(head), sub=3)
	if hat:
		L.lathe([(0, 0), (0.3 * s, 0), (0.3 * s, 0.03 * s), (0.15 * s, 0.05 * s), (0.12 * s, 0.25 * s), (0, 0.27 * s)], (x, y, z + 1.42 * s), m(hat), seg=20)
	for sd in (-1, 1):
		ex = x + 0.17 * s * math.cos(face) - sd * 0.07 * s * math.sin(face)
		ey = y + 0.17 * s * math.sin(face) + sd * 0.07 * s * math.cos(face)
		ico(0.025 * s, (ex, ey, z + 1.33 * s), m("2b2320"), sub=2)


capsule_person(0.95, 0.95, F0, "4a7fc1", hat=CORAL, face=0.0)
L.lathe([(0, 0), (0.15, 0), (0.18, 0.18), (0, 0.18)], (0.98, 0.6, F0 + 0.55), m("c9a66b", 0.9), seg=12)
L.tube([(0.85, 0.6, F0 + 0.72), (0.98, 0.6, F0 + 0.95), (1.11, 0.6, F0 + 0.72)], 0.015, m("8b6a3a"), seg=6)
# the herbalist, stirring
capsule_person(HM - 0.55, 2.35, F0, LEAF, head="d9a77f", hat=MUSTARD, face=math.radians(60))
L.lathe([(0, 0), (0.305, 0.0), (0.31, 0.25), (0.29, 0.75), (0, 0.75)], (HM - 0.55, 2.35, F0 + 0.05), m(CREAM), seg=24)

# cat on a cushion by the hearth
cxx, cyy = 5.55, 2.3
L.cyl(0.36, 0.08, (cxx, cyy, F0), m(CORAL, 0.95), seg=20)
ico(0.25, (cxx, cyy, F0 + 0.25), m("3a3540"), scale=(0.9, 1.4, 0.75), sub=2)
ico(0.15, (cxx - 0.05, cyy - 0.3, F0 + 0.4), m("3a3540"), sub=2)
for sd in (-1, 1):
	L.cyl(0.05, 0.12, (cxx - 0.05 + sd * 0.08, cyy - 0.32, F0 + 0.5), m("3a3540"), r2=0.0, seg=6)
L.tube([(cxx, cyy + 0.3, F0 + 0.18), (cxx - 0.25, cyy + 0.4, F0 + 0.12), (cxx - 0.4, cyy + 0.2, F0 + 0.1)], 0.045, m("3a3540"), seg=6)

# hanging herb bundles from a beam near the front
L.tube([(2.3, 0.7, F1 - 0.15), (4.6, 0.7, F1 - 0.15)], 0.05, m(DWOOD), seg=6)
for i in range(7):
	x = 2.45 + i * 0.33
	L.tube([(x, 0.7, F1 - 0.15), (x, 0.7, F1 - 0.4)], 0.008, m("8b6a3a"), seg=4)
	L.lathe([(0, 0.45), (0.05, 0.43), (0.1, 0.18), (0.05, 0.0), (0, 0)], (x, 0.7, F1 - 0.85), m(RR.choice([LEAF, "8fb35a", MUSTARD, "b56db0", "6c9a4a"]), 0.9), seg=10)
# floor clutter: basket, broom, potted plants
L.lathe([(0, 0), (0.25, 0), (0.3, 0.3), (0, 0.3)], (2.3, 3.45, F0), m("c9a66b", 0.9), seg=14)
for i in range(6):
	ico(0.09, (2.3 + RR.uniform(-0.15, 0.15), 3.45 + RR.uniform(-0.15, 0.15), F0 + 0.35), m(RR.choice([MUSTARD, "e2884a", "b56db0"])), sub=1)
L.tube([(5.8, 0.25, F0), (5.7, 0.4, F0 + 1.5)], 0.025, m(WOOD), seg=6)
L.lathe([(0, 0), (0.18, 0), (0.1, 0.4), (0, 0.42)], (5.82, 0.22, F0), m(MUSTARD, 0.9), seg=10)
for i, (px, py) in enumerate(((0.75, 1.75), (2.0, 2.4))):
	t = L.pot((px, py, F0), m(BRICK), r=0.22, h=0.35, soil_mat=m("5a3c2a"))
	L.plant(t, m("5fae46"), m("4f8a3a"), m([MUSTARD, "b56db0"][i]), height=0.9, stems=4, leaf_len=0.25, seed=10 + i)
# shop sign outside the door
L.tube([(0.0, 0.15, F0 + 2.75), (-1.1, 0.15, F0 + 2.75)], 0.03, m("2b2b2b"), seg=6)
bx(-1.0, -0.2, 0.12, 0.18, F0 + 2.0, F0 + 2.62, WOOD, 0.02)
L.lathe([(0, 0), (0.14, 0), (0.17, 0.12), (0, 0.12)], (-0.6, 0.11, F0 + 2.22), m(TEAL), seg=14, rot=(math.pi / 2, 0, 0))
# ladder up to the attic
ladder((2.75, 2.85, F0), (2.75, 3.6, A0 + 0.6), rungs=14)

# ---------------------------------------------------------------- attic glasshouse
slab(0, W, 0, D, F1, A0 - 0.04, [LD], "b98049")
for i in range(20):
	x = i * 0.3
	c = RR.choice(["d9c08f", "cfb07a", "e0c999"])
	for a, b, p, q in rects_minus(x + 0.01, x + 0.29, 0, D, [LD]):
		bx(a, b, p, q, A0 - 0.04, A0, c)
# eaves trim around the floor edge (the cut shows it)
bx(-0.15, W, -0.15, 0.0, F1 - 0.05, A0, DWOOD)
bx(-0.15, 0.0, 0.0, D + 0.15, F1 - 0.05, A0, DWOOD)
bx(0, W, D, D + 0.15, F1 - 0.05, A0, DWOOD)
# knee walls
wall_y(0, 0.15, 0, D, A0, KNEE, [], WOOD)
wall_x(D - 0.15, D, 0, W, A0, KNEE, [], WOOD)
for y in [0.5 * k for k in range(1, 10)]:
	bx(0.15, 0.17, y - 0.01, y + 0.01, A0, KNEE, DWOOD)
# roof: back slope glazed, left gable glazed, front slope only rafters
GR = L.glass("dff3ff", opacity=0.08, name="roofglass")
slope_len = math.hypot(D / 2, RIDGE - KNEE)
ang = math.atan2(RIDGE - KNEE, D / 2)
L.box((W, slope_len, 0.03), (W / 2, D * 0.75, (KNEE + RIDGE) / 2), GR, rot=(ang, 0, 0))
for x in [0.0, 1.5, 3.0, 4.5, W - 0.05]:
	L.box((0.1, slope_len + 0.2, 0.14), (min(max(x, 0.05), W - 0.05), D * 0.75, (KNEE + RIDGE) / 2 + 0.05), m("f7f2e8"), rot=(ang, 0, 0))
for k in (1, 2):
	f = k / 3
	L.box((W, 0.06, 0.08), (W / 2, D - f * D / 2, KNEE + f * (RIDGE - KNEE) + 0.08), m("f7f2e8"), rot=(ang, 0, 0))
L.box((0.1, slope_len + 0.2, 0.14), (0.05, D * 0.25, (KNEE + RIDGE) / 2 + 0.05), m("f7f2e8"), rot=(-ang, 0, 0))
bx(0, W, D / 2 - 0.08, D / 2 + 0.08, RIDGE - 0.02, RIDGE + 0.2, "f7f2e8")
# gable glass triangle at x = 0
gm = bpy.data.meshes.new("gable")
gm.from_pydata([(0.06, 0, KNEE), (0.06, D, KNEE), (0.06, D / 2, RIDGE)], [], [(0, 1, 2)])
L._obj("gable", gm, GR)
L.tube([(0.06, D / 2, KNEE), (0.06, D / 2, RIDGE)], 0.04, m("f7f2e8"), seg=6)
_gy = 0.9 / (RIDGE - KNEE) * D / 2
L.tube([(0.06, _gy, KNEE + 0.9), (0.06, D - _gy, KNEE + 0.9)], 0.035, m("f7f2e8"), seg=6)
# weather vane / finial
L.cyl(0.03, 0.5, (0.2, D / 2, RIDGE + 0.2), m("3c3a40", 0.4))
ico(0.08, (0.2, D / 2, RIDGE + 0.72), m(MUSTARD, 0.3, metal=0.8), sub=2)
# chimney up through the back slope
CHX0, CHX1, CHY0, CHY1 = HM - 0.55, HM + 0.55, D - 0.85, D - 0.2
bx(CHX0, CHX1, CHY0, CHY1, A0, F1 + 3.2, BRICK)
bx(CHX0 - 0.08, CHX1 + 0.08, CHY0 - 0.08, CHY1 + 0.08, F1 + 3.2, F1 + 3.35, "b85f3c")
for z in [A0 + 0.35 * k for k in range(1, 11)]:
	bx(CHX0 - 0.005, CHX1 + 0.005, CHY0 - 0.01, CHY0, z, z + 0.03, "b85f3c")
CHT = F1 + 3.2
for i, (dx, dz, r) in enumerate(((0.0, 0.2, 0.16), (0.12, 0.35, 0.13), (0.3, 0.55, 0.2), (0.5, 0.7, 0.17), (0.65, 0.95, 0.24), (0.9, 1.05, 0.19), (1.1, 1.3, 0.22))):
	ico(r, ((CHX0 + CHX1) / 2 + dx, (CHY0 + CHY1) / 2 - dx * 0.4, CHT + 0.15 + dz), m("eef1ee", 0.95), sub=2)
# potting bench with seed trays along the back
PB = (0.35, 2.25, D - 0.85, D - 0.15)
bx(PB[0], PB[1], PB[2], PB[3], A0 + 0.75, A0 + 0.82, WOOD, 0.02)
bx(PB[0], PB[1], PB[2], PB[3], A0 + 0.25, A0 + 0.3, WOOD)
for x in (PB[0] + 0.08, PB[1] - 0.08):
	for y in (PB[2] + 0.08, PB[3] - 0.08):
		bx(x - 0.05, x + 0.05, y - 0.05, y + 0.05, A0, A0 + 0.75, DWOOD)
for t, x0 in enumerate((0.4, 1.3)):
	bx(x0, x0 + 0.85, D - 0.75, D - 0.25, A0 + 0.82, A0 + 0.92, "6f452c", 0.01)
	bx(x0 + 0.03, x0 + 0.82, D - 0.72, D - 0.28, A0 + 0.92, A0 + 0.93, "4a3122")
	for i in range(6):
		for j in range(3):
			sx, sy = x0 + 0.1 + i * 0.13, D - 0.66 + j * 0.15
			L.tube([(sx, sy, A0 + 0.93), (sx, sy, A0 + 1.0 + 0.04 * t)], 0.006, m("7cc653"), seg=4)
			for sd in (-1, 1):
				ico(0.025, (sx + sd * 0.025, sy, A0 + 1.0 + 0.04 * t), m("8cd65a"), scale=(1.4, 0.7, 0.4), sub=1)
for i in range(4):
	x = 5.0 + (i % 2) * 0.3
	y = 2.95 + (i // 2) * 0.3
	t = L.pot((x, y, A0), m(BRICK), r=0.12, h=0.2, soil_mat=m("5a3c2a"))
	ico(0.12, (x, y, t[2] + 0.09), m(RR.choice(["7bc653", LEAF])), sub=1)
# soil sacks and watering can under the bench
L.lathe([(0, 0), (0.25, 0), (0.3, 0.25), (0.22, 0.45), (0, 0.5)], (0.85, D - 0.5, A0), m("d8c39a", 0.9), seg=14)
L.lathe([(0, 0), (0.22, 0), (0.25, 0.22), (0.18, 0.4), (0, 0.44)], (1.5, D - 0.45, A0), m("cdb487", 0.9), seg=14)
WCX, WCY = 2.3, 2.0
L.lathe([(0, 0), (0.18, 0), (0.18, 0.3), (0.12, 0.34), (0, 0.34)], (WCX, WCY, A0), m(TEAL, 0.35), seg=18)
L.tube([(WCX + 0.12, WCY - 0.05, A0 + 0.1), (WCX + 0.42, WCY - 0.15, A0 + 0.42)], 0.03, m(TEAL, 0.35), r_end=0.02, seg=8)
L.tube([(WCX - 0.15, WCY, A0 + 0.3), (WCX - 0.05, WCY, A0 + 0.5), (WCX + 0.08, WCY, A0 + 0.32)], 0.02, m(TEAL, 0.35), seg=6)
# tiered stand along the left knee wall
for k in range(3):
	z = A0 + 0.25 + k * 0.32
	x0 = 0.2 + k * 0.0
	bx(0.2, 0.75 - k * 0.15, 0.4, 3.0, z - 0.04, z, WOOD)
	for i in range(5):
		y = 0.6 + i * 0.55
		x = 0.48 - k * 0.07
		if RR.random() < 0.85:
			t = L.pot((x, y, z), m(RR.choice([BRICK, "e2884a", CREAM])), r=0.11, h=0.18, soil_mat=m("5a3c2a"))
			ico(RR.uniform(0.1, 0.14), (x, y, t[2] + 0.08), m(RR.choice(["7bc653", LEAF, "4f9e3f", "9ccc5a"])), scale=(1, 1, RR.uniform(0.8, 1.4)), sub=1)
for y in (0.42, 2.98):
	bx(0.2, 0.75, y - 0.03, y + 0.03, A0, A0 + 0.93, DWOOD)
# floor pots: a mix of herbs, lookalike twins side by side
FLOOR_PLANTS = [
	(1.3, 2.5, 0.26, 1.1, "b56db0", "spike"), (1.4, 1.6, 0.22, 0.85, MUSTARD, "ball"), (3.6, 2.6, 0.3, 1.3, None, None),
	(3.1, 1.5, 0.2, 0.75, "f4f0e4", "ball"), (3.55, 1.55, 0.2, 0.75, "f4f0e4", "ball"), (4.6, 1.4, 0.28, 1.0, CORAL, "spike"),
	(4.7, 2.5, 0.24, 0.9, "6fa8dc", "spike"), (2.7, 0.55, 0.22, 0.8, MUSTARD, "ball"), (3.9, 0.6, 0.25, 0.95, None, None),
	(5.4, 0.6, 0.22, 0.8, "b56db0", "spike"), (1.3, 0.55, 0.2, 0.7, CORAL, "ball"),
]
for i, (x, y, r, h, fc, ft) in enumerate(FLOOR_PLANTS):
	t = L.pot((x, y, A0), m(RR.choice([BRICK, BRICK, "e2884a"])), r=r, h=r * 1.4, soil_mat=m("5a3c2a"))
	L.plant(t, m(RR.choice([LEAF, "6fbf4a", "4f9e3f"])), m("4f8a3a"), m(fc) if fc else None, height=h, stems=RR.choice([3, 4, 5]), leaf_len=0.22 * h + 0.05, seed=30 + i, flower=ft or "spike")
# a big fern in the back corner
for k in range(14):
	a = k / 14 * 6.28
	L.leaf(0.9, 0.16, (5.45, D - 0.6, A0 + 0.45), (0, -0.5 - RR.uniform(0, 0.4), a), m("4f9e3f"), curl=0.25)
L.pot((5.45, D - 0.6, A0), m(BRICK), r=0.3, h=0.45, soil_mat=m("5a3c2a"))
# hanging basket from the ridge
L.tube([(3.2, D / 2, RIDGE), (3.2, D / 2, A0 + 1.9)], 0.008, m("444444"), seg=4)
L.lathe([(0, 0), (0.25, 0.1), (0.3, 0.25), (0, 0.25)], (3.2, D / 2, A0 + 1.65), m("c9a66b", 0.9), seg=14)
for k in range(8):
	a = k / 8 * 6.28
	L.tube([(3.2 + 0.25 * math.cos(a), D / 2 + 0.25 * math.sin(a), A0 + 1.88), (3.2 + 0.35 * math.cos(a), D / 2 + 0.35 * math.sin(a), A0 + 1.5), (3.2 + 0.38 * math.cos(a), D / 2 + 0.38 * math.sin(a), A0 + 1.1 + RR.uniform(0, 0.3))], 0.02, m("6fbf4a"), seg=5)


# more cellar life: a small table of bottles, a second crock, a string of dried mushrooms
bx(1.0, 1.9, 0.35, 0.95, C0 + 0.7, C0 + 0.76, WOOD, 0.02)
for sx in (1.05, 1.85):
	for sy in (0.4, 0.9):
		bx(sx - 0.03, sx + 0.03, sy - 0.03, sy + 0.03, C0, C0 + 0.7, DWOOD)
for i, c in enumerate((CORAL, TEAL, MUSTARD, "9b5aa8")):
	L.bottle((1.15 + i * 0.2, 0.65, C0 + 0.76), GL, m(c, emission=0.6), m(WOOD), s=0.45)
L.lathe([(0, 0), (0.2, 0), (0.27, 0.15), (0.28, 0.32), (0.2, 0.45), (0.13, 0.48), (0, 0.48)], (3.4, 0.6, C0), m("6e8f6a", 0.25, coat=0.6), seg=20)
L.lathe([(0, 0), (0.15, 0), (0.15, 0.06), (0, 0.06)], (3.4, 0.6, C0 + 0.47), m(WOOD), seg=16)
L.tube([(1.2, 2.9, -0.25), (2.4, 2.9, -0.45), (3.4, 2.9, -0.25)], 0.01, m("8b6a3a"), seg=4)
for i in range(9):
	t = i / 8
	x = 1.2 + 2.2 * t
	z = -0.25 - 0.2 * math.sin(math.pi * t) - 0.08
	L.lathe([(0, 0), (0.06, 0.0), (0.05, 0.03), (0, 0.05)], (x, 2.9, z), m(RR.choice(["d9b98a", "c79a63"])), seg=8)
# back garden strip: herbs, a bench, a bird bath
for i in range(9):
	x = 0.4 + i * 0.65
	ico(RR.uniform(0.22, 0.32), (x, D + 1.3 + RR.uniform(-0.3, 0.3), 0.18), m(RR.choice(["5fae46", "6cb84a", "7bc653"])), sub=1, rot=(RR.uniform(0, 3), 0, 0))
	if i % 2:
		for k in range(3):
			ico(0.06, (x + RR.uniform(-0.2, 0.2), D + 1.3 + RR.uniform(-0.2, 0.2), 0.42), m(RR.choice([CORAL, MUSTARD, "b56db0"])), sub=1)
L.lathe([(0, 0), (0.12, 0), (0.08, 0.5), (0.35, 0.6), (0.35, 0.68), (0, 0.62)], (W - 0.6, D + 0.6, 0), m(STONE), seg=16)
L.cyl(0.3, 0.02, (W - 0.6, D + 0.6, 0.64), m("6fb8c9", 0.1))

# ---------------------------------------------------------------- garden
# stepping stones to the door
for i, (x, y) in enumerate(((-0.5, 1.05), (-1.15, 0.85), (-1.85, 0.7), (-2.55, 0.45), (-3.2, 0.25))):
	L.cyl(0.24 + RR.uniform(-0.03, 0.04), 0.06, (x, y, -0.02), m(RR.choice(["e3d6bf", "d6c8ae"])), seg=9)
# raised beds
for (x0, x1, y0, y1) in ((-4.9, -2.9, 1.2, 2.2), (-2.3, -0.7, 1.9, 2.6)):
	bx(x0, x1, y0, y1, 0, 0.35, WOOD, 0.02)
	bx(x0 + 0.08, x1 - 0.08, y0 + 0.08, y1 - 0.08, 0.35, 0.37, "5a3c2a")
	n = int((x1 - x0) / 0.38)
	for i in range(n):
		for j in range(2):
			px = x0 + 0.25 + i * (x1 - x0 - 0.5) / max(1, n - 1)
			py = y0 + 0.3 + j * (y1 - y0 - 0.6)
			if (x0 < -3):
				ico(0.16, (px, py, 0.48), m(RR.choice(["7bc653", "9ccc5a"])), scale=(1, 1, 0.75), sub=1)
			else:
				L.tube([(px, py, 0.37), (px, py, 0.7)], 0.015, m("4f8a3a"), seg=4)
				ico(0.07, (px, py, 0.72), m(RR.choice([CORAL, MUSTARD, "b56db0"])), sub=1)
				ico(0.09, (px, py, 0.5), m(LEAF), scale=(1.3, 1.3, 0.6), sub=1)
# tree
L.cyl(0.22, 2.6, (-4.0, 4.9, 0), m("8b5a3a"), r2=0.16, seg=8)
L.tube([(-4.0, 4.9, 1.8), (-3.4, 4.6, 2.6)], 0.09, m("8b5a3a"), r_end=0.05, seg=6)
for (dx, dy, dz, r) in ((0, 0, 3.4, 1.35), (0.8, -0.4, 2.9, 0.9), (-0.7, 0.3, 3.0, 1.0), (0.2, -0.2, 4.3, 0.95), (0.5, -0.7, 3.7, 0.8)):
	ico(r, (-4.0 + dx, 4.9 + dy, dz), m(RR.choice(["6cb84a", "5fae46", "7bc653"])), sub=1, rot=(RR.uniform(0, 3), RR.uniform(0, 3), 0))
for i in range(7):
	a = RR.uniform(0, 6.28)
	ico(0.09, (-4.0 + 1.3 * math.cos(a) * 0.9, 4.9 + 1.3 * math.sin(a) * 0.9 - 0.5, 3.0 + RR.uniform(0, 1.2)), m(CORAL, 0.4), sub=2)
# picket fence on the left and back edges
def fence(p0, p1, n):
	p0, p1 = Vector(p0), Vector(p1)
	d = (p1 - p0)
	for k in range(n + 1):
		p = p0 + d * (k / n)
		L.box((0.1, 0.1, 0.8), (p.x, p.y, 0.4), m("fbf7ee"), round_=0.02)
		L.cyl(0.07, 0.1, (p.x, p.y, 0.8), m("fbf7ee"), r2=0.0, seg=4)
	for z in (0.25, 0.6):
		mid = (p0 + p1) / 2
		L.box((abs(d.x) + 0.05 if abs(d.x) > 0.01 else 0.04, abs(d.y) + 0.05 if abs(d.y) > 0.01 else 0.04, 0.08), (mid.x, mid.y, z), m("fbf7ee"))


fence((GX0 + 0.1, 0.1, 0), (GX0 + 0.1, GY1 - 0.1, 0), 22)
fence((GX0 + 0.1, GY1 - 0.1, 0), (-0.3, GY1 - 0.1, 0), 18)
# beehive skep, water butt, flowers, bushes
for k in range(5):
	L.lathe([(0, 0), (0.36 - k * 0.06, 0), (0.36 - k * 0.06, 0.13), (0, 0.13)], (-4.6, 0.45, 0.35 + k * 0.12), m(MUSTARD if k % 2 else "e0a634", 0.9), seg=16, sharp=10)
bx(-4.95, -4.25, 0.1, 0.8, 0.0, 0.35, DWOOD)
barrel((-0.55, 3.4, 0.0), 1.15)
L.cyl(0.36, 0.02, (-0.55, 3.4, 0.9), m("6fb8c9", 0.1))
for i in range(26):
	x, y = RR.uniform(GX0 + 0.3, -0.3), RR.uniform(0.1, 0.35)
	if -3.6 < x < -2.2:
		continue
	L.tube([(x, y, 0), (x, y, 0.3)], 0.012, m("4f8a3a"), seg=4)
	ico(0.06, (x, y, 0.32), m(RR.choice([CORAL, MUSTARD, "b56db0", "fbf7ee", "6fa8dc"])), sub=1)
for (x, y, r) in ((-1.4, 3.6, 0.45), (-2.0, 4.1, 0.38), (-5.0, 3.4, 0.4), (-4.9, 2.8, 0.32)):
	ico(r, (x, y, r * 0.6), m(RR.choice(["5fae46", "6cb84a"])), sub=1, rot=(RR.uniform(0, 3), 0, RR.uniform(0, 3)))
# grass tufts
for i in range(40):
	x, y = RR.uniform(GX0 + 0.2, -0.2), RR.uniform(0.2, GY1 - 0.2)
	for k in range(3):
		L.cyl(0.03, RR.uniform(0.12, 0.22), (x + k * 0.04, y, 0), m("78b83a"), r2=0.0, seg=4)
# a chicken? no: a wheelbarrow of soil by the bed
bx(-2.4, -1.6, 0.9, 1.4, 0.3, 0.6, CORAL, 0.03)
ico(0.25, (-2.0, 1.15, 0.6), m("5a3c2a"), scale=(1.4, 0.9, 0.5), sub=1)
L.cyl(0.18, 0.08, (-1.45, 1.15, 0.18), m("3c3a40"), rot=(math.pi / 2, 0, 0), seg=12)
for sx in (-2.35, -1.65):
	L.tube([(sx, 0.95, 0.3), (sx, 0.95, 0.0)], 0.025, m(DWOOD), seg=4)
L.tube([(-2.4, 0.95, 0.55), (-2.9, 0.95, 0.6)], 0.025, m(DWOOD), seg=4)
L.tube([(-2.4, 1.35, 0.55), (-2.9, 1.35, 0.6)], 0.025, m(DWOOD), seg=4)

# ---------------------------------------------------------------- camera, light, world
tgt = Vector((0.9, 2.3, 1.15))
dirv = Vector((math.sin(math.radians(45)), -math.cos(math.radians(45)), math.tan(math.radians(33))))
L.camera(tgt + dirv.normalized() * 60, tgt, ortho_scale=21.5, shift=(0.0, 0.0))
L.sun((-0.45, 0.75, -1.0), 3.0, "fff3dd", angle=12)
# soft fills so every room reads like a lit diorama
L.area((3.2, 0.6, F1 - 0.3), (3.2, 2.0, F0), size=3.0, energy=260, color="ffe6c4")
L.area((3.0, 0.6, -0.3), (3.0, 2.0, C0), size=3.0, energy=120, color="ffe0c0")

s = bpy.context.scene
w = bpy.data.worlds.new("w")
s.world = w
w.use_nodes = True
nt = w.node_tree
bg = nt.nodes["Background"]
bg.inputs["Color"].default_value = L.lin("e8f0ff")
bg.inputs["Strength"].default_value = 1.0
bg2 = nt.nodes.new("ShaderNodeBackground")
bg2.inputs["Color"].default_value = L.lin(BG)
bg2.inputs["Strength"].default_value = 1.0
lp = nt.nodes.new("ShaderNodeLightPath")
mx = nt.nodes.new("ShaderNodeMixShader")
nt.links.new(lp.outputs["Is Camera Ray"], mx.inputs["Fac"])
nt.links.new(bg.outputs[0], mx.inputs[1])
nt.links.new(bg2.outputs[0], mx.inputs[2])
nt.links.new(mx.outputs[0], nt.nodes["World Output"].inputs["Surface"])

if PREVIEW == "wb":
	L.engine_workbench()
else:
	L.engine_cycles(samples=int(PREVIEW) if PREVIEW else 96, transform="AgX", look_="AgX - Punchy")
	s.cycles.max_bounces = 6
	s.cycles.transparent_max_bounces = 12
	s.view_settings.view_transform = "Standard"
	s.view_settings.look = "None"
L.render()
