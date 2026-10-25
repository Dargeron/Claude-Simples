"""House interior 13: the Greenhouse, a glass lean-to against the house.

Small panes in a wooden frame, frost creeping up the glass, deep snow pressed
against it, the pines and the moon beyond. Inside, tiered staging of pots and
seedlings, a raised bed, seed trays, a watering can, an iron stove and a
lantern. The plants are the only full colour. See house_kit.py and
house_print_post.py.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/13_greenhouse.py -- <passes_dir> <width> [preview|wb]
	python3 tools/blender/concepts/house_print_post.py <passes_dir> 13_greenhouse.png
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import lib as L
import house_kit as K
from house_kit import tag, WOOD, PLASTER, STONE, IRON, FLOOR, CLOTH, LIVING, BRASS, PAPERC, FLAME, FROST, SNOW, DEFAULT

OUTDIR = L.ARGS[0] if L.ARGS else "/tmp/gh_passes"
WIDTH = int(L.ARGS[1]) if len(L.ARGS) > 1 else 800
MODE = L.ARGS[2] if len(L.ARGS) > 2 else ""
L.reset()
RR = random.Random(133)

GX, GY, ZH, ZL = 3.4, 5.6, 3.2, 2.15     # width, length, roof at the house wall, roof at the glass wall
SILL = 0.55                              # low brick wall under the glass
LEAVES = ["4f8a3a", "5f9a3e", "3f7a4a", "7f9f5a", "6a9a3a", "4f9688", "8a9640", "3d8a5a"]
FLOWERS = ["c4506a", "7d5cb8", "d6aa2c", "e07a3a", "b8322a", "9a5cc0", "e0c040"]


def roof_z(x):
	return ZH + (ZL - ZH) * x / GX


# ------------------------------------------------------------------ the house wall (stone), with a doorway home
DOOR_Y = (0.55, 1.45)
K.wall_box((0.6, GY + 1.2, ZH + 0.6), (-0.3, GY / 2, (ZH + 0.6) / 2), STONE, 0.58, grain=(0, 1, 0),
	openings=[((1.0, DOOR_Y[1] - DOOR_Y[0], 2.0 * 2), (-0.3, (DOOR_Y[0] + DOOR_Y[1]) / 2, 0.0))])
# coursed stones proud of the wall face
rr = random.Random(4)
z = 0.0
row = 0
while z < ZH:
	h = rr.uniform(0.2, 0.3)
	y = -0.2 - (0.15 if row % 2 else 0.0)
	while y < GY + 0.1:
		w = rr.uniform(0.3, 0.55)
		ya, yb = max(y, 0.0), min(y + w, GY)
		in_door = yb > DOOR_Y[0] - 0.08 and ya < DOOR_Y[1] + 0.08 and z < 2.05
		if yb - ya > 0.08 and not in_door and z + h < roof_z(0.0) + 0.1:
			with tag(STONE, rr.uniform(0.48, 0.66), grain=(0, 1, rr.uniform(-0.1, 0.1))):
				L.box((0.06, yb - ya - 0.03, h - 0.03), (0.02, (ya + yb) / 2, z + h / 2), None, round_=0.015, name="stone")
		y += w
	z += h
	row += 1
# door frame and the door standing ajar; warm light from the house beyond
with tag(WOOD, 0.25):
	for y in DOOR_Y:
		L.box((0.62, 0.1, 2.05), (-0.3, y, 1.02), None, name="doorpost")
	L.box((0.64, DOOR_Y[1] - DOOR_Y[0] + 0.2, 0.14), (-0.3, (DOOR_Y[0] + DOOR_Y[1]) / 2, 2.07), None, name="doorhead")
with tag(WOOD, 0.36, grain=(0, 0, 1)):
	d = L.box((0.05, DOOR_Y[1] - DOOR_Y[0] - 0.02, 1.98), (0.0, (DOOR_Y[1] - DOOR_Y[0]) / 2, 0.99), None, name="door")
	d.location = (0.02, DOOR_Y[0] + 0.0, 0.0)
	d.rotation_euler.z = math.radians(-62)
with tag(PLASTER, 0.8, grain=(0, 1, 0)):
	L.box((0.05, 2.0, 2.4), (-1.6, 1.0, 1.2), None, name="housewall_in")
	L.box((1.4, 0.05, 2.4), (-0.9, 0.0, 1.2), None, name="housewall_in")
	L.box((1.4, 0.05, 2.4), (-0.9, 2.0, 1.2), None, name="housewall_in")
with tag(FLOOR, 0.5, grain=(1, 0, 0)):
	L.box((1.6, 2.2, 0.05), (-0.85, 1.0, -0.02), None, name="housefloor")
with tag(WOOD, 0.3):
	L.box((0.4, 0.5, 0.8), (-1.35, 1.4, 0.4), None, name="housechest")
K.light("point", (-0.9, 0.7, 1.6), energy=55, radius=0.1, warm=True)

# ------------------------------------------------------------------ floor: a brick path and gravel
with tag(STONE, 0.45, grain=(1, 0, 0)):
	L.box((GX + 0.6, GY + 0.6, 0.1), (GX / 2, GY / 2, -0.05), None, name="gravel")
for j in range(int(GY / 0.11)):
	y = 0.05 + j * 0.11
	off = 0.1 if j % 2 else 0.0
	for i in range(4):
		x = 0.75 + off + i * 0.205
		with tag(STONE, RR.uniform(0.42, 0.58), grain=(1, 0, 0)):
			L.box((0.19, 0.095, 0.04), (x, y, 0.01), None, name="brick")

# ------------------------------------------------------------------ the glass: brick sill wall, posts, rafters, glazing bars
with tag(STONE, 0.5, grain=(0, 1, 0)):
	L.box((0.3, GY + 0.3, SILL), (GX + 0.15, GY / 2, SILL / 2), None, name="sillwall")
	L.box((GX + 0.3, 0.3, SILL), (GX / 2, GY + 0.15, SILL / 2), None, name="sillwall")
with tag(WOOD, 0.3):
	L.box((0.34, GY + 0.36, 0.06), (GX + 0.15, GY / 2, SILL + 0.03), None, name="sillplate")
	L.box((GX + 0.36, 0.34, 0.06), (GX / 2, GY + 0.15, SILL + 0.03), None, name="sillplate")
NP = 6
posts_y = [GY * k / NP for k in range(NP + 1)]
for k, y in enumerate(posts_y):
	K.beam((GX + 0.1, y, SILL), (GX + 0.1, y, ZL), 0.09, 0.09, val=0.28, seed=k)
	K.beam((0.0, y, ZH), (GX + 0.16, y, ZL - 0.02), 0.08, 0.12, val=0.28, seed=20 + k)
K.beam((GX + 0.1, -0.1, ZL), (GX + 0.1, GY + 0.1, ZL), 0.12, 0.12, val=0.26, seed=40)
K.beam((0.02, -0.1, ZH), (0.02, GY + 0.1, ZH), 0.14, 0.14, val=0.26, seed=41)
NE = 4
for k in range(NE + 1):
	x = GX * k / NE
	K.beam((x, GY + 0.1, SILL), (x, GY + 0.1, roof_z(x)), 0.09, 0.09, val=0.28, seed=60 + k)
K.beam((0, GY + 0.1, roof_z(0) - 0.02), (GX, GY + 0.1, roof_z(GX) - 0.02), 0.1, 0.1, val=0.28, seed=70)
# glazing bars: small panes
with tag(WOOD, 0.34):
	for k in range(NP):
		y0, y1 = posts_y[k], posts_y[k + 1]
		for j in range(1, 3):
			y = y0 + (y1 - y0) * j / 3
			L.tube([(GX + 0.1, y, SILL), (GX + 0.1, y, ZL)], 0.014, None, seg=4, name="gbar")
			L.tube([(0.05, y, roof_z(0.05)), (GX + 0.1, y, ZL)], 0.014, None, seg=4, name="gbar")
	for z in [SILL + (ZL - SILL) * j / 4 for j in range(1, 4)]:
		L.tube([(GX + 0.1, 0.0, z), (GX + 0.1, GY, z)], 0.014, None, seg=4, name="gbar")
	for f in [j / 5 for j in range(1, 5)]:
		x = GX * f
		L.tube([(x, 0.0, roof_z(x)), (x, GY, roof_z(x))], 0.014, None, seg=4, name="gbar")
	for k in range(NE):
		for j in range(1, 3):
			x = GX * (k + j / 3) / NE
			L.tube([(x, GY + 0.1, SILL), (x, GY + 0.1, roof_z(x))], 0.014, None, seg=4, name="gbar")
	for z in [SILL + (ZL - SILL) * j / 4 for j in range(1, 5)]:
		L.tube([(0.0, GY + 0.1, z), (GX, GY + 0.1, z)], 0.014, None, seg=4, name="gbar")
# frost creeping up the side and end panes, glints
for k in range(NP):
	y0, y1 = posts_y[k], posts_y[k + 1]
	K.winter_glass(GX + 0.08, (y0 + y1) / 2, SILL + 0.03, ZL - 0.02, y1 - y0, axis="x", panes=(3, 4), out=0.0, seed=80 + k, frost=0.8)
for k in range(NE):
	x0, x1 = GX * k / NE, GX * (k + 1) / NE
	K.winter_glass((x0 + x1) / 2, GY + 0.08, SILL + 0.03, roof_z(x1) - 0.02, x1 - x0, axis="y", panes=(3, 4), out=0.0, seed=90 + k, frost=0.8)
# snow lying on the roof glass, seen from below as pale patches
with tag(FROST, 1.0, bright=True, lines=True):
	for k in range(NP):
		for f0 in (0.0, 0.2, 0.4):
			if RR.random() < 0.5:
				continue
			y0, y1 = posts_y[k] + 0.03, posts_y[k + 1] - 0.03
			x0, x1 = GX * f0 + 0.03, GX * (f0 + 0.2) - 0.03
			pts = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
			o = L.poly_prism(pts, 0, 0.01, None, name="roofsnow")
			o.location.z = 0
			for v in o.data.vertices:
				v.co.z = roof_z(v.co.x) + 0.04 + v.co.z
	# drifts slumped against the end glass, seen through it, are outside geometry (below)

# ------------------------------------------------------------------ staging: three tiers of pots against the house wall
SX0 = 0.08
tiers = [(0.95, 0.75, 0.55), (0.65, 1.15, 0.42), (0.35, 1.55, 0.3)]   # (x centre, top z, depth)
SY0, SY1 = 1.7, 4.0
for (xc, zt, dp) in tiers:
	with tag(WOOD, 0.4, grain=(0, 1, 0)):
		for k in range(3):
			L.box((dp / 3 - 0.01, SY1 - SY0, 0.04), (xc - dp / 2 + dp * (k + 0.5) / 3, (SY0 + SY1) / 2, zt), None, name="slat")
for y in [SY0 + (SY1 - SY0) * k / 4 for k in range(5)]:
	for (xc, zt, dp) in tiers:
		K.beam((xc, y, 0), (xc, y, zt - 0.02), 0.06, 0.06, val=0.3, seed=int(y * 10 + zt * 7))
	K.beam((0.3, y, 1.53), (1.2, y, 0.73), 0.05, 0.05, val=0.3, seed=int(y * 13))
k = 0
for (xc, zt, dp) in tiers:
	y = SY0 + 0.12
	while y < SY1 - 0.12:
		r = RR.uniform(0.07, 0.12)
		h = RR.uniform(0.25, 0.65) * (1.2 if zt < 0.8 else 0.9)
		fl = RR.choice(FLOWERS) if RR.random() < 0.45 else None
		K.potted((xc + RR.uniform(-0.05, 0.05), y + r, zt + 0.02), r, r * 1.3, RR.choice(LEAVES), flower_col=fl,
			height=h, stems=RR.randrange(4, 8), leaf_len=RR.uniform(0.1, 0.18), seed=300 + k, pot_val=RR.uniform(0.5, 0.7),
			flower=RR.choice(["spike", "ball"]))
		y += 2 * r + RR.uniform(0.03, 0.1)
		k += 1

# ------------------------------------------------------------------ raised bed in the middle
BX0, BX1, BY0, BY1, BH = 1.35, 2.25, 1.7, GY - 0.5, 0.48
with tag(WOOD, 0.35, grain=(0, 1, 0)):
	for z in (0.08, 0.24, 0.4):
		L.box((0.05, BY1 - BY0, 0.15), (BX0, (BY0 + BY1) / 2, z), None, name="bedside")
		L.box((0.05, BY1 - BY0, 0.15), (BX1, (BY0 + BY1) / 2, z), None, name="bedside")
with tag(WOOD, 0.35, grain=(1, 0, 0)):
	for z in (0.08, 0.24, 0.4):
		L.box((BX1 - BX0, 0.05, 0.15), ((BX0 + BX1) / 2, BY0, z), None, name="bedend")
		L.box((BX1 - BX0, 0.05, 0.15), ((BX0 + BX1) / 2, BY1, z), None, name="bedend")
with tag(STONE, 0.18):
	L.box((BX1 - BX0 - 0.05, BY1 - BY0 - 0.05, 0.05), ((BX0 + BX1) / 2, (BY0 + BY1) / 2, BH - 0.04), None, name="soil")
for j in range(9):
	y = BY0 + 0.25 + j * (BY1 - BY0 - 0.5) / 8
	for i, x in enumerate((BX0 + 0.25, BX1 - 0.25)):
		h = RR.uniform(0.35, 0.8)
		fc = RR.choice(FLOWERS) if RR.random() < 0.5 else None
		K.flowering((x + RR.uniform(-0.05, 0.05), y, BH - 0.02), RR.choice(LEAVES), fc, h, RR.randrange(5, 9), RR.uniform(0.14, 0.24), 600 + j * 2 + i, spread=0.4, flower=RR.choice(["spike", "ball"]))
# a label stick and a dibber
with tag(PAPERC, 0.9):
	for j in range(4):
		L.box((0.03, 0.006, 0.12), ((BX0 + BX1) / 2, BY0 + 0.6 + j * 0.9, BH + 0.04), None, rot=(0.15, 0, 0), name="label")

# ------------------------------------------------------------------ potting bench along the glass, seed trays, watering can
PX0, PX1, PZ = GX - 0.62, GX - 0.02, 0.82
PY0, PY1 = 0.5, 3.4
with tag(WOOD, 0.42, grain=(0, 1, 0)):
	for k in range(4):
		w = (PX1 - PX0) / 4
		L.box((w - 0.01, PY1 - PY0, 0.05), (PX0 + w * (k + 0.5), (PY0 + PY1) / 2, PZ - 0.025), None, name="benchtop")
	L.box((PX1 - PX0, PY1 - PY0, 0.03), ((PX0 + PX1) / 2, (PY0 + PY1) / 2, 0.25), None, name="benchshelf")
for (x, y) in [(PX0 + 0.05, PY0 + 0.05), (PX1 - 0.05, PY0 + 0.05), (PX0 + 0.05, PY1 - 0.05), (PX1 - 0.05, PY1 - 0.05)]:
	K.beam((x, y, 0), (x, y, PZ - 0.05), 0.07, 0.07, val=0.3, seed=int(x * 10 + y * 3))
# seed trays with rows of seedlings
for t, ty in enumerate([PY0 + 0.3, PY0 + 0.85, PY0 + 1.45]):
	with tag(WOOD, 0.5, grain=(0, 1, 0)):
		L.box((0.42, 0.5, 0.06), ((PX0 + PX1) / 2, ty, PZ + 0.03), None, name="tray")
	with tag(STONE, 0.2):
		L.box((0.38, 0.46, 0.02), ((PX0 + PX1) / 2, ty, PZ + 0.06), None, name="traysoil")
	with tag(LIVING, 0.5, colour=["7fbf4a", "6aaa44", "8acb5a"][t]):
		for i in range(5):
			for j in range(6):
				p = ((PX0 + PX1) / 2 - 0.16 + i * 0.08, ty - 0.2 + j * 0.08, PZ + 0.07)
				L.tube([p, (p[0], p[1], p[2] + 0.04)], 0.003, None, seg=3, name="seedstem")
				for sd in (-1, 1):
					L.leaf(0.025, 0.012, (p[0], p[1], p[2] + 0.04), (0, -0.3, sd * 1.57 + RR.uniform(-0.3, 0.3)), None, curl=0.1, name="cotyledon")
# pots, a trowel and the watering can on the bench
for k in range(4):
	K.potted((PX0 + 0.15 + 0.1 * (k % 2), PY1 - 0.9 + 0.22 * k, PZ), 0.07, 0.09, RR.choice(LEAVES), height=0.18, stems=3, leaf_len=0.05, seed=700 + k)
for k in range(5):
	with tag(STONE, 0.62):
		L.lathe([(0, 0), (0.05, 0), (0.07, 0.09), (0.075, 0.1), (0, 0.09)], (PX1 - 0.12, PY1 - 0.5 + 0.0, PZ + 0.07 * k), None, seg=16, name="stackpot")
with tag(IRON, 0.55):
	wcx, wcy = PX0 + 0.2, PY1 - 0.25
	L.lathe([(0, 0), (0.1, 0), (0.11, 0.18), (0.09, 0.2), (0, 0.2)], (wcx, wcy, PZ), None, seg=24, name="can")
	L.tube([(wcx, wcy - 0.08, PZ + 0.05), (wcx, wcy - 0.3, PZ + 0.25)], 0.014, None, r_end=0.01, seg=6, name="spout")
	L.lathe([(0.0, 0), (0.035, 0.0), (0.035, 0.012), (0, 0.012)], (wcx, wcy - 0.31, PZ + 0.25), None, seg=12, rot=(math.radians(-50), 0, 0), name="rose")
	L.tube([(wcx, wcy + 0.08, PZ + 0.2), (wcx, wcy + 0.02, PZ + 0.32), (wcx, wcy - 0.06, PZ + 0.2)], 0.01, None, seg=5, name="canhandle")
with tag(IRON, 0.6):
	L.tube([(PX0 + 0.35, PY0 + 1.9, PZ + 0.01), (PX0 + 0.45, PY0 + 2.05, PZ + 0.01)], 0.02, None, seg=4, name="trowel")
with tag(WOOD, 0.3):
	L.tube([(PX0 + 0.45, PY0 + 2.05, PZ + 0.015), (PX0 + 0.52, PY0 + 2.18, PZ + 0.015)], 0.014, None, seg=5)
# sacks of compost and stacked pots under the bench
with tag(CLOTH, 0.6, grain=(0, 0, 1)):
	L.sphere(0.2, (PX0 + 0.3, PY0 + 0.6, 0.45), None, scale=(1, 1.3, 0.9), sub=3, name="sack")
for k in range(6):
	with tag(STONE, 0.62):
		L.lathe([(0, 0), (0.07, 0), (0.1, 0.13), (0.105, 0.14), (0, 0.13)], (PX0 + 0.3, PY0 + 1.4 + 0.25 * (k % 3), 0.27 + 0.12 * (k // 3)), None, seg=16, name="stackpot")

# ------------------------------------------------------------------ the iron stove, its pipe, and a lantern
STX, STY = 3.0, 4.45
with tag(IRON, 0.1):
	L.lathe([(0, 0), (0.24, 0), (0.26, 0.05), (0.26, 0.55), (0.22, 0.62), (0, 0.62)], (STX, STY, 0.2), None, seg=24, name="stove")
	for a in (0.5, 2.6, 4.7):
		L.tube([(STX + 0.18 * math.cos(a), STY + 0.18 * math.sin(a), 0.22), (STX + 0.24 * math.cos(a), STY + 0.24 * math.sin(a), 0.0)], 0.025, None, seg=5)
	L.tube([(STX, STY, 0.8), (STX, STY, roof_z(STX) + 0.5)], 0.055, None, seg=12, name="flue")
	L.cyl(0.29, 0.03, (STX, STY, 0.82), None, seg=24, name="stovetop")
	for k in range(5):
		L.tube([(STX + 0.27 * math.cos(-2.65 + 0.12 * k), STY + 0.27 * math.sin(-2.65 + 0.12 * k), 0.32), (STX + 0.27 * math.cos(-2.65 + 0.12 * k), STY + 0.27 * math.sin(-2.65 + 0.12 * k), 0.52)], 0.008, None, seg=4, name="grate")
with tag(FLAME, 1.0, flame=True):
	for k in range(12):
		a = -2.4 + RR.uniform(-0.3, 0.3)
		L.sphere(0.03, (STX + 0.25 * math.cos(a), STY + 0.25 * math.sin(a), 0.33 + RR.uniform(0, 0.16)), None, sub=1)
K.light("point", (STX - 0.3, STY - 0.4, 0.45), energy=45, radius=0.1, warm=True)
# a kettle on the stove
with tag(IRON, 0.2):
	L.lathe([(0, 0), (0.1, 0), (0.12, 0.08), (0.08, 0.15), (0.03, 0.16), (0, 0.16)], (STX, STY, 0.85), None, seg=20, name="kettle")
	L.tube([(STX + 0.1, STY, 0.9), (STX + 0.2, STY, 1.0)], 0.012, None, seg=5)
# the lantern hanging from a rafter over the bed
lan = K.lantern((1.8, 2.75, 1.95), s=1.0, hang=roof_z(1.8) - 0.05)
K.light("point", (lan[0], lan[1], lan[2]), energy=12, radius=0.03, warm=True)
# a crow outside, perched on the end frame, watching
with tag(DEFAULT, 0.03, grain=(0, 1, 0)):
	crx, cry, crz = 2.55, GY + 0.22, roof_z(2.55) + 0.02
	L.sphere(0.09, (crx, cry, crz + 0.12), None, scale=(1.3, 0.75, 0.85), sub=2, name="crow")
	L.sphere(0.06, (crx - 0.11, cry - 0.02, crz + 0.23), None, sub=2, name="crowhead")
	L.cyl(0.02, 0.08, (crx - 0.15, cry - 0.02, crz + 0.23), None, seg=8, r2=0.0, rot=(0, math.radians(-100), 0), name="beak")
	L.tube([(crx + 0.08, cry, crz + 0.1), (crx + 0.25, cry + 0.02, crz + 0.02)], 0.045, None, r_end=0.012, seg=6, name="tail")
# a mandrake in a pot on the sill wall, strange and pale
mdx, mdy = BX1 - 0.12, BY0 + 0.12
K.potted((mdx, mdy, BH - 0.03), 0.1, 0.14, "6f8f4a", height=0.3, stems=6, leaf_len=0.13, seed=901)
with tag(LIVING, 0.7, colour="d9c08a"):
	# the root's pale shoulders heaving out of the soil, two tiny arms
	L.sphere(0.05, (mdx, mdy, BH + 0.1), None, sub=2, scale=(1, 1, 0.8), name="mandrake")
	for sd in (-1, 1):
		L.tube([(mdx + sd * 0.04, mdy - 0.01, BH + 0.1), (mdx + sd * 0.08, mdy - 0.03, BH + 0.13)], 0.01, None, r_end=0.004, seg=5, name="mandrake_arm")

# ------------------------------------------------------------------ outside: snow banked against the glass, pines, the far forest
def gz(x, y):
	if x < GX + 0.2 and y < GY + 0.2:
		return -1.0          # no snow inside the glasshouse or under the house
	z = K.ground_z(x, y, base=0.1)
	d = max(0.0, x - GX - 0.3) if y < GY + 0.3 else max(0.0, y - GY - 0.3)
	if x < GX + 0.3 and y < GY + 0.3:
		d = 0.0
	z += 0.85 * math.exp(-d / 1.6) - 0.1 * max(0.0, math.hypot(x - 2, y - 3) - 12)
	return z


K.terrain(-40, 80, -20, 120, 70, 80, zf=gz)
for (x, y, h, s) in [(7.5, 2.0, 12, 1), (10.5, 8.0, 13, 2), (9.0, 15.0, 11, 3), (13, 3, 14, 4), (-4.5, 13, 13, 5), (14, 18, 10, 6)]:
	K.pine(x, y, h, z0=gz(x, y) - 0.2, seed=s)
for i in range(70):
	a = RR.uniform(-0.3, 1.8)
	dd = RR.uniform(70, 110)
	x, y = 2 + dd * math.cos(a), 3 + dd * math.sin(a)
	K.pine(x, y, RR.uniform(7, 12), z0=gz(x, y) - 0.2, seed=900 + i, tiers=6, far=True)
# a few drifts heaped right against the side glass, irregular
with tag(SNOW, 1.0, grain=(0, 1, 0)):
	for k in range(7):
		y = 0.3 + k * 0.85
		L.sphere(1.0, (GX + 0.6, y, 0.55 + 0.25 * math.sin(k * 1.9)), None, scale=(0.55, 0.6, 0.45), sub=3, name="drift")
	for k in range(4):
		x = 0.4 + k * 0.85
		L.sphere(1.0, (x, GY + 0.6, 0.6 + 0.2 * math.sin(k * 2.3)), None, scale=(0.6, 0.5, 0.42), sub=3, name="drift")

# ------------------------------------------------------------------ light and camera
K.light("sun", (-0.35, -0.85, -0.5), strength=4.5, angle=0.6, warm=False)
cam = L.camera((1.05, 0.15, 1.62), (2.05, 5.3, 1.42), lens=24)
if MODE == "wb":
	L.engine_workbench()
	L.render(os.path.join(OUTDIR, "wb.png"), WIDTH)
else:
	K.render_passes(OUTDIR, WIDTH, moon=[0.43, 0.34, 0.042], ambient=0.03, meta={"tone": [0.05, 0.5], "warm": [0.12, 0.5], "gamma": 1.0}, samples=8 if MODE == "preview" else 32)
