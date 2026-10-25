"""House interior 13: the Greenhouse, a glass lean-to against the house.

A few strong wooden ribs and big panes, snow lying on the roof glass, deep
drifts pressed against the walls, the pines and the big moon beyond. Inside,
three tiers of pots against the stone wall of the house, a raised bed along
the glass, seed trays on the sill, an iron stove glowing in the corner, and
the door home standing open on a warm room. The plants are the only full
colour. See house_kit.py and house_print_post.py.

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


# ------------------------------------------------------------------ the house wall (stone), with the door home
DOOR_Y = (3.3, 4.2)
DH = 2.0
K.wall_box((0.6, GY + 1.2, ZH + 0.6), (-0.3, GY / 2, (ZH + 0.6) / 2), STONE, 0.58, grain=(0, 1, 0),
	openings=[((1.0, DOOR_Y[1] - DOOR_Y[0], DH * 2), (-0.3, (DOOR_Y[0] + DOOR_Y[1]) / 2, 0.0))])
rr = random.Random(4)
z = 0.0
row = 0
while z < ZH:
	h = rr.uniform(0.22, 0.32)
	y = -0.2 - (0.17 if row % 2 else 0.0)
	while y < GY + 0.1:
		w = rr.uniform(0.35, 0.6)
		ya, yb = max(y, 0.0), min(y + w, GY)
		in_door = yb > DOOR_Y[0] - 0.08 and ya < DOOR_Y[1] + 0.08 and z < DH + 0.05
		if yb - ya > 0.08 and not in_door and z + h < roof_z(0.0) + 0.1:
			with tag(STONE, rr.uniform(0.48, 0.66), grain=(0, 1, rr.uniform(-0.1, 0.1))):
				L.box((0.06, yb - ya - 0.03, h - 0.03), (0.02, (ya + yb) / 2, z + h / 2), None, round_=0.015, name="stone")
		y += w
	z += h
	row += 1
with tag(WOOD, 0.25):
	for y in DOOR_Y:
		L.box((0.62, 0.1, DH + 0.05), (-0.3, y, (DH + 0.05) / 2), None, name="doorpost")
	L.box((0.64, DOOR_Y[1] - DOOR_Y[0] + 0.25, 0.16), (-0.3, (DOOR_Y[0] + DOOR_Y[1]) / 2, DH + 0.08), None, name="doorhead")
# the door swung back into the house
with tag(WOOD, 0.36, grain=(0, 0, 1)):
	d = L.box((0.05, DOOR_Y[1] - DOOR_Y[0] - 0.02, DH - 0.02), (0.0, (DOOR_Y[1] - DOOR_Y[0]) / 2, (DH - 0.02) / 2), None, name="door")
	d.location = (-0.6, DOOR_Y[0], 0.0)
	d.rotation_euler.z = math.radians(-115)
# the warm room beyond: plaster walls, a table with a candle, a chair, a hanging bunch
with tag(PLASTER, 0.85, grain=(0, 1, 0)):
	L.box((0.05, 2.6, 2.5), (-2.4, 3.75, 1.25), None, name="housewall_in")
	L.box((1.9, 0.05, 2.5), (-1.45, 2.45, 1.25), None, name="housewall_in")
	L.box((1.9, 0.05, 2.5), (-1.45, 5.05, 1.25), None, name="housewall_in")
	L.box((1.9, 2.6, 0.05), (-1.45, 3.75, 2.5), None, name="houseceil")
with tag(FLOOR, 0.55, grain=(1, 0, 0)):
	L.box((1.9, 2.6, 0.05), (-1.45, 3.75, -0.02), None, name="housefloor")
with tag(WOOD, 0.25):
	L.box((0.6, 0.9, 0.05), (-1.95, 3.85, 0.78), None, name="housetable")
	for (x, y) in [(-2.2, 3.45), (-1.7, 3.45), (-2.2, 4.25), (-1.7, 4.25)]:
		L.box((0.05, 0.05, 0.78), (x, y, 0.39), None)
	L.box((0.4, 0.4, 0.04), (-1.2, 4.75, 0.45), None, name="chair")
	L.box((0.04, 0.4, 0.5), (-1.0, 4.75, 0.7), None, name="chairback")
	for (x, y) in [(-1.38, 4.57), (-1.02, 4.57), (-1.38, 4.93), (-1.02, 4.93)]:
		L.box((0.04, 0.04, 0.45), (x, y, 0.22), None)
hc = K.candle((-1.95, 3.75, 0.8), h=0.18, r=0.03)
K.herb_bunch((-1.6, 3.0, 2.47), 0.35, "7f9f5a", seed=77, flower="d6aa2c")
K.light("point", (-1.5, 3.7, 1.4), energy=70, radius=0.2, warm=True, reach=3.6)
# the light thrown out through the doorway onto the floor, a warm wedge as in the snow-hut print
K.light("spot", (-1.6, 3.75, 1.5), (1.6, 3.6, 0.0), energy=420, angle=48, blend=0.15, radius=0.05, warm=True, reach=4.5)

# ------------------------------------------------------------------ floor: a brick path down the middle, gravel
with tag(STONE, 0.45, grain=(1, 0, 0)):
	L.box((GX + 0.6, GY + 0.6, 0.1), (GX / 2, GY / 2, -0.05), None, name="gravel")
for j in range(int(GY / 0.11)):
	y = 0.05 + j * 0.11
	off = 0.1 if j % 2 else 0.0
	for i in range(4):
		x = 1.15 + off + i * 0.205
		with tag(STONE, RR.uniform(0.5, 0.62), grain=(1, 0, 0)):
			L.box((0.19, 0.095, 0.04), (x, y, 0.01), None, name="brick")

# ------------------------------------------------------------------ the frame: sill walls, a few strong ribs, big panes
with tag(STONE, 0.5, grain=(0, 1, 0)):
	L.box((0.3, GY + 0.3, SILL), (GX + 0.15, GY / 2, SILL / 2), None, name="sillwall")
	L.box((GX + 0.3, 0.3, SILL), (GX / 2, GY + 0.15, SILL / 2), None, name="sillwall")
with tag(WOOD, 0.3):
	L.box((0.36, GY + 0.36, 0.06), (GX + 0.15, GY / 2, SILL + 0.03), None, name="sillplate")
	L.box((GX + 0.36, 0.36, 0.06), (GX / 2, GY + 0.15, SILL + 0.03), None, name="sillplate")
NP = 4
posts_y = [GY * k / NP for k in range(NP + 1)]
for k, y in enumerate(posts_y):
	K.beam((GX + 0.1, y, SILL), (GX + 0.1, y, ZL), 0.11, 0.11, val=0.24, seed=k)
	K.beam((0.0, y, ZH), (GX + 0.16, y, ZL - 0.02), 0.1, 0.15, val=0.24, seed=20 + k)
K.beam((GX + 0.1, -0.1, ZL), (GX + 0.1, GY + 0.1, ZL), 0.14, 0.14, val=0.24, seed=40)
K.beam((0.02, -0.1, ZH), (0.02, GY + 0.1, ZH), 0.16, 0.16, val=0.24, seed=41)
K.beam((GX * 0.5, -0.1, roof_z(GX * 0.5)), (GX * 0.5, GY + 0.1, roof_z(GX * 0.5)), 0.07, 0.07, val=0.26, seed=42)
NE = 3
for k in range(NE + 1):
	x = GX * k / NE
	K.beam((x, GY + 0.1, SILL), (x, GY + 0.1, roof_z(x)), 0.11, 0.11, val=0.24, seed=60 + k)
K.beam((0, GY + 0.1, roof_z(0) - 0.02), (GX, GY + 0.1, roof_z(GX) - 0.02), 0.1, 0.1, val=0.24, seed=70)
# one thin glazing bar across each wall
with tag(WOOD, 0.3):
	L.tube([(GX + 0.1, 0.0, 1.45), (GX + 0.1, GY, 1.45)], 0.016, None, seg=4, name="gbar")
	L.tube([(0.0, GY + 0.1, 1.45), (GX, GY + 0.1, 1.45)], 0.016, None, seg=4, name="gbar")
# frost along the bottoms of the panes, sparse
for k in range(NP):
	y0, y1 = posts_y[k], posts_y[k + 1]
	K.winter_glass(GX + 0.08, (y0 + y1) / 2, SILL + 0.03, ZL - 0.02, y1 - y0, axis="x", panes=(1, 2), out=0.0, seed=80 + k, frost=0.35)
for k in range(NE):
	x0, x1 = GX * k / NE, GX * (k + 1) / NE
	K.winter_glass((x0 + x1) / 2, GY + 0.08, SILL + 0.03, roof_z(x1) - 0.02, x1 - x0, axis="y", panes=(1, 2), out=0.0, seed=90 + k, frost=0.35)
# snow lying on the roof glass: solid white shapes, deep at the eave, ragged where the wind bared the glass
with tag(FROST, 1.0, bright=True):
	for k in range(NP):
		y0, y1 = posts_y[k] + 0.06, posts_y[k + 1] - 0.06
		n = 12
		dep = [GX * (0.22 + 0.2 * math.sin(k * 2.1 + j * 0.7) ** 2 + 0.06 * RR.random()) for j in range(n + 1)]
		pts = [(GX, y0), (GX, y1)] + [(GX - dep[n - j], y1 - (y1 - y0) * j / n) for j in range(n + 1)]
		o = L.poly_prism(pts[::-1], 0, 0.02, None, name="roofsnow")
		for v in o.data.vertices:
			v.co.z = roof_z(v.co.x) + 0.08 + v.co.z
	# a lip of snow hanging over the eave, and icicles
	L.tube([(GX + 0.2, -0.1 + 0.2 * i, ZL + 0.1 - 0.04 * math.sin(i * 1.3) ** 2) for i in range(30)], 0.1, None, seg=8, name="eavesnow")
	for i in range(14):
		y = 0.2 + i * 0.38 + RR.uniform(-0.1, 0.1)
		ln = RR.uniform(0.1, 0.35)
		L.cyl(0.02, ln, (GX + 0.22, y, ZL + 0.02), None, seg=6, r2=0.0, rot=(math.pi, 0, 0), name="icicle")

# ------------------------------------------------------------------ staging: three tiers of pots against the house wall
tiers = [(0.88, 0.72, 0.42), (0.56, 1.08, 0.34), (0.28, 1.44, 0.28)]   # (x centre, top z, depth)
SY0, SY1 = 0.3, 2.95
for (xc, zt, dp) in tiers:
	with tag(WOOD, 0.4, grain=(0, 1, 0)):
		for k in range(2):
			L.box((dp / 2 - 0.01, SY1 - SY0, 0.04), (xc - dp / 2 + dp * (k + 0.5) / 2, (SY0 + SY1) / 2, zt), None, name="slat")
for y in [SY0 + (SY1 - SY0) * k / 3 for k in range(4)]:
	for (xc, zt, dp) in tiers:
		K.beam((xc, y, 0), (xc, y, zt - 0.02), 0.06, 0.06, val=0.3, seed=int(y * 10 + zt * 7))
k = 0
for ti, (xc, zt, dp) in enumerate(tiers):
	y = SY0 + 0.15 + 0.1 * ti
	while y < SY1 - 0.15:
		r = RR.uniform(0.075, 0.105)
		h = RR.uniform(0.22, 0.42)
		fl = RR.choice(FLOWERS) if RR.random() < 0.5 else None
		K.potted((xc, y + r, zt + 0.02), r, r * 1.3, RR.choice(LEAVES), flower_col=fl,
			height=h, stems=RR.randrange(4, 7), leaf_len=RR.uniform(0.09, 0.14), seed=300 + k, pot_val=0.62,
			flower=RR.choice(["spike", "ball"]))
		y += 2 * r + RR.uniform(0.14, 0.24)
		k += 1

# ------------------------------------------------------------------ raised bed along the glass
BX0, BX1, BY0, BY1, BH = 2.15, 3.05, 1.0, 4.7, 0.46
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
for j in range(7):
	y = BY0 + 0.3 + j * (BY1 - BY0 - 0.6) / 6
	for i, x in enumerate((BX0 + 0.25, BX1 - 0.25)):
		if (i + j) % 2:
			continue
		h = RR.uniform(0.28, 0.5)
		fc = RR.choice(FLOWERS) if RR.random() < 0.6 else None
		K.flowering((x, y, BH - 0.02), RR.choice(LEAVES), fc, h, RR.randrange(5, 8), RR.uniform(0.12, 0.18), 600 + j * 2 + i, spread=0.3, flower=RR.choice(["spike", "ball"]))
# a row of low cabbages and seedlings down the middle of the bed
for j in range(9):
	y = BY0 + 0.25 + j * (BY1 - BY0 - 0.5) / 8
	with tag(LIVING, 0.5, colour="6aaa44"):
		for a in range(6):
			L.leaf(0.09, 0.05, ((BX0 + BX1) / 2, y, BH), (0, -0.5, a * 1.05), None, curl=0.2, name="seedling")
with tag(PAPERC, 0.9):
	for j in range(3):
		L.box((0.03, 0.006, 0.12), ((BX0 + BX1) / 2 + 0.1, BY0 + 0.7 + j * 1.2, BH + 0.04), None, rot=(0.15, 0, 0), name="label")
# the mandrake at the near end of the bed, pale shoulders out of the soil
mdx, mdy = BX0 + 0.25, BY0 + 0.25
K.flowering((mdx, mdy, BH), "6f8f4a", None, 0.3, 6, 0.13, 901, spread=0.3)
with tag(LIVING, 0.7, colour="d9c08a"):
	L.sphere(0.06, (mdx, mdy, BH + 0.03), None, sub=2, scale=(1, 1, 0.8), name="mandrake")
	for sd in (-1, 1):
		L.tube([(mdx + sd * 0.05, mdy - 0.01, BH + 0.04), (mdx + sd * 0.1, mdy - 0.04, BH + 0.08)], 0.012, None, r_end=0.005, seg=5, name="mandrake_arm")

# ------------------------------------------------------------------ seed trays on the end sill, watering can, sack, pots
for t, tx in enumerate([1.45, 1.95]):
	with tag(WOOD, 0.5, grain=(1, 0, 0)):
		L.box((0.42, 0.26, 0.06), (tx, GY + 0.1, SILL + 0.09), None, name="tray")
	with tag(LIVING, 0.5, colour=["7fbf4a", "8acb5a"][t]):
		for i in range(5):
			for j in range(3):
				p = (tx - 0.16 + i * 0.08, GY + 0.02 + j * 0.08, SILL + 0.12)
				L.tube([p, (p[0], p[1], p[2] + 0.04)], 0.003, None, seg=3, name="seedstem")
				for sd in (-1, 1):
					L.leaf(0.025, 0.012, (p[0], p[1], p[2] + 0.04), (0, -0.3, sd * 1.57), None, curl=0.1, name="cotyledon")
with tag(IRON, 0.5):
	wcx, wcy = 1.95, 0.9
	L.lathe([(0, 0), (0.12, 0), (0.13, 0.22), (0.11, 0.24), (0, 0.24)], (wcx, wcy, 0.03), None, seg=24, name="can")
	L.tube([(wcx + 0.08, wcy - 0.05, 0.08), (wcx + 0.3, wcy - 0.2, 0.32)], 0.016, None, r_end=0.011, seg=6, name="spout")
	L.tube([(wcx - 0.1, wcy, 0.24), (wcx, wcy, 0.38), (wcx + 0.1, wcy, 0.24)], 0.011, None, seg=5, name="canhandle")
with tag(CLOTH, 0.6, grain=(0, 0, 1)):
	L.sphere(0.22, (1.55, 5.15, 0.24), None, scale=(1, 1.1, 1.1), sub=3, name="sack")
for k in range(4):
	with tag(STONE, 0.62):
		L.lathe([(0, 0), (0.07, 0), (0.1, 0.13), (0.105, 0.14), (0, 0.13)], (1.95, 5.2, 0.0 + 0.1 * k), None, seg=16, name="stackpot")

# ------------------------------------------------------------------ the iron stove in the corner by the door, its flue
STX, STY = 0.6, 5.0
with tag(IRON, 0.1):
	L.lathe([(0, 0), (0.24, 0), (0.26, 0.05), (0.26, 0.55), (0.22, 0.62), (0, 0.62)], (STX, STY, 0.2), None, seg=24, name="stove")
	for a in (0.5, 2.6, 4.7):
		L.tube([(STX + 0.18 * math.cos(a), STY + 0.18 * math.sin(a), 0.22), (STX + 0.24 * math.cos(a), STY + 0.24 * math.sin(a), 0.0)], 0.025, None, seg=5)
	L.tube([(STX, STY, 0.8), (STX, STY, roof_z(STX) + 0.5)], 0.055, None, seg=12, name="flue")
	L.cyl(0.29, 0.03, (STX, STY, 0.82), None, seg=24, name="stovetop")
	L.lathe([(0, 0), (0.1, 0), (0.12, 0.08), (0.08, 0.15), (0.03, 0.16), (0, 0.16)], (STX, STY, 0.85), None, seg=20, name="kettle")
	L.tube([(STX + 0.1, STY - 0.05, 0.9), (STX + 0.2, STY - 0.1, 1.0)], 0.012, None, seg=5)
ga = math.atan2(-0.35 - STY, 2.85 - STX)       # the stove's mouth faces the camera
with tag(FLAME, 1.0, flame=True):
	for k in range(14):
		a = ga + RR.uniform(-0.35, 0.35)
		L.sphere(0.04, (STX + 0.275 * math.cos(a), STY + 0.275 * math.sin(a), 0.33 + RR.uniform(0, 0.16)), None, sub=1, scale=(1, 1, 1.3))
with tag(IRON, 0.1):
	for k in range(5):
		a = ga - 0.24 + 0.12 * k
		L.tube([(STX + 0.27 * math.cos(a), STY + 0.27 * math.sin(a), 0.32), (STX + 0.27 * math.cos(a), STY + 0.27 * math.sin(a), 0.52)], 0.008, None, seg=4, name="grate")
K.light("point", (STX + 0.42 * math.cos(ga), STY + 0.42 * math.sin(ga), 0.42), energy=40, radius=0.1, warm=True, reach=1.5)
# the lantern hanging from the middle purlin over the path
lan = K.lantern((1.25, 1.9, 1.85), s=1.0, hang=roof_z(1.25) - 0.05)
K.light("point", (lan[0], lan[1] - 0.15, lan[2]), energy=10, radius=0.03, warm=True, reach=1.3)
# a crow outside on the end frame, black against the sky
with tag(IRON, 0.02, grain=(1, 0, 0)):
	crx, cry, crz = GX * 2 / 3 + 0.05, GY + 0.2, roof_z(GX * 2 / 3) + 0.06
	L.sphere(0.11, (crx, cry, crz + 0.14), None, scale=(1.3, 0.75, 0.85), sub=3, name="crow")
	L.sphere(0.07, (crx - 0.13, cry - 0.02, crz + 0.27), None, sub=3, name="crowhead")
	b_ = L.cyl(0.024, 0.1, (crx - 0.18, cry - 0.02, crz + 0.27), None, seg=8, r2=0.0, name="beak")
	b_.rotation_euler = (0, math.radians(-95), 0)
	L.tube([(crx + 0.1, cry, crz + 0.12), (crx + 0.3, cry + 0.02, crz + 0.03)], 0.05, None, r_end=0.014, seg=6, name="tail")

# ------------------------------------------------------------------ outside: drifts against the glass, pines, the far forest
def gz(x, y):
	if x < GX + 0.25 and y < GY + 0.25:
		return -1.0          # no snow inside the glasshouse or under the house
	z = K.ground_z(x, y, base=0.1) * 0.5
	d = max(0.0, x - GX - 0.3) if y < GY + 0.3 else max(0.0, y - GY - 0.3)
	if x < GX + 0.3 and y < GY + 0.3:
		d = 0.0
	z += 0.95 * math.exp(-d / 1.4) - 0.05 * max(0.0, math.hypot(x - 2, y - 3) - 10)
	return z


K.terrain(-40, 80, -20, 140, 70, 80, zf=gz)
for (x, y, h) in [(-4.4, 16, 11), (3.6, 19, 12.5), (9.5, 8, 12), (11.5, 16, 13), (-10, 26, 10)]:
	K.pine(x, y, h, z0=gz(x, y) - 0.2, seed=int(x * 7 + y), width=0.26)
for i in range(70):
	a = RR.uniform(-0.2, 1.75)
	dd = RR.uniform(55, 80)
	x, y = 2 + dd * math.cos(a), 3 + dd * math.sin(a)
	K.pine(x, y, RR.uniform(4, 7), z0=gz(x, y) - 0.2, seed=900 + i, tiers=6, far=True)
with tag(SNOW, 1.0, grain=(0, 1, 0)):
	for k in range(6):
		y = 0.4 + k * 1.0
		L.sphere(1.0, (GX + 0.65, y, 0.6 + 0.25 * math.sin(k * 1.9)), None, scale=(0.6, 0.7, 0.5), sub=3, name="drift")
	for k in range(4):
		x = 0.3 + k * 0.95
		L.sphere(1.0, (x, GY + 0.65, 0.65 + 0.22 * math.sin(k * 2.3)), None, scale=(0.65, 0.55, 0.48), sub=3, name="drift")

# ------------------------------------------------------------------ light and camera
K.light("sun", (-0.4, -0.75, -0.55), strength=7.0, angle=0.6, warm=False)
cam = L.camera((2.85, -0.35, 1.62), (0.9, 5.6, 1.5), lens=24)
if MODE == "wb":
	L.engine_workbench()
	L.render(os.path.join(OUTDIR, "wb.png"), WIDTH)
else:
	K.render_passes(OUTDIR, WIDTH, moon=None, ambient=0.015, meta={"tone_abs": [0.07, 0.26], "warm": [0.36, 0.6], "sky_span": 0.16, "sky_cov": [0.6, 0.12],
		"focus": [0.5, 0.5], "vignette": 1.0, "moon_glow": 2.9}, samples=8 if MODE == "preview" else 32)
