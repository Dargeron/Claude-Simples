"""House interior 11: the Lab, where plants are prepared and potions made.

Printed in two inks (indigo, amber) on cream paper with the living things in
hand-tinted colour: see house_kit.py (passes) and house_print_post.py (print).

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/11_lab.py -- <passes_dir> <width> [preview|wb]
	python3 tools/blender/concepts/house_print_post.py <passes_dir> 11_lab.png
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector
import lib as L
import house_kit as K
from house_kit import tag, WOOD, PLASTER, STONE, IRON, FLOOR, CLOTH, LIVING, BRASS, PAPERC, FLAME, DEFAULT

OUTDIR = L.ARGS[0] if L.ARGS else "/tmp/lab_passes"
WIDTH = int(L.ARGS[1]) if len(L.ARGS) > 1 else 800
MODE = L.ARGS[2] if len(L.ARGS) > 2 else ""
L.reset()
RR = random.Random(111)

X0, X1, Y0, Y1, H = -3.0, 3.0, -1.2, 5.2, 2.9
T = 0.4

# plant and potion colours: hand-tint pigments
SAGE, LEAF, OLIVE, RUE = "7f9f5a", "4f8a3a", "8a9640", "4f9688"
TANSY, LAV, ROSE, HIP = "d6aa2c", "7d5cb8", "c4506a", "b8322a"
P_RED, P_VIO, P_GRN, P_TEAL, P_ROSE, P_GOLD = "a8243a", "5e3a9a", "2f8a4e", "2a7f96", "cc5a78", "c9a02a"
BREW = "5fc05a"

# ------------------------------------------------------------------ shell
WIN = (-0.55, 1.2, 0.7, 2.5)          # back-wall window x0, x1, z0, z1
HEARTH_X = (-2.65, -0.75)             # chimney breast
FIRE_X = (-2.25, -1.05)               # firebox opening
wx = (WIN[0] + WIN[1]) / 2
WIN2 = (1.55, 2.8, 0.95, 2.45)      # second back-wall window, over the still
wx2 = (WIN2[0] + WIN2[1]) / 2
K.wall_box((X1 - X0 + 2 * T, T, H + 0.3), (0, Y1 + T / 2, H / 2), PLASTER, 0.84, grain=(1, 0, 0.0),
	openings=[((WIN[1] - WIN[0], 1.0, WIN[3] - WIN[2]), (wx, Y1 + T / 2, (WIN[2] + WIN[3]) / 2)),
		((WIN2[1] - WIN2[0], 1.0, WIN2[3] - WIN2[2]), (wx2, Y1 + T / 2, (WIN2[2] + WIN2[3]) / 2)),
		((WIN2[1] - WIN2[0] + 0.3, T * 0.7, WIN2[3] - WIN2[2] + 0.16), (wx2, Y1, (WIN2[2] + WIN2[3]) / 2 + 0.04)),
		((WIN[1] - WIN[0] + 0.4, T * 0.7, WIN[3] - WIN[2] + 0.2), (wx, Y1, (WIN[2] + WIN[3]) / 2 + 0.05))])
K.wall_box((T, Y1 - Y0 + 2 * T, H + 0.3), (X0 - T / 2, (Y0 + Y1) / 2, H / 2), PLASTER, 0.84, grain=(0, 1, 0))
K.wall_box((T, Y1 - Y0 + 2 * T, H + 0.3), (X1 + T / 2, (Y0 + Y1) / 2, H / 2), PLASTER, 0.84, grain=(0, 1, 0))
K.wall_box((X1 - X0 + 2 * T, T, H + 0.3), (0, Y0 - T / 2, H / 2), PLASTER, 0.84, grain=(1, 0, 0))
with tag(PLASTER, 0.72, grain=(1, 0, 0)):
	L.box((X1 - X0 + 1, Y1 - Y0 + 1, 0.1), (0, (Y0 + Y1) / 2, H + 0.05), None, name="ceiling")
# floor: boards, a flagstone apron before the hearth
K.boards(X0, X1, Y0, 4.0, 0.0, along="y", val=0.5)
K.flagstones(X0, X1, 4.0, Y1, 0.0, val=0.55, seed=8)
# skirting and timber framing in the walls
with tag(WOOD, 0.28):
	L.box((X1 - X0, 0.06, 0.16), (0, Y1 - 0.03, 0.08), None, name="skirt")
	L.box((0.06, Y1 - Y0, 0.16), (X0 + 0.03, (Y0 + Y1) / 2, 0.08), None, name="skirt")
for (p0, p1) in [((X0 + 0.05, Y1 - 0.1, 0), (X0 + 0.05, Y1 - 0.1, H)), ((X0 + 0.05, 1.6, 0), (X0 + 0.05, 1.6, H)),
		((X0 + 0.05, 1.6, 0.15), (X0 + 0.05, 2.3, 1.1)), ((1.12, Y1 - 0.05, 0), (1.12, Y1 - 0.05, H)),
		((X0 + 0.05, Y0, 2.35), (X0 + 0.05, Y1, 2.35)), ((X0, Y1 - 0.05, 2.56), (X1, Y1 - 0.05, 2.56))]:
	K.beam(p0, p1, 0.14, 0.12, val=0.27, seed=int(abs(p0[1] * 10 + p1[2])))
# ceiling beams (crooked, sagging) and joists
for k, y in enumerate([0.9, 2.4, 3.9]):
	K.beam((X0 - 0.2, y, 2.6), (X1 + 0.2, y + RR.uniform(-0.15, 0.15), 2.62), 0.22, 0.26, val=0.24, seed=k, sag=0.05)
for k in range(9):
	x = X0 + 0.35 + k * 0.68
	K.beam((x, Y0 - 0.1, 2.8), (x + RR.uniform(-0.08, 0.08), Y1 + 0.1, 2.8), 0.1, 0.12, val=0.3, seed=20 + k)

# ------------------------------------------------------------------ hearth, crane, cauldron, fire
bx0, bx1 = HEARTH_X
fx0, fx1 = FIRE_X
fcx = (fx0 + fx1) / 2
BY = Y1 - 0.55   # breast front face
br = K.wall_box((bx1 - bx0, 0.6, H), ((bx0 + bx1) / 2, Y1 - 0.25, H / 2), PLASTER, 0.8, grain=(0, 0, 1),
	openings=[((fx1 - fx0, 1.2, 2.7), (fcx, BY, 0.0))])
with tag(STONE, 0.07):
	L.box((fx1 - fx0 + 0.05, 0.05, 1.4), (fcx, Y1 - 0.02, 0.7), None, name="sootback")
	L.box((fx1 - fx0, 0.62, 0.02), (fcx, Y1 - 0.26, 1.34), None, name="soottop")
# stone surround: blocks in rows around the opening, up to the mantel
rr = random.Random(5)
z = 0.0
row = 0
while z < 1.38:
	hgt = rr.uniform(0.17, 0.24)
	x = bx0 - (0.12 if row % 2 else 0.0)
	while x < bx1 - 0.02:
		w = rr.uniform(0.22, 0.42)
		xa, xb = max(x, bx0 - 0.04), min(x + w, bx1 + 0.04)
		inside = xb > fx0 - 0.02 and xa < fx1 + 0.02 and z < 1.3
		if not inside and xb - xa > 0.06:
			with tag(STONE, rr.uniform(0.5, 0.68), grain=(1, rr.uniform(-0.15, 0.15), 0)):
				o = L.box((xb - xa - 0.025, 0.08, hgt - 0.025), ((xa + xb) / 2, BY - 0.04 + rr.uniform(-0.01, 0.01), z + hgt / 2), None, round_=0.012, name="stone")
		x += w
	z += hgt
	row += 1
# jamb stones inside the opening edges
for xs in (fx0, fx1):
	for k in range(6):
		with tag(STONE, 0.55, grain=(0, 1, 0)):
			L.box((0.06, 0.5, 0.21), (xs + (0.03 if xs == fx0 else -0.03), BY + 0.26, 0.11 + k * 0.22), None, round_=0.01, name="jamb")
# oak mantel beam and things on it
K.beam((bx0 - 0.15, BY - 0.1, 1.47), (bx1 + 0.15, BY - 0.1, 1.47), 0.3, 0.2, val=0.22, seed=9)
MZ = 1.57
def skull_candle(x, y, z, sc=1.0, yaw=0.0):
	"""A skull with a candle stuck in its crown, wax run down over the brow."""
	f = (math.sin(yaw), -math.cos(yaw), 0)
	# bone prints as bare paper (FROST: no amber, no hatching), sockets as solid ink
	with tag(K.FROST, 1.0, bright=True):
		L.sphere(0.1 * sc, (x, y, z + 0.1 * sc), None, scale=(0.85, 1.0, 0.95), sub=3, name="skull")
		L.sphere(0.06 * sc, (x + f[0] * 0.08 * sc, y + f[1] * 0.08 * sc, z + 0.04 * sc), None, scale=(1.1, 0.9, 0.7), sub=2, name="jaw")
	with tag(IRON, 0.02):
		for s_ in (-1, 1):
			L.sphere(0.034 * sc, (x + f[0] * 0.082 * sc - f[1] * s_ * 0.037 * sc, y + f[1] * 0.085 * sc + f[0] * s_ * 0.037 * sc, z + 0.1 * sc), None, sub=2, name="eye")
		L.sphere(0.013 * sc, (x + f[0] * 0.095 * sc, y + f[1] * 0.095 * sc, z + 0.055 * sc), None, sub=1, name="nose")
	top = K.candle((x, y, z + 0.18 * sc), h=0.13 * sc, r=0.026 * sc)
	with tag(PAPERC, 0.9):
		L.tube([(x + f[0] * 0.03, y + f[1] * 0.03, z + 0.2 * sc), (x + f[0] * 0.07 * sc, y + f[1] * 0.07 * sc, z + 0.16 * sc), (x + f[0] * 0.08 * sc, y + f[1] * 0.08 * sc, z + 0.09 * sc)], 0.008 * sc, None, r_end=0.012 * sc, seg=5, name="wax")
	return top


K.candle((bx0 + 0.35, BY - 0.12, MZ), h=0.18, r=0.022, lit=False)
# jars and a little dish on the mantel
K.jar((bx0 + 0.75, BY - 0.12, MZ), 0.07, 0.18, P_VIO, fill=0.5)
K.jar((bx0 + 0.95, BY - 0.1, MZ), 0.05, 0.14, None, lid="cloth")
with tag(STONE, 0.6):
	L.lathe([(0, 0), (0.06, 0), (0.09, 0.05), (0, 0.04)], (bx1 - 0.35, BY - 0.12, MZ), None, seg=16)
with tag(LIVING, 0.5, colour=HIP):
	for k in range(5):
		L.sphere(0.017, (bx1 - 0.35 + RR.uniform(-0.04, 0.04), BY - 0.12 + RR.uniform(-0.04, 0.04), MZ + 0.045), None, sub=1)
K.candle((bx1 - 0.15, BY - 0.1, MZ), h=0.22, r=0.022, lit=False)

# the fire: logs, flames and embers
with tag(WOOD, 0.18):
	for (a, b) in [((fcx - 0.4, BY + 0.35, 0.06), (fcx + 0.35, BY + 0.2, 0.08)), ((fcx - 0.3, BY + 0.1, 0.07), (fcx + 0.4, BY + 0.4, 0.1)),
			((fcx - 0.1, BY + 0.05, 0.05), (fcx + 0.05, BY + 0.5, 0.17))]:
		L.tube([a, b], 0.06, None, seg=8, name="log")
with tag(IRON, 0.1):
	for s_ in (-1, 1):
		L.tube([(fcx + 0.3 * s_, BY + 0.05, 0.0), (fcx + 0.3 * s_, BY + 0.05, 0.2), (fcx + 0.3 * s_, BY + 0.5, 0.12)], 0.015, None, seg=5)
with tag(FLAME, 1.0, flame=True, lines=True):
	for i, (dx, dy, s) in enumerate([(0, 0.25, 1.0), (-0.3, 0.15, 0.95), (0.3, 0.2, 1.0), (0.08, 0.4, 0.8), (-0.14, 0.34, 0.85), (0.42, 0.12, 0.75), (-0.44, 0.18, 0.75), (0.2, 0.02, 0.6), (-0.22, 0.0, 0.6)]):
		L.flame((fcx + dx, BY + dy, 0.1), None, None, s=s, seed=i)
	for k in range(14):
		L.sphere(0.025, (fcx + RR.uniform(-0.32, 0.32), BY + RR.uniform(0.05, 0.5), 0.02), None, sub=1, scale=(1, 1, 0.5))
K.light("point", (fcx, BY + 0.3, 0.45), energy=90, radius=0.2, warm=True, reach=1.9)
K.light("point", (fcx + 0.55, BY - 0.25, 0.3), energy=30, radius=0.3, warm=True, reach=1.25)
K.light("point", (fcx - 0.55, BY - 0.25, 0.3), energy=22, radius=0.3, warm=True, reach=1.1)
# iron pot crane: pivot post, arm, brace, hook and chain
with tag(IRON, 0.08):
	L.tube([(fx0 + 0.08, BY + 0.15, 0.0), (fx0 + 0.08, BY + 0.15, 1.3)], 0.025, None, seg=6, name="crane")
	L.tube([(fx0 + 0.08, BY + 0.15, 1.2), (fcx + 0.12, BY + 0.05, 1.2)], 0.022, None, seg=6, name="crane")
	L.tube([(fx0 + 0.08, BY + 0.15, 0.7), (fcx - 0.05, BY + 0.07, 1.18)], 0.016, None, seg=6, name="crane")
	cz = 0.3
	cx, cy = fcx, BY + 0.06
	for k in range(5):
		zz = 1.18 - k * 0.04
		L.tube([(cx, cy, zz), (cx, cy, zz - 0.035)], 0.007, None, seg=4, name="chain")
	s = 0.55
	L.tube([(cx, cy, 0.99)] + [(cx + 0.34 * math.cos(a), cy, cz + 0.48 + 0.48 * math.sin(a) * 0.9) for a in [math.pi * i / 10 for i in range(11)]], 0.012, None, seg=5, name="bail")
	prof = [(0, 0), (0.3, 0.02), (0.52, 0.14), (0.64, 0.36), (0.66, 0.55), (0.6, 0.76), (0.57, 0.82), (0.63, 0.86), (0.63, 0.9), (0.55, 0.9), (0.53, 0.82), (0.5, 0.72), (0, 0.72)]
	L.lathe([(a * s, b * s) for a, b in prof], (cx, cy, cz), None, seg=40, name="cauldron")
with tag(LIVING, 0.7, colour=BREW, glow=True):
	L.cyl(0.55 * s * 0.98, 0.01, (cx, cy, cz + 0.84 * s), None, seg=40, name="brew")
	L.sphere(0.5 * s, (cx, cy, cz + 0.84 * s), None, sub=3, scale=(1, 1, 0.16), name="foam")
	for k in range(9):
		a = RR.uniform(0, 6.28)
		r = RR.uniform(0.03, 0.22)
		L.sphere(RR.uniform(0.02, 0.04), (cx + r * math.cos(a), cy + r * math.sin(a), cz + 0.86 * s + 0.03), None, sub=2, scale=(1, 1, 0.7))
	# a bubble bursting over the rim and a drip down the side
	L.sphere(0.035, (cx + 0.27, cy - 0.08, cz + 0.9 * s + 0.02), None, sub=2)
	L.tube([(cx + 0.33, cy - 0.12, cz + 0.88 * s), (cx + 0.355, cy - 0.13, cz + 0.6 * s), (cx + 0.36, cy - 0.13, cz + 0.5 * s)], 0.014, None, r_end=0.008, seg=6)
# the brew's vapour: pale green wisps curling up toward the mantel
with tag(LIVING, 0.9, colour="d6eec4", glow=True):
	for k in range(14):
		t = k / 13
		L.sphere(0.035 + 0.06 * t, (cx + 0.09 * math.sin(t * 5.0) - 0.03, cy + 0.08 * t, cz + 0.55 + 0.55 * t), None, sub=3, scale=(1.3, 0.8, 0.7), name="vapour")
# bellows hung on a peg at the breast's right side
with tag(WOOD, 0.35, grain=(0, 0, 1)):
	pts = [(0.0, 0.0), (0.12, 0.08), (0.15, 0.25), (0.1, 0.4), (0.0, 0.45), (-0.1, 0.4), (-0.15, 0.25), (-0.12, 0.08)]
	for dy in (0.0, 0.11):
		o = L.poly_prism(pts, 0, 0.025, None, name="bellows")
		o.location = (bx1 + 0.05 + dy * 0.2, BY - 0.12 - dy, 0.55)
		o.rotation_euler = (math.radians(90), 0.12, math.radians(-15))
with tag(CLOTH, 0.3, grain=(0, 0, 1)):
	L.sphere(0.12, (bx1 + 0.08, BY - 0.2, 0.78), None, scale=(1.0, 0.45, 1.5), sub=2, name="leather")
with tag(BRASS, 0.6):
	L.tube([(bx1 + 0.06, BY - 0.18, 0.55), (bx1 + 0.04, BY - 0.2, 0.38)], 0.018, None, r_end=0.008, seg=6, name="nozzle")
# woodpile between the breast and the left wall, end grain toward the room
for row in range(6):
	n = 3
	for k in range(n):
		x = X0 + 0.14 + k * 0.17 + (0.08 if row % 2 else 0)
		if x > bx0 - 0.08:
			continue
		zz = 0.08 + row * 0.15
		with tag(WOOD, 0.3, grain=(0, 1, 0)):
			L.tube([(x, Y1 - 0.05, zz), (x, Y1 - 0.7, zz)], 0.075, None, seg=9, name="log")
		with tag(WOOD, 0.72, grain=(1, 0, 0)):
			L.cyl(0.066, 0.01, (x, Y1 - 0.705, zz), None, seg=12, rot=(math.pi / 2, 0, 0), name="endgrain")

# ------------------------------------------------------------------ window (and a crow on the sill)
K.window(wx, Y1 + 0.12, WIN[2], WIN[3], WIN[1] - WIN[0], axis="y", depth=T, panes=(2, 2), seed=3, frame=0.05, muntin=0.012)
K.winter_glass(wx, Y1 + 0.1, WIN[2], WIN[3], WIN[1] - WIN[0], axis="y", panes=(2, 2), out=0.32, seed=4, frost=0.2)
K.window(wx2, Y1 + 0.12, WIN2[2], WIN2[3], WIN2[1] - WIN2[0], axis="y", depth=T, panes=(2, 2), seed=5, frame=0.05, muntin=0.012)
K.winter_glass(wx2, Y1 + 0.1, WIN2[2], WIN2[3], WIN2[1] - WIN2[0], axis="y", panes=(2, 2), out=0.32, seed=6, frost=0.2)
with tag(WOOD, 0.4):
	L.box((WIN2[1] - WIN2[0] + 0.2, 0.42, 0.06), (wx2, Y1 + 0.02, WIN2[2] - 0.03), None, name="innersill2")
with tag(WOOD, 0.4):
	L.box((WIN[1] - WIN[0] + 0.2, 0.42, 0.06), (wx, Y1 + 0.02, WIN[2] - 0.03), None, name="innersill")
# a raven on the sill, black against the snow
CS = 1.8
with tag(IRON, 0.02, grain=(0, 1, 0)):
	crx, cry, crz = WIN[1] - 0.28, Y1 + 0.02, WIN[2] + 0.01
	L.sphere(0.08 * CS, (crx, cry, crz + 0.13 * CS), None, scale=(0.75, 1.3, 0.85), sub=3, name="crow")
	L.sphere(0.052 * CS, (crx - 0.03 * CS, cry - 0.1 * CS, crz + 0.24 * CS), None, sub=3, name="crowhead")
	b_ = L.cyl(0.02 * CS, 0.08 * CS, (crx - 0.06 * CS, cry - 0.13 * CS, crz + 0.235 * CS), None, seg=8, r2=0.0, name="beak")
	b_.rotation_euler = (math.radians(95), 0, math.radians(-30))
	L.tube([(crx, cry + 0.08 * CS, crz + 0.11 * CS), (crx + 0.01, cry + 0.24 * CS, crz + 0.02 * CS)], 0.042 * CS, None, r_end=0.012 * CS, seg=6, name="tail")
	for s_ in (-1, 1):
		L.tube([(crx + s_ * 0.025 * CS, cry, crz + 0.07 * CS), (crx + s_ * 0.025 * CS, cry - 0.01, crz)], 0.006 * CS, None, seg=4)
with tag(PAPERC, 1.0, bright=True, lines=False):
	L.sphere(0.009 * CS, (crx - 0.07 * CS, cry - 0.115 * CS, crz + 0.255 * CS), None, sub=1, name="crow_eye")

# ------------------------------------------------------------------ furnace and copper still (back wall, right)
FX0, FX1 = 1.42, 2.12
fyc = Y1 - 0.33
z = 0.0
row = 0
while z < 0.74:
	x = FX0 - (0.05 if row % 2 else 0.0)
	while x < FX1 - 0.02:
		w = 0.15
		xa, xb = max(x, FX0), min(x + w, FX1)
		mouth = 0.12 < z < 0.38 and FX0 + 0.22 < (xa + xb) / 2 < FX1 - 0.22
		if not mouth:
			with tag(STONE, RR.uniform(0.42, 0.56), grain=(1, 0, 0)):
				L.box((xb - xa - 0.012, 0.62, 0.07), ((xa + xb) / 2, fyc, z + 0.04), None, name="brick")
		x += w
	z += 0.082
	row += 1
with tag(STONE, 0.08):
	L.box((FX1 - FX0 - 0.46, 0.5, 0.25), ((FX0 + FX1) / 2, fyc + 0.08, 0.25), None, name="mouthback")
with tag(FLAME, 1.0, flame=True):
	for k in range(9):
		L.sphere(0.03, ((FX0 + FX1) / 2 + RR.uniform(-0.12, 0.12), fyc - 0.05 + RR.uniform(-0.1, 0.1), 0.15), None, sub=1, scale=(1, 1, 0.6))
	L.flame(((FX0 + FX1) / 2, fyc - 0.05, 0.15), None, None, s=0.35, seed=4)
K.light("point", ((FX0 + FX1) / 2, fyc - 0.5, 0.3), energy=16, radius=0.1, warm=True, reach=1.4)
with tag(STONE, 0.45):
	L.box((FX1 - FX0 + 0.06, 0.68, 0.06), ((FX0 + FX1) / 2, fyc, 0.77), None, round_=0.01, name="furnacetop")
scx = (FX0 + FX1) / 2
with tag(BRASS, 0.55):
	L.lathe([(0, 0), (0.14, 0.0), (0.21, 0.1), (0.22, 0.22), (0.16, 0.34), (0.07, 0.4), (0.07, 0.44), (0, 0.44)], (scx, fyc, 0.8), None, seg=32, name="cucurbit")
	L.lathe([(0, 0), (0.09, 0), (0.15, 0.08), (0.13, 0.18), (0.05, 0.25), (0, 0.26)], (scx, fyc, 1.22), None, seg=32, name="helm")
	L.tube([(scx - 0.05, fyc - 0.1, 1.36), (scx - 0.2, fyc - 0.42, 1.22), (scx - 0.3, fyc - 0.62, 0.98)], 0.022, None, r_end=0.012, seg=8, name="beak")
	for k in range(3):
		L.lathe([(0.225, 0), (0.228, 0.02), (0, 0.02)], (scx, fyc, 0.86 + k * 0.1), None, seg=32, name="band")
# receiver: a flask on a little stool catching the distillate
with tag(WOOD, 0.35):
	L.cyl(0.16, 0.04, (scx - 0.3, fyc - 0.7, 0.6), None, seg=16, name="stool")
	for a in (0.3, 2.4, 4.5):
		L.tube([(scx - 0.3 + 0.1 * math.cos(a), fyc - 0.7 + 0.1 * math.sin(a), 0.6), (scx - 0.3 + 0.14 * math.cos(a), fyc - 0.7 + 0.14 * math.sin(a), 0.0)], 0.02, None, seg=5)
K.flask((scx - 0.3, fyc - 0.68, 0.64), 1.0, P_TEAL, "round")

# ------------------------------------------------------------------ shelves of jars and bottles (left wall)
SY0, SY1 = 2.15, 4.3
with tag(WOOD, 0.3, grain=(0, 0, 1)):
	for y in (SY0, SY1):
		L.box((0.32, 0.05, 2.45), (X0 + 0.16, y, 1.22), None, name="upright")
for k, z in enumerate([0.45, 0.9, 1.35, 1.8, 2.25]):
	K.beam((X0 + 0.16, SY0 - 0.06, z), (X0 + 0.16, SY1 + 0.06, z + RR.uniform(-0.015, 0.015)), 0.34, 0.04, val=0.38, seed=40 + k)
cols = [P_RED, P_VIO, P_GRN, P_TEAL, P_ROSE, P_GOLD, SAGE, OLIVE, TANSY, HIP, LAV, RUE]
for k, z in enumerate([0.47, 0.92, 1.37, 1.82, 2.27]):
	y = SY0 + 0.1
	while y < SY1 - 0.12:
		kind = RR.random()
		x = X0 + 0.16 + RR.uniform(-0.04, 0.04)
		if kind < 0.45:
			r = RR.uniform(0.06, 0.1)
			K.jar((x, y + r, z + 0.02), r, RR.uniform(0.16, 0.3), RR.choice(cols), fill=RR.uniform(0.35, 0.8), lid=RR.choice(["cork", "cloth"]))
			y += 2 * r + 0.03
		elif kind < 0.75:
			K.flask((x, y + 0.08, z + 0.02), RR.uniform(0.8, 1.15), RR.choice(cols), RR.choice(["tall", "round", "phial"]))
			y += 0.2
		else:
			r = RR.uniform(0.07, 0.11)
			with tag(STONE, RR.uniform(0.45, 0.75)):
				L.lathe([(0, 0), (r * 0.8, 0), (r, r * 0.8), (r * 0.9, r * 2.0), (r * 0.6, r * 2.2), (0, r * 2.2)], (x, y + r, z + 0.02), None, seg=20, name="crock")
			y += 2 * r + 0.04
# a specimen jar with something pale curled inside
spx, spy, spz = X0 + 0.17, 3.2, 1.37
K.jar((spx, spy, spz + 0.02), 0.12, 0.34, "b9c27c", fill=0.85, lid="cloth")
with tag(LIVING, 0.6, colour="e2cf9a", contents=True):
	L.tube([(spx, spy + 0.04, spz + 0.06), (spx - 0.03, spy + 0.05, spz + 0.14), (spx + 0.02, spy - 0.02, spz + 0.22), (spx - 0.02, spy - 0.05, spz + 0.28)], 0.03, None, r_end=0.01, seg=8, name="root")
	L.tube([(spx, spy, spz + 0.14), (spx + 0.06, spy + 0.03, spz + 0.1)], 0.012, None, r_end=0.004, seg=5)
	L.tube([(spx - 0.01, spy, spz + 0.18), (spx - 0.07, spy - 0.03, spz + 0.13)], 0.012, None, r_end=0.004, seg=5)

# ------------------------------------------------------------------ the worktable
TX0, TX1, TY0, TY1, TZ = -2.45, -1.5, 0.5, 2.3, 0.88
with tag(WOOD, 0.42, grain=(0, 1, 0)):
	for k in range(4):
		w = (TX1 - TX0) / 4
		L.box((w - 0.01, TY1 - TY0, 0.1), (TX0 + w * (k + 0.5), (TY0 + TY1) / 2, TZ - 0.05), None, name="tabletop")
for (x, y) in [(TX0 + 0.1, TY0 + 0.12), (TX1 - 0.1, TY0 + 0.12), (TX0 + 0.1, TY1 - 0.12), (TX1 - 0.1, TY1 - 0.12)]:
	K.beam((x, y, 0), (x, y, TZ - 0.1), 0.12, 0.12, val=0.3, seed=int(x * 10 + y))
K.beam((TX0 + 0.1, TY0 + 0.12, 0.18), (TX0 + 0.1, TY1 - 0.12, 0.18), 0.08, 0.08, val=0.3, seed=60)
K.beam((TX1 - 0.1, TY0 + 0.12, 0.18), (TX1 - 0.1, TY1 - 0.12, 0.18), 0.08, 0.08, val=0.3, seed=61)
K.beam(((TX0 + TX1) / 2, TY0 + 0.12, 0.18), ((TX0 + TX1) / 2, TY1 - 0.12, 0.18), 0.08, 0.08, val=0.3, seed=62)
# near end: counting board with brass counters
cbx, cby = (TX0 + TX1) / 2 - 0.05, TY0 + 0.32
with tag(WOOD, 0.62, grain=(1, 0, 0)):
	o = L.box((0.62, 0.4, 0.03), (cbx, cby, TZ + 0.015), None, name="countboard")
	o.rotation_euler.z = 0.1
with tag(IRON, 0.15):
	for k in range(5):
		yy = cby - 0.16 + k * 0.08
		L.box((0.58, 0.006, 0.004), (cbx, yy, TZ + 0.032), None, rot=(0, 0, 0.1), name="countline")
	L.box((0.006, 0.38, 0.004), (cbx + 0.04, cby, TZ + 0.032), None, rot=(0, 0, 0.1), name="countline")
with tag(BRASS, 0.78):
	for k in range(14):
		row_ = RR.randrange(5)
		xx = cbx + RR.uniform(-0.26, 0.26)
		yy = cby - 0.16 + row_ * 0.08 + 0.1 * (xx - cbx)
		L.cyl(0.018, 0.008, (xx, yy, TZ + 0.032), None, seg=12, name="counter")
	for k in range(5):
		L.cyl(0.018, 0.008, (cbx + 0.38 + 0.01 * k, cby + 0.02, TZ + 0.0 + 0.009 * k), None, seg=12, name="counter")
# chopping board, knife and herbs
chx, chy = (TX0 + TX1) / 2 + 0.05, TY0 + 0.85
with tag(WOOD, 0.66, grain=(1, 0.2, 0)):
	o = L.box((0.5, 0.32, 0.04), (chx, chy, TZ + 0.02), None, round_=0.01, name="chopboard")
	o.rotation_euler.z = -0.2
with tag(IRON, 0.8, grain=(1, 0, 0)):
	o = L.poly_prism([(0, 0), (0.24, 0.0), (0.27, 0.025), (0.0, 0.045)], 0, 0.004, None, name="blade")
	o.location = (chx - 0.12, chy - 0.1, TZ + 0.045)
	o.rotation_euler.z = 0.35
with tag(WOOD, 0.2):
	L.tube([(chx - 0.12, chy - 0.08, TZ + 0.055), (chx - 0.25, chy - 0.13, TZ + 0.055)], 0.016, None, seg=6, name="handle")
with tag(LIVING, 0.5, colour=LEAF):
	for k in range(26):
		L.leaf(RR.uniform(0.02, 0.04), 0.012, (chx + RR.uniform(-0.05, 0.18), chy + RR.uniform(-0.08, 0.1), TZ + 0.045), (0, 0, RR.uniform(0, 6.28)), None, curl=0.0, name="chopped")
	for k in range(4):
		a = RR.uniform(-0.4, 0.4)
		base = (chx + 0.05, chy + 0.25 + 0.03 * k, TZ + 0.01)
		end = (base[0] + 0.3 * math.cos(a), base[1] + 0.3 * math.sin(a), TZ + 0.03)
		L.tube([base, end], 0.005, None, seg=4, name="sprig")
		for j in range(5):
			t = 0.2 + 0.16 * j
			p = (base[0] + (end[0] - base[0]) * t, base[1] + (end[1] - base[1]) * t, TZ + 0.03)
			for sd in (-1, 1):
				L.leaf(0.05, 0.016, p, (0, -0.2, a + sd * 1.1), None, name="sprigleaf")
with tag(LIVING, 0.5, colour=LAV):
	for k in range(4):
		L.sphere(0.012, (chx + 0.05 + 0.3 * math.cos(-0.2) + 0.01 * k, chy + 0.27 + 0.03 * k, TZ + 0.035), None, sub=1, scale=(2.2, 1, 1))
# stone mortar and pestle
mx, my = TX0 + 0.22, TY0 + 1.25
with tag(STONE, 0.6):
	L.lathe([(0, 0), (0.1, 0), (0.13, 0.04), (0.14, 0.13), (0.12, 0.14), (0.1, 0.06), (0, 0.05)], (mx, my, TZ), None, seg=28, name="mortar")
	L.tube([(mx + 0.02, my, TZ + 0.06), (mx + 0.1, my + 0.06, TZ + 0.28)], 0.018, None, r_end=0.028, seg=8, name="pestle")
with tag(LIVING, 0.5, colour=TANSY):
	L.cyl(0.09, 0.01, (mx, my, TZ + 0.1), None, seg=16, name="ground")
# the apothecary balance, brass weights
bax, bay = TX1 - 0.25, TY1 - 0.45
with tag(WOOD, 0.3):
	L.box((0.3, 0.16, 0.05), (bax, bay, TZ + 0.025), None, round_=0.01, name="balbase")
with tag(BRASS, 0.62):
	L.tube([(bax, bay, TZ + 0.05), (bax, bay, TZ + 0.55)], 0.012, None, seg=8, name="balpost")
	L.sphere(0.02, (bax, bay, TZ + 0.57), None, sub=2)
	L.tube([(bax, bay - 0.24, TZ + 0.52), (bax, bay + 0.24, TZ + 0.53)], 0.008, None, seg=6, name="balbeam")
	for s_ in (-1, 1):
		py = bay + 0.24 * s_
		pz = TZ + 0.2 + (0.0 if s_ < 0 else 0.015)
		for a in (0, 2.1, 4.2):
			L.tube([(bax, py, TZ + 0.52), (bax + 0.07 * math.cos(a), py + 0.07 * math.sin(a), pz + 0.02)], 0.002, None, seg=3, name="cord")
		L.lathe([(0, 0), (0.08, 0.01), (0.09, 0.03), (0, 0.02)], (bax, py, pz), None, seg=20, name="pan")
	for k, r in enumerate([0.04, 0.034, 0.028, 0.022, 0.017]):
		L.cyl(r, 0.022, (bax + 0.16, bay - 0.05, TZ + 0.022 * k), None, seg=16, name="weight")
	for k in range(3):
		L.cyl(0.014, 0.03, (bax + 0.14 - 0.03 * k, bay + 0.09, TZ), None, seg=12, name="weight")
with tag(LIVING, 0.5, colour=HIP):
	for k in range(6):
		L.sphere(0.015, (bax + RR.uniform(-0.04, 0.04), bay - 0.24 + RR.uniform(-0.04, 0.04), TZ + 0.23), None, sub=1)
# potions and a bunch of fresh herbs at the far end, the candle
K.flask((TX0 + 0.2, TY1 - 0.25, TZ), 1.1, P_RED, "round")
K.flask((TX0 + 0.38, TY1 - 0.12, TZ), 1.0, P_VIO, "tall")
K.flask((TX0 + 0.3, TY1 - 0.48, TZ), 1.0, P_GRN, "phial")
K.jar((TX0 + 0.55, TY1 - 0.2, TZ), 0.06, 0.15, P_ROSE, fill=0.5)
with tag(LIVING, 0.5, colour=SAGE):
	for k in range(7):
		a = 1.9 + RR.uniform(-0.3, 0.3)
		base = (TX0 + 0.25, TY0 + 1.6, TZ + 0.02)
		end = (base[0] + 0.32 * math.cos(a), base[1] + 0.32 * math.sin(a), TZ + 0.04)
		L.tube([base, end], 0.006, None, seg=4)
		for j in range(4):
			t = 0.35 + 0.18 * j
			p = (base[0] + (end[0] - base[0]) * t, base[1] + (end[1] - base[1]) * t, TZ + 0.045)
			for sd in (-1, 1):
				L.leaf(0.07, 0.03, p, (0, -0.1, a + sd * 0.9), None, name="sageleaf")
cdl = K.candle((TX1 - 0.15, TY0 + 1.35, TZ), h=0.18, r=0.03)
with tag(BRASS, 0.55):
	L.lathe([(0, 0), (0.07, 0), (0.08, 0.02), (0.035, 0.025), (0.035, 0.04), (0, 0.04)], (TX1 - 0.15, TY0 + 1.35, TZ - 0.04), None, seg=16)
# a stool by the table and a basket of roots on the floor
with tag(WOOD, 0.38):
	L.cyl(0.18, 0.05, (TX0 - 0.3, TY0 + 0.6, 0.55), None, seg=20, name="stool")
	for a in (0.4, 2.5, 4.6):
		L.tube([(TX0 - 0.3 + 0.1 * math.cos(a), TY0 + 0.6 + 0.1 * math.sin(a), 0.55), (TX0 - 0.3 + 0.17 * math.cos(a), TY0 + 0.6 + 0.17 * math.sin(a), 0.0)], 0.022, None, seg=5)
bkx, bky = 0.15, 3.4
with tag(CLOTH, 0.5, grain=(0, 0, 1)):
	L.lathe([(0, 0), (0.2, 0), (0.25, 0.2), (0.23, 0.22), (0, 0.2)], (bkx, bky, 0), None, seg=24, name="basket")
	L.tube([(bkx - 0.24, bky, 0.21), (bkx, bky, 0.45), (bkx + 0.24, bky, 0.21)], 0.015, None, seg=5, name="handle")
with tag(LIVING, 0.5, colour="c9a46a"):
	for k in range(8):
		a = RR.uniform(0, 6.28)
		p = (bkx + 0.1 * math.cos(a), bky + 0.1 * math.sin(a), 0.22)
		L.tube([p, (p[0] + 0.12 * math.cos(a + 1), p[1] + 0.12 * math.sin(a + 1), 0.25), (p[0] + 0.2 * math.cos(a + 1.3), p[1] + 0.2 * math.sin(a + 1.3), 0.18)], 0.025, None, r_end=0.006, seg=6, name="root")
with tag(LIVING, 0.5, colour=LEAF):
	for k in range(5):
		a = RR.uniform(0, 6.28)
		L.leaf(0.14, 0.05, (bkx + 0.05 * math.cos(a), bky + 0.05 * math.sin(a), 0.23), (0, -0.6, a), None)

# ------------------------------------------------------------------ the lectern with the great book
LX, LY = 2.25, 3.2
LYAW = math.radians(30)
with tag(WOOD, 0.3, grain=(0, 0, 1)):
	L.box((0.12, 0.12, 1.05), (LX, LY, 0.52), None, rot=(0, 0, LYAW), name="lectpost")
	L.box((0.5, 0.4, 0.06), (LX, LY, 0.03), None, rot=(0, 0, LYAW), round_=0.01, name="lectfoot")
with tag(WOOD, 0.32):
	L.box((0.62, 0.46, 0.04), (LX, LY, 1.1), None, rot=(math.radians(28), 0, LYAW), name="lecttop")
# the book: two page blocks and the cover, lying on the slope
import mathutils
rot = mathutils.Euler((math.radians(28), 0, LYAW)).to_matrix()


def onlect(u, v, w):
	return tuple(Vector((LX, LY, 1.1)) + rot @ Vector((u, v, w)))


with tag(WOOD, 0.15):
	o = L.box((0.64, 0.44, 0.02), onlect(0, 0, 0.03), None, rot=(math.radians(28), 0, LYAW), name="cover")
for s_ in (-1, 1):
	with tag(PAPERC, 0.95, grain=(1, 0, 0)):
		o = L.box((0.29, 0.4, 0.035), onlect(0.155 * s_, 0, 0.06), None, rot=(math.radians(28), s_ * -0.06, LYAW), round_=0.008, name="pages")
	with tag(IRON, 0.25):
		for k in range(9):
			ln = 0.22 if k != 8 else 0.12
			L.box((ln, 0.006, 0.002), onlect(0.155 * s_ - (0.22 - ln) / 2, 0.15 - k * 0.035, 0.08), None, rot=(math.radians(28), s_ * -0.06, LYAW), name="script")
with tag(LIVING, 0.5, colour=ROSE):
	o = L.box((0.06, 0.06, 0.003), onlect(-0.25, 0.14, 0.08), None, rot=(math.radians(28), 0.06, LYAW), name="initial")
with tag(LIVING, 0.5, colour=SAGE):
	L.leaf(0.12, 0.035, onlect(0.12, -0.1, 0.082), (math.radians(28), 0, LYAW + 0.6), None, curl=0.0, name="pressed")
with tag(CLOTH, 0.3):
	L.tube([onlect(0.0, 0.2, 0.08), onlect(0.02, -0.25, 0.06), onlect(0.04, -0.33, -0.05)], 0.006, None, seg=4, name="ribbon")
# a candle stub on the lectern's corner
lc = K.candle(onlect(0.36, 0.18, 0.0), h=0.1, r=0.03)
K.light("point", (lc[0] - 0.1, lc[1] - 0.15, lc[2] + 0.1), energy=4, radius=0.02, warm=True, reach=0.85)

# ------------------------------------------------------------------ herbs drying from the beams
bunches = [(-2.4, 2.4, SAGE, TANSY), (-1.9, 2.45, LEAF, None), (-1.35, 2.42, OLIVE, LAV), (-0.8, 2.38, RUE, None), (-0.3, 2.4, SAGE, ROSE),
	(2.75, 2.31, RUE, HIP), (-2.3, 3.9, LEAF, TANSY), (-1.6, 3.95, OLIVE, LAV)]
for k, (x, y, c, f) in enumerate(bunches):
	K.herb_bunch((x, y, 2.47), RR.uniform(0.3, 0.45), c, seed=200 + k, flower=f, n=RR.randrange(7, 11))
# a string of dried rosehips and a garlic plait on the beam near the window
with tag(LIVING, 0.5, colour=HIP):
	for k in range(12):
		L.sphere(0.018, (2.88 + 0.02 * math.sin(k), 3.2, 2.42 - k * 0.05), None, sub=2, scale=(1, 1, 1.2))
with tag(LIVING, 0.8, colour="e3dcc0"):
	for k in range(7):
		L.sphere(0.04, (X0 + 0.25 + 0.02 * math.sin(k * 2), 4.6, 2.3 - k * 0.07), None, sub=2, scale=(1, 1, 0.85))

# ------------------------------------------------------------------ outside: snow, pines, the far forest
# window 1 looks out over x -4..5 at 40 m, window 2 over x 8..16
GZ = K.night_view(Y1 + T + 0.05, x_range=(-14, 26), band=(52, 75), n=60, hmin=3.5, hmax=6.5,
	framing=[(-6.5, 30, 9), (6.0, 34, 9)], seed=11)

# ------------------------------------------------------------------ light and camera
# the skull candle at the near corner of the table, and the moonlit crow
skc = skull_candle(TX1 - 0.2, TY1 - 0.3, TZ, sc=1.45, yaw=math.radians(34))
K.light("point", (skc[0] + 0.12, skc[1] - 0.1, skc[2] + 0.04), energy=5, radius=0.02, warm=True, reach=1.0)
K.light("sun", (-0.25, -0.62, -0.74), strength=7.0, angle=0.8, warm=False)
# moonlight thrown back up off the floor pools: a faint cool glow on the ceiling near the windows
K.light("spot", (0.4, 1.6, 1.6), (0.4, 1.5, 3.0), energy=35, angle=70, blend=1.0, radius=0.5, warm=False)
cam = L.camera((0.35, -0.85, 1.62), (-0.2, 4.6, 1.22), lens=24)
if MODE == "wb":
	L.engine_workbench()
	L.render(os.path.join(OUTDIR, "wb.png"), WIDTH)
else:
	K.render_passes(OUTDIR, WIDTH, moon=None, ambient=0.015, meta={"warm": [0.38, 0.6], "sky_span": 0.14, "sky_cov": [0.6, 0.12], "tone_abs": [0.06, 0.19], "carve_top": 0.32, "vignette": 1.0, "focus": [0.45, 0.5]}, samples=8 if MODE == "preview" else 32)
