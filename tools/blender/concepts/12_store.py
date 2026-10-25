"""House interior 12: the Store, pantry and shop in one.

Seen from behind the counter: the ledger, scale and finished potions under a
lantern; beyond, sacks, barrels and baskets, the apothecary drawers, shelves
of jars, a cat asleep on a sack, and the door to the snow with its little
barred window. See house_kit.py and house_print_post.py.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/12_store.py -- <passes_dir> <width> [preview|wb]
	python3 tools/blender/concepts/house_print_post.py <passes_dir> 12_store.png
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import lib as L
import house_kit as K
from house_kit import tag, WOOD, PLASTER, STONE, IRON, FLOOR, CLOTH, LIVING, BRASS, PAPERC, FLAME, FROST, SNOW, DEFAULT

OUTDIR = L.ARGS[0] if L.ARGS else "/tmp/store_passes"
WIDTH = int(L.ARGS[1]) if len(L.ARGS) > 1 else 800
MODE = L.ARGS[2] if len(L.ARGS) > 2 else ""
L.reset()
RR = random.Random(122)

X0, X1, Y0, Y1, H = -2.6, 2.6, -0.8, 4.6, 2.75
T = 0.4
SAGE, LEAF, OLIVE, RUE = "7f9f5a", "4f8a3a", "8a9640", "4f9688"
TANSY, LAV, ROSE, HIP = "d6aa2c", "7d5cb8", "c4506a", "b8322a"
P_RED, P_VIO, P_GRN, P_TEAL, P_ROSE, P_GOLD = "a8243a", "5e3a9a", "2f8a4e", "2a7f96", "cc5a78", "c9a02a"
ONION, GARLIC, APPLE, GRAIN = "b8743a", "e3dcc0", "b83a2e", "cdb06a"

DOOR = (-0.75, 0.35, 0.0, 2.0)
WIN = (0.95, 1.95, 1.0, 2.38)
DWIN = (-0.36, 0.0, 1.32, 1.72)      # the little window in the door

# ------------------------------------------------------------------ shell
wx = (WIN[0] + WIN[1]) / 2
dx = (DOOR[0] + DOOR[1]) / 2
K.wall_box((X1 - X0 + 2 * T, T, H + 0.3), (0, Y1 + T / 2, H / 2), PLASTER, 0.84, grain=(1, 0, 0),
	openings=[((WIN[1] - WIN[0], 1.0, WIN[3] - WIN[2]), (wx, Y1 + T / 2, (WIN[2] + WIN[3]) / 2)),
		((WIN[1] - WIN[0] + 0.36, T * 0.7, WIN[3] - WIN[2] + 0.2), (wx, Y1, (WIN[2] + WIN[3]) / 2 + 0.05)),
		((DOOR[1] - DOOR[0], 1.0, DOOR[3] * 2), (dx, Y1 + T / 2, 0.0))])
K.wall_box((T, Y1 - Y0 + 2 * T, H + 0.3), (X0 - T / 2, (Y0 + Y1) / 2, H / 2), PLASTER, 0.84, grain=(0, 1, 0))
K.wall_box((T, Y1 - Y0 + 2 * T, H + 0.3), (X1 + T / 2, (Y0 + Y1) / 2, H / 2), PLASTER, 0.84, grain=(0, 1, 0))
K.wall_box((X1 - X0 + 2 * T, T, H + 0.3), (0, Y0 - T / 2, H / 2), PLASTER, 0.84, grain=(1, 0, 0))
with tag(PLASTER, 0.72, grain=(1, 0, 0)):
	L.box((X1 - X0 + 1, Y1 - Y0 + 1, 0.1), (0, (Y0 + Y1) / 2, H + 0.05), None, name="ceiling")
K.boards(X0, X1, Y0, Y1, 0.0, along="y", val=0.5, seed=12)
for k, y in enumerate([1.05, 2.45, 3.8]):
	K.beam((X0 - 0.2, y, 2.48), (X1 + 0.2, y + RR.uniform(-0.12, 0.12), 2.5), 0.22, 0.24, val=0.24, seed=k + 3, sag=0.05)
for k in range(8):
	x = X0 + 0.3 + k * 0.66
	K.beam((x, Y0 - 0.1, 2.66), (x + RR.uniform(-0.08, 0.08), Y1 + 0.1, 2.66), 0.1, 0.11, val=0.3, seed=30 + k)
# wall timbers: posts, a rail, a brace
for (p0, p1) in [((X0 + 0.05, Y1 - 0.08, 0), (X0 + 0.05, Y1 - 0.08, H)), ((DOOR[0] - 0.1, Y1 - 0.04, 0), (DOOR[0] - 0.1, Y1 - 0.04, H)),
		((DOOR[1] + 0.1, Y1 - 0.04, 0), (DOOR[1] + 0.1, Y1 - 0.04, H)), ((X0, Y1 - 0.04, 2.47), (X1, Y1 - 0.04, 2.47)),
		((X0 + 0.05, Y0, 2.2), (X0 + 0.05, Y1, 2.2)), ((X0 + 0.05, 1.8, 0.1), (X0 + 0.05, 2.5, 1.0))]:
	K.beam(p0, p1, 0.14, 0.12, val=0.27, seed=int(abs(p0[0] * 7 + p1[1] * 3)))

# ------------------------------------------------------------------ the door, with its little barred window
dz0, dz1 = DOOR[2], DOOR[3]
dy = Y1 + 0.08
planks = 5
pw = (DOOR[1] - DOOR[0]) / planks
for i in range(planks):
	xa = DOOR[0] + i * pw
	xb = xa + pw
	segs = [(dz0, dz1)]
	if xb > DWIN[0] and xa < DWIN[1]:
		segs = [(dz0, DWIN[2]), (DWIN[3], dz1)]
	for (za, zb) in segs:
		with tag(WOOD, RR.uniform(0.3, 0.4), grain=(0, 0, 1)):
			L.box((pw - 0.01, 0.05, zb - za), ((xa + xb) / 2, dy, (za + zb) / 2), None, name="plank")
	if xb > DWIN[0] and xa < DWIN[1]:
		for xx in (xa, xb):
			pass
# side pieces of planks around the little window
for (xa, xb) in [(DOOR[0] + pw * int((DWIN[0] - DOOR[0]) / pw), DWIN[0]), (DWIN[1], DOOR[0] + pw * (int((DWIN[1] - DOOR[0]) / pw) + 1))]:
	if xb - xa > 0.01:
		with tag(WOOD, 0.34, grain=(0, 0, 1)):
			L.box((xb - xa, 0.05, DWIN[3] - DWIN[2]), ((xa + xb) / 2, dy, (DWIN[2] + DWIN[3]) / 2), None, name="plank")
with tag(WOOD, 0.28, grain=(1, 0, 0)):
	for z in (0.35, 1.05, 1.85):
		L.box((DOOR[1] - DOOR[0] - 0.06, 0.04, 0.12), (dx, dy - 0.045, z), None, name="ledge")
with tag(WOOD, 0.28):
	L.tube([(DOOR[0] + 0.1, dy - 0.045, 0.38), (DOOR[1] - 0.1, dy - 0.045, 1.0)], 0.035, None, seg=4, name="brace")
with tag(IRON, 0.08, grain=(1, 0, 0)):
	for z in (0.35, 1.85):
		L.box((0.55, 0.02, 0.05), (DOOR[0] + 0.3, dy - 0.075, z), None, name="hinge")
	for k in range(4):
		x = DWIN[0] + (DWIN[1] - DWIN[0]) * (k + 0.5) / 4
		L.tube([(x, dy, DWIN[2]), (x, dy, DWIN[3])], 0.009, None, seg=5, name="bar")
	L.tube([(DOOR[1] - 0.15 + 0.06 * math.cos(t), dy - 0.09, 1.0 + 0.06 * math.sin(t)) for t in [k * 0.4 for k in range(17)]], 0.008, None, seg=4, name="ring")
	# a horseshoe over the door, points up for luck
	L.tube([(dx + 0.07 * math.cos(t), Y1 - 0.06, 2.3 + 0.08 * math.sin(t) - 0.08) for t in [math.pi * (1.1 + 0.8 * k / 10) for k in range(11)]][::-1], 0.012, None, seg=5, name="horseshoe")
with tag(WOOD, 0.3):
	L.box((DOOR[1] - DOOR[0] + 0.3, 0.3, 0.16), (dx, Y1 + 0.02, DOOR[3] + 0.08), None, name="lintel")
# snow blown in under the door
with tag(SNOW, 1.0, grain=(1, 0, 0)):
	L.sphere(1.0, (dx + 0.1, Y1 - 0.12, -0.04), None, scale=(0.55, 0.16, 0.07), sub=3, name="drift")
	L.sphere(1.0, (dx - 0.25, Y1 - 0.05, -0.03), None, scale=(0.3, 0.12, 0.05), sub=3, name="drift")
# a broom by the door
with tag(WOOD, 0.4):
	L.tube([(DOOR[0] - 0.35, Y1 - 0.12, 0.35), (DOOR[0] - 0.42, Y1 - 0.08, 1.7)], 0.02, None, seg=6, name="broomstick")
with tag(CLOTH, 0.5, grain=(0, 0, 1)):
	for k in range(16):
		a = 2 * math.pi * k / 16
		L.tube([(DOOR[0] - 0.35 + 0.02 * math.cos(a), Y1 - 0.12 + 0.02 * math.sin(a), 0.45), (DOOR[0] - 0.35 + 0.12 * math.cos(a), Y1 - 0.12 + 0.07 * math.sin(a), 0.0)], 0.008, None, seg=4, name="twig")

# ------------------------------------------------------------------ window
K.window(wx, Y1 + 0.12, WIN[2], WIN[3], WIN[1] - WIN[0], axis="y", depth=T, panes=(2, 3), seed=7)
K.winter_glass(wx, Y1 + 0.1, WIN[2], WIN[3], WIN[1] - WIN[0], axis="y", panes=(2, 3), out=0.32, seed=8, frost=0.6)
with tag(WOOD, 0.4):
	L.box((WIN[1] - WIN[0] + 0.4, 0.42, 0.06), (wx, Y1 + 0.02, WIN[2] - 0.03), None, name="innersill")
# on the sill: a pot of rosemary and an onion
K.potted((wx - 0.25, Y1 - 0.02, WIN[2]), 0.09, 0.13, LEAF, height=0.32, stems=5, leaf_len=0.07, seed=3)
with tag(LIVING, 0.6, colour=ONION):
	L.sphere(0.06, (wx + 0.2, Y1 - 0.02, WIN[2] + 0.06), None, sub=2, scale=(1, 1, 0.9))

# ------------------------------------------------------------------ apothecary drawers (back wall, left of the door)
CX0, CX1, CZ = X0 + 0.08, DOOR[0] - 0.35, 1.55
cy = Y1 - 0.25
with tag(WOOD, 0.3, grain=(1, 0, 0)):
	L.box((CX1 - CX0, 0.48, CZ), ((CX0 + CX1) / 2, cy, CZ / 2), None, name="chest")
	L.box((CX1 - CX0 + 0.08, 0.54, 0.05), ((CX0 + CX1) / 2, cy, CZ + 0.025), None, name="chesttop")
cols, rows = 6, 7
for i in range(cols):
	for j in range(rows):
		x = CX0 + (CX1 - CX0) * (i + 0.5) / cols
		z = 0.12 + (CZ - 0.18) * (j + 0.5) / rows
		w = (CX1 - CX0) / cols - 0.025
		h = (CZ - 0.18) / rows - 0.025
		pull = 0.03 if RR.random() < 0.08 else 0.0
		with tag(WOOD, RR.uniform(0.42, 0.55), grain=(1, 0, 0)):
			L.box((w, 0.03, h), (x, cy - 0.25 - pull, z), None, name="drawer")
		with tag(PAPERC, 0.95, bright=False):
			L.box((w * 0.45, 0.005, h * 0.28), (x, cy - 0.267 - pull, z + h * 0.18), None, name="drawerlabel")
		with tag(BRASS, 0.7):
			L.sphere(0.012, (x, cy - 0.275 - pull, z - h * 0.15), None, sub=1, name="knob")
# one drawer left open with dried flowers spilling
with tag(LIVING, 0.5, colour=LAV):
	for k in range(10):
		L.sphere(0.012, (CX0 + (CX1 - CX0) * 2.5 / cols + RR.uniform(-0.06, 0.06), cy - 0.3, 0.12 + (CZ - 0.18) * 3.5 / rows + 0.04 + RR.uniform(0, 0.02)), None, sub=1, scale=(1.8, 1, 1))
# things on the chest
K.jar((CX0 + 0.25, cy, CZ + 0.05), 0.09, 0.26, HIP, fill=0.7, lid="cloth")
K.jar((CX0 + 0.5, cy + 0.05, CZ + 0.05), 0.07, 0.2, TANSY, fill=0.6)
K.jar((CX0 + 0.72, cy - 0.02, CZ + 0.05), 0.1, 0.3, "b9c27c", fill=0.85, lid="cloth")
# an odd specimen: a toad in spirits
with tag(STONE, 0.35, contents=True):
	L.sphere(0.05, (CX0 + 0.72, cy - 0.02, CZ + 0.14), None, scale=(1.2, 1, 0.7), sub=2, name="toad")
	for s_ in (-1, 1):
		L.sphere(0.014, (CX0 + 0.72 + s_ * 0.025, cy - 0.06, CZ + 0.17), None, sub=1, name="toadeye")
cc = K.candle((CX0 + 0.98, cy - 0.05, CZ + 0.05), h=0.16, r=0.03)
K.light("point", (cc[0], cc[1] - 0.3, cc[2] + 0.05), energy=5, radius=0.02, warm=True)
with tag(STONE, 0.6):
	L.lathe([(0, 0), (0.08, 0), (0.1, 0.03), (0.11, 0.1), (0.09, 0.11), (0.08, 0.05), (0, 0.04)], (CX0 + 1.18, cy, CZ + 0.05), None, seg=24, name="mortar")

# ------------------------------------------------------------------ shelves of jars on the left wall
SY0, SY1 = 2.35, 4.25
with tag(WOOD, 0.3, grain=(0, 0, 1)):
	for y in (SY0, SY1):
		L.box((0.34, 0.05, 2.35), (X0 + 0.17, y, 1.17), None, name="upright")
cols_ = [P_RED, P_VIO, P_GRN, P_TEAL, P_ROSE, P_GOLD, SAGE, OLIVE, TANSY, HIP, LAV, RUE, GRAIN]
for k, z in enumerate([0.3, 0.75, 1.2, 1.65, 2.1]):
	K.beam((X0 + 0.17, SY0 - 0.06, z), (X0 + 0.17, SY1 + 0.06, z + RR.uniform(-0.015, 0.015)), 0.36, 0.04, val=0.38, seed=50 + k)
	y = SY0 + 0.1
	while y < SY1 - 0.12:
		x = X0 + 0.18 + RR.uniform(-0.04, 0.04)
		kind = RR.random()
		if kind < 0.5:
			r = RR.uniform(0.06, 0.1)
			K.jar((x, y + r, z + 0.02), r, RR.uniform(0.16, 0.3), RR.choice(cols_), fill=RR.uniform(0.4, 0.85), lid=RR.choice(["cork", "cloth"]))
			y += 2 * r + 0.03
		elif kind < 0.72:
			K.flask((x, y + 0.08, z + 0.02), RR.uniform(0.8, 1.1), RR.choice(cols_), RR.choice(["tall", "round", "phial"]))
			y += 0.19
		else:
			r = RR.uniform(0.08, 0.12)
			with tag(STONE, RR.uniform(0.45, 0.75)):
				L.lathe([(0, 0), (r * 0.8, 0), (r, r * 0.8), (r * 0.9, r * 2.0), (r * 0.6, r * 2.2), (0, r * 2.2)], (x, y + r, z + 0.02), None, seg=20, name="crock")
			y += 2 * r + 0.04

# ------------------------------------------------------------------ sacks, barrels, baskets, and the cat
def sack(loc, s, seed, open_col=None, slump=0.0, val=None):
	rr = random.Random(seed)
	x, y, z = loc
	with tag(CLOTH, val or rr.uniform(0.62, 0.78), grain=(0, 0, 1)):
		o = L.sphere(0.3 * s, (x, y, z + 0.27 * s), None, scale=(1.0, 0.9, 1.0 - slump), sub=3, name="sack")
		L.sphere(0.25 * s, (x, y, z + 0.12 * s), None, scale=(1.15, 1.05, 0.55), sub=3, name="sackbase")
		if open_col is None:
			L.cyl(0.08 * s, 0.22 * s, (x, y, z + 0.5 * s * (1 - slump)), None, seg=12, r2=0.13 * s, name="sackneck")
	if open_col is None:
		with tag(CLOTH, 0.2):
			L.lathe([(0.085 * s, 0), (0.09 * s, 0.03 * s), (0.0, 0.03 * s)], (x, y, z + 0.56 * s * (1 - slump)), None, seg=12, name="tie")
	else:
		with tag(CLOTH, 0.7):
			L.lathe([(0.24 * s, 0), (0.29 * s, 0.08 * s), (0.27 * s, 0.1 * s), (0, 0.06 * s)], (x, y, z + 0.5 * s), None, seg=24, name="rolledlip")
		with tag(LIVING, 0.6, colour=open_col):
			L.sphere(0.24 * s, (x, y, z + 0.55 * s), None, scale=(1, 1, 0.35), sub=3, name="contents")
			for k in range(12):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0, 0.18 * s)
				L.sphere(0.022 * s, (x + r * math.cos(a), y + r * math.sin(a), z + 0.6 * s), None, sub=1, name="grain")


def barrel(loc, r=0.3, h=0.8, lid=True, contents=None, seed=0):
	x, y, z = loc
	with tag(WOOD, 0.42, grain=(0, 0, 1)):
		L.lathe([(0, 0), (r * 0.86, 0), (r, h * 0.5), (r * 0.86, h), (0, h)], loc, None, seg=28, name="barrel")
	with tag(IRON, 0.12):
		for t in (0.12, 0.32, 0.68, 0.88):
			rr_ = r * (0.86 + 0.14 * math.sin(math.pi * t)) + 0.006
			L.lathe([(rr_, 0), (rr_, 0.035), (0, 0.035)], (x, y, z + h * t - 0.017), None, seg=28, name="hoop")
	if lid:
		with tag(WOOD, 0.5, grain=(1, 0.3, 0)):
			L.cyl(r * 0.9, 0.03, (x, y, z + h), None, seg=28, name="lid")
	if contents:
		with tag(LIVING, 0.6, colour=contents):
			for k in range(14):
				a = random.Random(seed + k).uniform(0, 6.28)
				rad = random.Random(seed + 50 + k).uniform(0, r * 0.65)
				L.sphere(0.055, (x + rad * math.cos(a), y + rad * math.sin(a), z + h - 0.02 + 0.03 * (k % 3)), None, sub=2, name="apple")


def basket(loc, r, h, contents_col, seed, kind="round"):
	x, y, z = loc
	with tag(CLOTH, 0.55, grain=(0, 0, 1)):
		L.lathe([(0, 0), (r * 0.8, 0), (r, h), (r * 0.95, h + 0.02), (0, h * 0.9)], loc, None, seg=24, name="basket")
		L.tube([(x - r, y, z + h), (x, y, z + h + r * 1.1), (x + r, y, z + h)], 0.012, None, seg=5, name="handle")
	with tag(LIVING, 0.6, colour=contents_col):
		rr = random.Random(seed)
		for k in range(10):
			a = rr.uniform(0, 6.28)
			rad = rr.uniform(0, r * 0.7)
			if kind == "round":
				L.sphere(0.045, (x + rad * math.cos(a), y + rad * math.sin(a), z + h + 0.01), None, sub=2, name="veg")
			else:
				p = (x + rad * math.cos(a), y + rad * math.sin(a), z + h)
				L.tube([p, (p[0] + 0.15 * math.cos(a + 1.3), p[1] + 0.15 * math.sin(a + 1.3), z + h + 0.05)], 0.02, None, r_end=0.005, seg=5, name="root")


sack((-1.75, 3.25, 0), 1.0, 1, open_col=GRAIN)
sack((-1.25, 3.85, 0), 1.05, 2)
sack((-1.15, 2.75, 0), 0.95, 3, slump=0.25)
sack((-0.45, 2.7, 0), 1.0, 4, slump=0.35, val=1.0)
sack((-0.05, 3.3, 0), 0.9, 5, open_col="9a6a3a")
barrel((1.2, 3.95, 0), contents=None)
barrel((1.75, 3.4, 0), lid=False, contents=APPLE, seed=7)
barrel((-0.35, 3.75, 0), r=0.24, h=0.6, lid=True)
basket((-1.7, 2.3, 0), 0.24, 0.22, ONION, 11)
basket((-0.4, 2.55, 0), 0.22, 0.2, "c9a46a", 12, kind="root")
basket((0.4, 2.3, 0), 0.2, 0.18, HIP, 13)
# a scoop on the lidded barrel, a crate of jars
with tag(WOOD, 0.5):
	L.tube([(1.1, 3.9, 0.83), (1.35, 3.8, 0.86)], 0.015, None, seg=5)
	L.lathe([(0, 0), (0.07, 0), (0.08, 0.06), (0, 0.05)], (1.05, 3.92, 0.81), None, seg=16)
with tag(WOOD, 0.45, grain=(1, 0, 0)):
	for (sx, sy, sz, px, py, pz) in [(0.6, 0.02, 0.3, -0.85, 1.92, 0.15), (0.6, 0.02, 0.3, -0.85, 2.38, 0.15), (0.02, 0.48, 0.3, -1.14, 2.15, 0.15), (0.02, 0.48, 0.3, -0.56, 2.15, 0.15)]:
		L.box((sx, sy, sz), (px, py, pz), None, name="crate")
for k in range(4):
	K.jar((-1.0 + 0.14 * (k % 2) + 0.03, 2.03 + 0.2 * (k // 2) + 0.03, 0.02), 0.06, 0.2, RR.choice([P_RED, P_GRN, P_VIO, P_TEAL]), fill=0.7)
# the cat, curled asleep on the slumped sack in the moonlight
ccx, ccy, ccz = -0.45, 2.7, 0.52
with tag(DEFAULT, 0.05, grain=(1, 0, 0)):
	L.sphere(0.25, (ccx, ccy, ccz + 0.12), None, scale=(1.2, 1.0, 0.55), sub=3, name="catbody")
	L.sphere(0.13, (ccx - 0.2, ccy - 0.14, ccz + 0.17), None, scale=(1.0, 1.0, 0.85), sub=3, name="cathead")
	for s_ in (-1, 1):
		e = L.cyl(0.055, 0.12, (ccx - 0.2 + s_ * 0.065, ccy - 0.13, ccz + 0.25), None, seg=8, r2=0.0, name="catear")
		e.rotation_euler = (0.15, s_ * 0.3, 0)
	L.tube([(ccx + 0.26, ccy + 0.06, ccz + 0.1), (ccx + 0.18, ccy - 0.2, ccz + 0.07), (ccx - 0.05, ccy - 0.27, ccz + 0.07), (ccx - 0.27, ccy - 0.24, ccz + 0.07)], 0.045, None, r_end=0.03, seg=8, name="cattail")
with tag(PAPERC, 1.0, bright=True, lines=False):
	for s_ in (-1, 1):
		L.tube([(ccx - 0.2 + s_ * 0.055 - 0.02, ccy - 0.255, ccz + 0.2), (ccx - 0.2 + s_ * 0.055 + 0.02, ccy - 0.255, ccz + 0.195)], 0.006, None, seg=4, name="catlid")
	# whiskers
	for s_ in (-1, 1):
		for k in range(2):
			L.tube([(ccx - 0.2 + s_ * 0.04, ccy - 0.26, ccz + 0.15 - 0.015 * k), (ccx - 0.2 + s_ * 0.16, ccy - 0.27, ccz + 0.16 - 0.03 * k)], 0.003, None, seg=3, name="whisker")

# ------------------------------------------------------------------ the counter (foreground)
KX0, KX1, KY0, KY1, KZ = 0.55, 2.5, 0.95, 1.6, 0.96
with tag(WOOD, 0.4, grain=(1, 0, 0)):
	for k in range(3):
		w = (KY1 - KY0) / 3
		L.box((KX1 - KX0, w - 0.01, 0.07), ((KX0 + KX1) / 2, KY0 + w * (k + 0.5), KZ - 0.035), None, name="countertop")
with tag(WOOD, 0.3, grain=(0, 0, 1)):
	L.box((KX1 - KX0, 0.05, KZ - 0.07), ((KX0 + KX1) / 2, KY1 - 0.06, (KZ - 0.07) / 2), None, name="counterfront")
	for x in (KX0 + 0.05, 1.5, KX1 - 0.05):
		L.box((0.08, KY1 - KY0 - 0.06, KZ - 0.07), (x, (KY0 + KY1) / 2, (KZ - 0.07) / 2), None, name="counterside")
for z in (0.08, 0.5):
	with tag(WOOD, 0.36, grain=(1, 0, 0)):
		L.box((KX1 - KX0, KY1 - KY0 - 0.08, 0.03), ((KX0 + KX1) / 2, (KY0 + KY1) / 2 + 0.02, z), None, name="undershelf")
# under the counter: rolled cloth, a cash box, stoneware, bundles
with tag(CLOTH, 0.7, grain=(1, 0, 0)):
	for k in range(3):
		L.tube([(0.7 + 0.02 * k, KY0 + 0.15 + 0.12 * k, 0.6), (1.4, KY0 + 0.15 + 0.12 * k, 0.6)], 0.05, None, seg=10, name="cloth")
with tag(IRON, 0.15):
	L.box((0.4, 0.3, 0.2), (1.0, KY0 + 0.28, 0.21), None, round_=0.01, name="cashbox")
for k in range(4):
	with tag(STONE, RR.uniform(0.5, 0.7)):
		r = RR.uniform(0.08, 0.11)
		L.lathe([(0, 0), (r * 0.8, 0), (r, r * 0.8), (r * 0.9, r * 2.0), (r * 0.6, r * 2.2), (0, r * 2.2)], (1.65 + 0.24 * k, KY0 + 0.3, 0.1), None, seg=20, name="crock")
with tag(LIVING, 0.5, colour=GARLIC):
	for k in range(9):
		L.sphere(0.04, (1.65 + 0.08 * k, KY0 + 0.3, 0.55 + 0.03 * (k % 2)), None, sub=2, scale=(1, 1, 0.85))

TZ = KZ
# the ledger, open, with a quill in its inkpot
lx, ly, lyaw = 1.2, 1.17, 0.18
with tag(WOOD, 0.15):
	L.box((0.62, 0.42, 0.03), (lx, ly, TZ + 0.015), None, rot=(0, 0, lyaw), name="ledgercover")
for s_ in (-1, 1):
	with tag(PAPERC, 0.95, grain=(1, 0, 0)):
		L.box((0.29, 0.38, 0.03), (lx + s_ * 0.152 * math.cos(lyaw), ly + s_ * 0.152 * math.sin(lyaw), TZ + 0.045), None, rot=(0, s_ * -0.05, lyaw), round_=0.006, name="ledgerpages")
	with tag(IRON, 0.25):
		for k in range(10):
			ln = RR.uniform(0.12, 0.22)
			ox = s_ * 0.152 - (0.22 - ln) / 2
			oy = 0.15 - k * 0.032
			L.box((ln, 0.005, 0.002), (lx + ox * math.cos(lyaw) - oy * math.sin(lyaw), ly + ox * math.sin(lyaw) + oy * math.cos(lyaw), TZ + 0.064), None, rot=(0, 0, lyaw), name="entry")
with tag(IRON, 0.08):
	L.lathe([(0, 0), (0.04, 0), (0.045, 0.04), (0.02, 0.06), (0, 0.06)], (lx + 0.42, ly + 0.12, TZ), None, seg=16, name="inkpot")
with tag(PAPERC, 0.9, grain=(0, 0, 1)):
	L.tube([(lx + 0.42, ly + 0.12, TZ + 0.05), (lx + 0.49, ly + 0.19, TZ + 0.3)], 0.004, None, seg=4, name="quill")
	L.leaf(0.2, 0.025, (lx + 0.44, ly + 0.14, TZ + 0.1), (0, -1.2, 0.8), None, curl=0.05, name="vane")
# coins
with tag(BRASS, 0.75):
	for k in range(7):
		L.cyl(0.016, 0.004 + 0.004 * (k % 3), (lx - 0.42 + RR.uniform(-0.05, 0.05), ly - 0.12 + RR.uniform(-0.05, 0.05), TZ), None, seg=12, name="coin")
# the hand scale hanging from the beam over the counter
hsx, hsy = 0.72, 1.3
with tag(IRON, 0.12):
	L.tube([(hsx, hsy, 2.38), (hsx, hsy, 1.55)], 0.009, None, seg=5, name="scalechain")
with tag(BRASS, 0.62):
	L.tube([(hsx - 0.28, hsy, 1.55), (hsx + 0.28, hsy, 1.53)], 0.008, None, seg=6, name="scalebeam")
	L.sphere(0.018, (hsx, hsy, 1.55), None, sub=2)
	for s_ in (-1, 1):
		px = hsx + 0.28 * s_
		pz = 1.2 + (0.02 if s_ > 0 else 0.0)
		for a in (0, 2.1, 4.2):
			L.tube([(px, hsy, 1.54), (px + 0.075 * math.cos(a), hsy + 0.075 * math.sin(a), pz + 0.02)], 0.0018, None, seg=3, name="cord")
		L.lathe([(0, 0), (0.08, 0.01), (0.09, 0.03), (0, 0.02)], (px, hsy, pz), None, seg=20, name="pan")
with tag(LIVING, 0.5, colour=LAV):
	for k in range(7):
		L.sphere(0.014, (hsx - 0.28 + RR.uniform(-0.04, 0.04), hsy + RR.uniform(-0.04, 0.04), 1.235), None, sub=1, scale=(1.6, 1, 1))
with tag(BRASS, 0.7):
	for k, r in enumerate([0.03, 0.024, 0.018]):
		L.cyl(r, 0.02, (hsx + 0.28, hsy, 1.225 + 0.02 * k), None, seg=14, name="weight")
# finished potions, labelled and tied, in a row
for k, (col, kind) in enumerate([(P_RED, "round"), (P_VIO, "tall"), (P_GRN, "round"), (P_TEAL, "phial"), (P_ROSE, "tall"), (P_GOLD, "round"), (P_GRN, "phial")]):
	px = 0.72 + 0.1 * k
	py = 1.45 + 0.04 * math.sin(k * 1.7)
	K.flask((px, py, TZ), 0.8 if kind != "phial" else 1.0, col, kind)
	with tag(PAPERC, 0.95):
		L.box((0.04, 0.004, 0.028), (px, py - 0.055 if kind != "phial" else py - 0.05, TZ + 0.05), None, rot=(0, 0, 0.05 * k), name="label")
# a wrapped parcel tied with string, a bunch of fresh herbs
with tag(PAPERC, 0.8, grain=(1, 0, 0)):
	L.box((0.26, 0.18, 0.1), (1.85, 1.12, TZ + 0.05), None, rot=(0, 0, 0.3), round_=0.015, name="parcel")
with tag(CLOTH, 0.2):
	L.tube([(1.85 - 0.12, 1.08, TZ + 0.1), (1.85 + 0.12, 1.16, TZ + 0.1)], 0.004, None, seg=4)
with tag(LIVING, 0.5, colour=SAGE):
	for k in range(6):
		a = 2.6 + RR.uniform(-0.3, 0.3)
		base = (2.35, 1.4, TZ + 0.01)
		end = (base[0] + 0.3 * math.cos(a), base[1] + 0.3 * math.sin(a), TZ + 0.03)
		L.tube([base, end], 0.005, None, seg=4)
		for j in range(4):
			t = 0.35 + 0.18 * j
			p = (base[0] + (end[0] - base[0]) * t, base[1] + (end[1] - base[1]) * t, TZ + 0.035)
			for sd in (-1, 1):
				L.leaf(0.06, 0.025, p, (0, -0.1, a + sd * 0.9), None, name="sageleaf")
# the lantern: the warm heart of the room
lan = K.lantern((1.66, 1.45, TZ), s=1.05)
K.light("point", (lan[0], lan[1] - 0.05, lan[2] + 0.02), energy=30, radius=0.03, warm=True)
# a second lantern hung by the shelves, so the goods glow
lan2 = K.lantern((-1.75, 2.45, 1.6), s=0.9, hang=2.36)
K.light("point", (lan2[0] + 0.1, lan2[1] - 0.1, lan2[2] - 0.05), energy=8, radius=0.03, warm=True)
# a guttering tallow candle on a dish at the far end
with tag(STONE, 0.55):
	L.lathe([(0, 0), (0.07, 0), (0.09, 0.02), (0, 0.015)], (0.68, 1.12, TZ), None, seg=16)
gc = K.candle((0.68, 1.12, TZ + 0.01), h=0.07, r=0.035)
K.light("point", (gc[0] - 0.05, gc[1] - 0.1, gc[2] + 0.05), energy=5, radius=0.02, warm=True)

# ------------------------------------------------------------------ hanging from the beams
bunches = [(-2.1, 2.45, SAGE, TANSY), (-1.6, 2.5, LEAF, None), (-1.05, 2.47, OLIVE, LAV), (-0.4, 2.45, RUE, None), (0.25, 2.43, SAGE, ROSE),
	(0.9, 2.42, LEAF, TANSY), (1.6, 2.4, OLIVE, None), (2.2, 2.38, RUE, HIP), (-1.9, 3.8, OLIVE, None), (-0.9, 3.85, SAGE, LAV), (0.5, 3.8, LEAF, None), (1.5, 3.78, RUE, ROSE)]
for k, (x, y, c, f) in enumerate(bunches):
	K.herb_bunch((x, y, 2.36), RR.uniform(0.28, 0.42), c, seed=400 + k, flower=f, n=RR.randrange(7, 11))
# onion and garlic plaits
for (x, y, col, r) in [(-2.35, 1.05, ONION, 0.05), (1.95, 1.05, GARLIC, 0.04), (2.3, 3.8, ONION, 0.05)]:
	with tag(CLOTH, 0.4):
		L.tube([(x, y, 2.36), (x, y, 1.7)], 0.01, None, seg=4)
	with tag(LIVING, 0.6, colour=col):
		for k in range(9):
			L.sphere(r, (x + 0.04 * math.sin(k * 2.1), y + 0.03 * math.cos(k * 2.1), 2.28 - k * 0.07), None, sub=2, scale=(1, 1, 0.9))

# ------------------------------------------------------------------ outside
GZ = lambda x, y: K.ground_z(x, y, base=0.25) - 0.13 * max(0.0, y - 8)
K.terrain(-60, 60, Y1 + T + 0.05, 150, 60, 60, zf=GZ)
for (x, y, h, s) in [(-2.4, 9.0, 11, 1), (5.2, 9.5, 12, 2), (-6.5, 13, 13, 3), (8.5, 15, 13, 4), (-10, 20, 12, 6)]:
	K.pine(x, y, h, z0=GZ(x, y) - 0.2, seed=s)
for i in range(60):
	x = RR.uniform(-90, 90)
	y = RR.uniform(85, 130)
	K.pine(x, y, RR.uniform(7, 12), z0=GZ(x, y) - 0.2, seed=500 + i, tiers=6, far=True)
# footprints in the snow, leading to the door
with tag(DEFAULT, 0.35, lines=False):
	for k in range(10):
		px = dx + 0.18 * (1 if k % 2 else -1) + 0.15 * k
		py = Y1 + T + 0.5 + 0.6 * k
		o = L.cyl(0.08, 0.02, (px, py, GZ(px, py) + 0.01), None, seg=12, name="print")
		o.scale = (0.7, 1.4, 1)

# ------------------------------------------------------------------ light and camera
K.light("sun", (-0.62, -0.62, -0.45), strength=5.0, angle=0.8, warm=False)
cam = L.camera((1.2, -0.45, 1.66), (-0.5, 4.0, 1.02), lens=24)
if MODE == "wb":
	L.engine_workbench()
	L.render(os.path.join(OUTDIR, "wb.png"), WIDTH)
else:
	K.render_passes(OUTDIR, WIDTH, moon=[0.748, 0.315, 0.032], ambient=0.025, meta={"tone": [0.05, 0.5], "warm": [0.12, 0.5], "gamma": 1.0}, samples=8 if MODE == "preview" else 32)
