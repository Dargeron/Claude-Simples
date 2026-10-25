"""The first Unity look test: a crooked, cluttered corner of the witch's Lab.

	[LAB_PREVIEW=preview.png] blender -b --factory-startup --python tools/blender/unity/lab_corner.py -- <out.fbx>

Builds the corner with the concepts kit (tagged for the print), bends it with
unity_export.crookify, bakes the print data and writes an FBX for Unity. With
LAB_PREVIEW set it also renders a quick Workbench preview from the player's start.

Blender coordinates, metres, Z up. The back wall (with the window to the
night) is at y = 2.4, the hearth wall at x = -2.6, the floor at z = 0.
"""
import bpy, math, os, random, sys
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "concepts"))
sys.path.insert(0, HERE)
import lib as L
import house_kit as K
from house_kit import tag
import unity_export as U

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "..", "unity", "Assets", "Simples", "Models", "LabCorner.fbx")
PREVIEW = os.environ.get("LAB_PREVIEW")
R = random.Random(23)

HERBS = ["5f8f3a", "7a9a3c", "3f7a4a", "8aa040", "6a8a30", "4f7f5a"]
FLOWERS = ["8a5ac8", "b04060", "e0b030", "d07a30", "c8a0e0", "f0e8d0"]
POTIONS = ["c03a4a", "4ab0a0", "8a5ad2", "e0b040", "5aa040", "d06a90", "3a6ac0", "a07a30", "6a3a8a"]
SPAWN = (0.95, -1.05, 0.0)
LANTERN = (-0.05, 0.9, 1.88)
SPAWN_LOOK = (-1.05, 1.8, 1.0)

# ------------------------------------------------------------------ room shell
def shell():
	# back wall with the window hole, left (hearth) wall, right wall, the wall behind you
	K.wall_box((5.8, 0.3, 2.9), (0, 2.55, 1.45), K.PLASTER, 0.82, grain=(1, 0, 0), openings=[((1.0, 0.8, 1.0), (0.75, 2.55, 1.45))])
	K.wall_box((0.3, 4.9, 2.9), (-2.75, 0.2, 1.45), K.PLASTER, 0.8, grain=(0, 1, 0))
	K.wall_box((0.3, 4.9, 2.9), (2.75, 0.2, 1.45), K.PLASTER, 0.8, grain=(0, 1, 0))
	K.wall_box((5.8, 0.3, 2.9), (0, -2.15, 1.45), K.PLASTER, 0.8, grain=(1, 0, 0))
	K.boards(-2.6, 2.6, -2.0, 2.4, 0.0, along="y", width=0.26, val=0.5, seed=8)
	# low ceiling of boards, two great bowed beams and joists
	with tag(K.WOOD, 0.22, grain=(0, 1, 0)):
		x = -2.6
		while x < 2.6:
			w = R.uniform(0.18, 0.3)
			L.box((w - 0.01, 4.5, 0.03), (x + w / 2, 0.2, 2.58), None, name="ceilboard")
			x += w
	for y, sag in ((-0.6, 0.06), (0.9, 0.09)):
		K.beam((-2.6, y, 2.43), (2.6, y, 2.43), 0.24, 0.26, val=0.18, seed=int(y * 10) + 5, sag=sag)
	for x in (-1.8, -0.7, 0.4, 1.5):
		K.beam((x, -2.0, 2.53), (x, 2.4, 2.53), 0.12, 0.1, val=0.25, seed=int(x * 10) + 40)
	# exposed timber framing on the back and hearth walls, none of it plumb
	for x in (-2.15, -0.15, 1.55):
		K.beam((x + R.uniform(-0.03, 0.03), 2.37, 0.0), (x + R.uniform(-0.06, 0.06), 2.37, 2.33), 0.17, 0.08, val=0.24, seed=int(x * 7) + 60)
	K.beam((-2.15, 2.37, 0.95), (-0.15, 2.37, 0.95), 0.12, 0.07, val=0.26, seed=71)
	K.beam((-2.1, 2.37, 0.1), (-0.25, 2.37, 0.9), 0.1, 0.07, val=0.26, seed=72)
	K.beam((1.6, 2.37, 0.95), (2.6, 2.37, 0.95), 0.12, 0.07, val=0.26, seed=73)
	K.beam((-2.58, -1.9, 1.1), (-2.58, 0.35, 1.1), 0.1, 0.07, val=0.26, seed=74)
	K.beam((-2.58, -1.0, 0.0), (-2.58, -1.0, 2.33), 0.16, 0.08, val=0.24, seed=75)


# ------------------------------------------------------------------ the hearth
def stone_block(cx, cy, z0, w, h, d, axis="x", val=0.6):
	"""One rough stone in a wall facing +x (axis x) or +y."""
	with tag(K.STONE, val * R.uniform(0.82, 1.12), grain=(0, 1, 0) if axis == "x" else (1, 0, 0)):
		size = (d, w, h) if axis == "x" else (w, d, h)
		o = L.box(size, (cx, cy, z0 + h / 2), None, round_=min(w, h) * 0.18, name="stone")
		o.rotation_euler = (R.uniform(-0.05, 0.05), R.uniform(-0.05, 0.05), R.uniform(-0.06, 0.06))
		o.scale = (R.uniform(0.9, 1.06), R.uniform(0.92, 1.05), R.uniform(0.9, 1.08))
	return o


def hearth():
	front = -2.08
	y0, y1 = 0.42, 2.28
	oy0, oy1, oz1 = 0.78, 1.92, 1.12
	z = 0.0
	row = 0
	while z < 2.5:
		h = R.uniform(0.17, 0.3)
		y = y0 - R.uniform(0, 0.15) * (row % 2)
		while y < y1:
			w = R.uniform(0.24, 0.52)
			cy = min(y + w / 2, y1 - w / 2 + 0.05)
			in_opening = (oy0 - 0.05 < cy < oy1 + 0.05) and z < oz1
			if not in_opening:
				stone_block(front - 0.06 + R.uniform(-0.03, 0.03), cy, z, w - 0.025, h - 0.02, 0.62)
			y += w
		z += h
		row += 1
	# the opening: sooty back and cheeks, a lintel stone, the crooked mantel beam
	with tag(K.STONE, 0.05, grain=(0, 0, 1)):
		L.box((0.08, oy1 - oy0 + 0.2, oz1 + 0.1), (-2.56, (oy0 + oy1) / 2, (oz1 + 0.1) / 2), None, name="soot")
		L.box((0.5, 0.06, oz1), (-2.33, oy0 - 0.02, oz1 / 2), None, name="soot")
		L.box((0.5, 0.06, oz1), (-2.33, oy1 + 0.02, oz1 / 2), None, name="soot")
		L.box((0.55, oy1 - oy0 + 0.1, 0.06), (-2.33, (oy0 + oy1) / 2, oz1 + 0.02), None, name="soot")
	with tag(K.STONE, 0.42, grain=(0, 1, 0)):
		L.box((0.32, oy1 - oy0 + 0.5, 0.26), (front + 0.06, (oy0 + oy1) / 2, oz1 + 0.13), None, round_=0.04, name="lintel")
	K.beam((front + 0.16, oy0 - 0.45, oz1 + 0.34), (front + 0.18, oy1 + 0.42, oz1 + 0.31), 0.22, 0.13, val=0.2, seed=81, sag=0.02)
	# hearthstone, cracked in two
	with tag(K.STONE, 0.5, grain=(0, 1, 0)):
		L.box((0.9, 0.82, 0.07), (-2.12, 0.98, 0.035), None, round_=0.02, name="hstone")
		L.box((0.88, 0.74, 0.07), (-2.13, 1.79, 0.03), None, round_=0.02, name="hstone").rotation_euler.z = 0.03
	# the fire: logs, embers, flames
	with tag(K.WOOD, 0.18):
		for i, (a, dz) in enumerate([(0.5, 0.0), (-0.45, 0.0), (0.1, 0.1), (1.2, 0.05)]):
			L.lathe([(0, -0.32), (0.06, -0.32), (0.065, 0.32), (0, 0.32)], (-2.33, 1.35 + R.uniform(-0.05, 0.05), 0.13 + dz), None, seg=9, rot=(0, math.pi / 2, a), name="log")
	with tag(K.FLAME, 1.0, flame=True):
		for i, (dy, s) in enumerate([(-0.14, 0.75), (0.0, 1.05), (0.15, 0.7), (0.06, 0.55)]):
			prof = [(0, 0), (0.1, 0.04), (0.12, 0.13), (0.08, 0.27), (0.03, 0.4), (0, 0.5)]
			L.lathe(prof, (-2.32 + R.uniform(-0.04, 0.04), 1.35 + dy, 0.18), None, seg=12, rot=(R.uniform(-0.2, 0.2), R.uniform(-0.25, 0.25), 0), scale=(s, s * 0.8, s), name="flame")
		for i in range(10):
			L.sphere(R.uniform(0.02, 0.04), (-2.33 + R.uniform(-0.15, 0.15), 1.35 + R.uniform(-0.3, 0.3), 0.08), None, sub=1, name="ember")
	# iron crane: pivot post, arm, chain and the cauldron
	with tag(K.IRON, 0.06):
		L.tube([(-2.42, 0.86, 0.05), (-2.42, 0.86, 1.06)], 0.022, None, seg=6, name="crane")
		L.tube([(-2.42, 0.86, 1.0), (-2.36, 1.38, 1.0)], 0.018, None, seg=6, name="crane")
		L.tube([(-2.42, 0.86, 0.62), (-2.38, 1.12, 0.98)], 0.012, None, seg=5, name="crane")
		for k in range(7):
			L.tube([(-2.36, 1.38, 0.98 - k * 0.05), (-2.36, 1.38, 0.95 - k * 0.05)], 0.008, None, seg=4, name="chain")
		cz = 0.36
		prof = [(0, 0), (0.18, 0.01), (0.3, 0.08), (0.37, 0.2), (0.38, 0.31), (0.35, 0.42), (0.33, 0.46), (0.37, 0.48), (0.37, 0.51), (0.32, 0.51), (0.3, 0.46), (0.28, 0.4), (0, 0.4)]
		L.lathe(prof, (-2.36, 1.38, cz), None, seg=40, name="cauldron")
		L.tube([(-2.36 + 0.36 * math.cos(t), 1.38, cz + 0.5 + 0.28 * math.sin(t)) for t in [math.pi * k / 10 for k in range(11)]], 0.009, None, seg=5, name="bail")
	with tag(K.LIVING, 0.6, colour="62d070", glow=True):
		L.cyl(0.315, 0.02, (-2.36, 1.38, cz + 0.44), None, seg=32, name="brew")
		for i in range(6):
			a = R.uniform(0, 6.28)
			r = R.uniform(0.04, 0.24)
			L.sphere(R.uniform(0.018, 0.04), (-2.36 + r * math.cos(a), 1.38 + r * math.sin(a), cz + 0.465), None, sub=1, name="bubble")
	# steam rising off the brew, curling up into the chimney
	with tag(K.FROST, 1.0, bright=True):
		for i in range(3):
			ph = R.uniform(0, 6.28)
			pts = [(-2.36 + 0.07 * math.sin(ph + t * 0.6) + (i - 1) * 0.08, 1.38 + 0.07 * math.cos(ph + t * 0.5), cz + 0.5 + t * 0.07) for t in range(12)]
			L.tube(pts, 0.016, None, r_end=0.004, seg=6, name="steam")
	# bellows on the breast, poker and tongs, woodpile, bucket, kindling
	with tag(K.CLOTH, 0.32, grain=(0, 0, 1)):
		o = L.box((0.04, 0.26, 0.42), (front + 0.03, 0.3, 0.95), None, round_=0.03, name="bellows")
		o.rotation_euler = (0.25, 0, 0)
	with tag(K.WOOD, 0.3):
		L.box((0.035, 0.2, 0.36), (front + 0.07, 0.3, 0.96), None, name="bellowsboard").rotation_euler = (0.18, 0, 0)
	with tag(K.IRON, 0.08):
		L.tube([(front + 0.05, 0.31, 0.72), (front + 0.07, 0.31, 0.55)], 0.012, None, r_end=0.004, seg=5, name="nozzle")
		L.tube([(-1.98, 2.18, 0.05), (-2.02, 2.24, 0.85)], 0.011, None, seg=5, name="poker")
		L.tube([(-1.93, 2.12, 0.05), (-2.0, 2.2, 0.8)], 0.01, None, seg=5, name="tongs")
		L.tube([(-1.95, 2.1, 0.05), (-2.02, 2.22, 0.8)], 0.01, None, seg=5, name="tongs")
	with tag(K.WOOD, 0.32):
		for row, n in enumerate((4, 3, 2)):
			for i in range(n):
				y = 0.06 + i * 0.15 + row * 0.075 + R.uniform(-0.015, 0.015)
				L.lathe([(0, -0.24), (0.07, -0.24), (0.072, 0.24), (0, 0.24)], (-2.25 + R.uniform(-0.03, 0.03), y, 0.07 + row * 0.13), None, seg=9, rot=(0, math.pi / 2, R.uniform(-0.12, 0.12)), name="logpile")
	with tag(K.WOOD, 0.4, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.15, 0), (0.18, 0.3), (0.165, 0.3), (0.135, 0.02), (0, 0.02)], (-1.85, -0.25, 0.0), None, seg=20, name="bucket")
	with tag(K.IRON, 0.1):
		L.tube([(-1.85 + 0.17 * math.cos(t), -0.25, 0.3 + 0.17 * math.sin(t)) for t in [math.pi * k / 8 for k in range(9)]], 0.006, None, seg=4, name="bail")


# ------------------------------------------------------------------ mantel clutter
def skull(loc, s=1.0, rot=0.0):
	x, y, z = loc
	with tag(K.PAPERC, 0.86):
		L.sphere(0.075 * s, (x, y, z + 0.075 * s), None, scale=(1.0, 1.18, 0.95), sub=3, name="skull")
		L.sphere(0.05 * s, (x + 0.005 * s, y + 0.06 * s * math.cos(rot), z + 0.035 * s), None, scale=(0.95, 0.85, 0.7), sub=2, name="skull")
	with tag(K.IRON, 0.03):
		for sx in (-1, 1):
			L.sphere(0.018 * s, (x + sx * 0.03 * s, y + 0.085 * s, z + 0.08 * s), None, sub=2, name="socket")
		L.sphere(0.01 * s, (x, y + 0.1 * s, z + 0.045 * s), None, sub=1, name="socket")


def mantel():
	top = 1.12 + 0.34 + 0.07
	mx = -1.95
	skull((mx, 1.0, top), 1.15)
	K.candle((mx - 0.005, 0.995, top + 0.15), h=0.12, r=0.022, lit=True)
	with tag(K.PAPERC, 0.92):
		for k in range(5):
			a = R.uniform(0, 6.28)
			L.tube([(mx + 0.06 * math.cos(a), 1.0 + 0.07 * math.sin(a), top + 0.16), (mx + 0.075 * math.cos(a), 1.0 + 0.085 * math.sin(a), top + R.uniform(0.02, 0.1))], 0.008, None, r_end=0.012, seg=5, name="drip")
	for i, y in enumerate((0.62, 0.78, 1.32, 1.5, 1.68, 1.86, 2.02)):
		if i == 2:
			K.jar((mx + R.uniform(-0.03, 0.03), y, top), 0.06, 0.2, POTIONS[i], fill=0.7, lid="cloth")
		elif i == 4:
			with tag(K.BRASS, 0.55, grain=(0, 0, 1)):
				L.lathe([(0, 0), (0.05, 0), (0.05, 0.02), (0.012, 0.09), (0.05, 0.16), (0.05, 0.18), (0, 0.18)], (mx, y, top), None, seg=16, name="hourglass")
		else:
			K.jar((mx + R.uniform(-0.03, 0.03), y, top), R.uniform(0.04, 0.065), R.uniform(0.1, 0.22), POTIONS[(i * 3) % len(POTIONS)], fill=R.uniform(0.4, 0.8), lid="cork" if i % 2 else "cloth")


# ------------------------------------------------------------------ the window
def window():
	cx, cy, z0, z1, w = 0.75, 2.56, 0.95, 1.95, 1.0
	K.window(cx, cy, z0, z1, w, axis="y", depth=0.3, panes=(1, 1), val=0.2, sill=False, frame=0.045)
	# diamond leading
	with tag(K.IRON, 0.1):
		for c in [k * 0.16 for k in range(-8, 9)]:
			for sgn in (1, -1):
				pts = []
				for u in [-w / 2 + w * t / 20 for t in range(21)]:
					v = (z0 + z1) / 2 + sgn * (u - c)
					if z0 <= v <= z1:
						pts.append((cx + u, cy, v))
				if len(pts) >= 2:
					L.tube([pts[0], pts[-1]], 0.005, None, seg=4, name="lead")
	K.winter_glass(cx, cy + 0.01, z0, z1, w, axis="y", panes=(4, 5), out=0.18, seed=3, frost=0.45)
	for o in bpy.data.objects:
		if o.name.startswith("icicle"):
			o["outside"] = True     # they hang outside the glass
	# deep reveal with an inner sill and its clutter
	with tag(K.WOOD, 0.4, grain=(1, 0, 0)):
		L.box((w + 0.18, 0.34, 0.06), (cx, 2.4, z0 - 0.03), None, name="sill")
	K.potted((cx - 0.32, 2.38, z0), 0.07, 0.11, HERBS[0], flower_col=FLOWERS[1], height=0.24, stems=4, leaf_len=0.07, seed=5, flower="ball")
	K.potted((cx + 0.3, 2.42, z0), 0.06, 0.1, HERBS[2], flower_col=None, height=0.3, stems=3, leaf_len=0.09, seed=9)
	K.candle((cx + 0.05, 2.36, z0), h=0.07, r=0.03, lit=True)
	K.jar((cx - 0.08, 2.43, z0), 0.04, 0.12, POTIONS[3], fill=0.5)
	# the crow outside on the snowy sill, looking in
	with U.outdoors(), tag(K.IRON, 0.03, grain=(0, 1, 0)):
		bx, by, bz = cx + 0.22, 2.83, z0 + 0.05
		L.sphere(0.07, (bx, by, bz + 0.1), None, scale=(0.75, 1.0, 0.85), sub=2, name="crow")
		L.sphere(0.045, (bx, by - 0.06, bz + 0.19), None, sub=2, name="crowhead")
		L.lathe([(0, 0), (0.014, 0.0), (0, 0.06)], (bx, by - 0.1, bz + 0.19), None, seg=6, rot=(math.pi / 2 + 0.2, 0, 0), name="beak")
		L.box((0.05, 0.14, 0.012), (bx, by + 0.1, bz + 0.07), None, name="crowtail").rotation_euler.x = -0.4
		for sx in (-0.02, 0.02):
			L.tube([(bx + sx, by, bz + 0.04), (bx + sx, by, bz)], 0.004, None, seg=4, name="crowleg")
	with U.outdoors(), tag(K.FROST, 1.0, bright=True):
		L.sphere(0.008, (bx - 0.015, by - 0.09, bz + 0.2), None, sub=1, name="eye")


# ------------------------------------------------------------------ shelves
def shelves():
	x0, x1 = -1.95, -0.25
	for k, z in enumerate((1.2, 1.6, 2.0)):
		with tag(K.WOOD, 0.36, grain=(1, 0, 0)):
			L.box((x1 - x0, 0.27, 0.035), ((x0 + x1) / 2, 2.25, z), None, name="shelf")
		with tag(K.WOOD, 0.3):
			for bx in (x0 + 0.15, (x0 + x1) / 2 + 0.1, x1 - 0.1):
				L.box((0.04, 0.22, 0.12), (bx, 2.28, z - 0.08), None, name="bracket").rotation_euler.x = 0.1
		x = x0 + 0.05
		while x < x1 - 0.08:
			r = R.random()
			if r < 0.55:
				jr, jh = R.uniform(0.035, 0.075), R.uniform(0.09, 0.26)
				K.jar((x + jr, 2.24 + R.uniform(-0.04, 0.04), z + 0.018), jr, jh, R.choice(POTIONS + HERBS) if R.random() > 0.15 else None,
					fill=R.uniform(0.3, 0.9), lid=R.choice(("cork", "cloth", "cork", None)), neck=R.uniform(0.55, 0.9))
				x += jr * 2 + R.uniform(0.01, 0.04)
			elif r < 0.72:
				n = R.randint(2, 5)
				lean = R.uniform(-0.25, 0.25) if R.random() < 0.6 else 0
				for b in range(n):
					bh, bw = R.uniform(0.15, 0.24), R.uniform(0.03, 0.06)
					with tag(K.CLOTH, R.uniform(0.15, 0.6), grain=(0, 0, 1)):
						o = L.box((bw, 0.17, bh), (x + bw / 2, 2.25, z + 0.018 + bh / 2), None, round_=0.004, name="book")
						o.rotation_euler.y = lean
					x += bw + 0.004
				x += 0.03
			elif r < 0.82:
				with tag(K.CLOTH, R.uniform(0.2, 0.5), grain=(1, 0, 0)):
					bh = R.uniform(0.04, 0.07)
					for b in range(R.randint(1, 3)):
						L.box((0.2, 0.15, bh), (x + 0.1, 2.25, z + 0.018 + bh * (b + 0.5)), None, round_=0.004, name="bookflat").rotation_euler.z = R.uniform(-0.15, 0.15)
				x += 0.24
			elif r < 0.9:
				with tag(K.PAPERC, 0.9, grain=(1, 0, 0)):
					for s in range(R.randint(1, 3)):
						L.lathe([(0, -0.11), (0.022, -0.11), (0.022, 0.11), (0, 0.11)], (x + 0.12, 2.22 + s * 0.04, z + 0.04), None, seg=10, rot=(0, math.pi / 2, R.uniform(-0.3, 0.3)), name="scroll")
				x += 0.27
			else:
				with tag(K.WOOD, R.uniform(0.3, 0.55)):
					bw = R.uniform(0.1, 0.18)
					L.box((bw, 0.16, R.uniform(0.06, 0.12)), (x + bw / 2, 2.25, z + 0.07), None, round_=0.006, name="box")
				x += bw + 0.03
	skull((-0.55, 2.24, 2.0 + 0.018), 0.9)
	# cobwebs in the corner above the shelves
	with tag(K.PAPERC, 0.95):
		hub = Vector((-2.45, 2.3, 2.3))
		for k in range(7):
			a = k / 6 * math.pi / 2
			end = Vector((-2.6 + 0.35 * (1 - math.cos(a)), 2.4, 2.55 - 0.35 * math.sin(a) * 1.2))
			L.tube([hub, end], 0.0025, None, seg=3, name="web")
		for ring in (0.4, 0.7):
			pts = [hub + (Vector((-2.6 + 0.35 * (1 - math.cos(k / 6 * math.pi / 2)), 2.4, 2.55 - 0.35 * math.sin(k / 6 * math.pi / 2) * 1.2)) - hub) * ring for k in range(7)]
			L.tube(pts, 0.002, None, seg=3, name="web")


# ------------------------------------------------------------------ the worktable
TABLE_SHIFT = (0.55, -0.1)


def shifted(fn, dx, dy):
	"""Build with fn, then move everything it made by (dx, dy)."""
	before = set(bpy.data.objects)
	fn()
	for o in bpy.data.objects:
		if o not in before:
			o.location.x += dx
			o.location.y += dy


def table():
	x0, x1, y0, y1, top = -1.62, 0.42, 0.52, 1.36, 0.86
	with tag(K.WOOD, 0.42, grain=(1, 0, 0)):
		L.box((x1 - x0, y1 - y0, 0.08), ((x0 + x1) / 2, (y0 + y1) / 2, top - 0.04), None, name="tabletop")
	with tag(K.WOOD, 0.26, grain=(0, 0, 1)):
		for (lx, ly) in ((x0 + 0.1, y0 + 0.1), (x1 - 0.1, y0 + 0.1), (x0 + 0.1, y1 - 0.1), (x1 - 0.1, y1 - 0.1)):
			o = L.box((0.1, 0.1, top - 0.08), (lx, ly, (top - 0.08) / 2), None, name="tableleg")
			o.rotation_euler = (R.uniform(-0.04, 0.04), R.uniform(-0.04, 0.04), R.uniform(-0.1, 0.1))
	with tag(K.WOOD, 0.3, grain=(1, 0, 0)):
		L.box((x1 - x0 - 0.2, 0.06, 0.06), ((x0 + x1) / 2, (y0 + y1) / 2, 0.2), None, name="stretcher")
	# the balance: post, beam, chains, pans, and its weights
	bx, by = -0.25, 1.12
	with tag(K.BRASS, 0.5, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.08, 0), (0.08, 0.02), (0.02, 0.04), (0.015, 0.5), (0, 0.5)], (bx, by, top), None, seg=16, name="balance")
		L.box((0.56, 0.02, 0.025), (bx, by, top + 0.49), None, name="balancebeam").rotation_euler.y = 0.04
		for sx in (-0.27, 0.27):
			pz = top + 0.16 + (0.012 if sx > 0 else -0.012)
			for a in range(3):
				ang = a * 2.094
				L.tube([(bx + sx, by, top + 0.49), (bx + sx + 0.08 * math.cos(ang), by + 0.08 * math.sin(ang), pz + 0.02)], 0.002, None, seg=3, name="balchain")
			L.lathe([(0, 0), (0.09, 0.015), (0.1, 0.035), (0, 0.025)], (bx + sx, by, pz), None, seg=20, name="pan")
		for k, (r, h) in enumerate(((0.035, 0.03), (0.028, 0.025), (0.022, 0.02), (0.017, 0.016), (0.012, 0.012))):
			L.cyl(r, h, (bx + 0.16 + 0.002 * k, by - 0.17, top + sum(hh for _, hh in ((0.035, 0.03), (0.028, 0.025), (0.022, 0.02), (0.017, 0.016), (0.012, 0.012))[:k])), None, seg=12, name="weight")
	with tag(K.LIVING, 0.5, colour=HERBS[1]):
		for i in range(5):
			L.leaf(0.07, 0.025, (bx - 0.27 + R.uniform(-0.04, 0.04), by + R.uniform(-0.04, 0.04), top + 0.18), (0, 0, R.uniform(0, 6.28)), None, curl=0.05, name="panleaf")
	# mortar and pestle
	with tag(K.STONE, 0.66, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.1, 0), (0.12, 0.03), (0.13, 0.12), (0.115, 0.13), (0.1, 0.05), (0, 0.04)], (-1.05, 0.82, top), None, seg=28, name="mortar")
		L.lathe([(0, 0), (0.03, 0.01), (0.032, 0.04), (0.02, 0.09), (0.017, 0.24), (0, 0.25)], (-1.0, 0.83, top + 0.04), None, seg=12, rot=(0.3, 0.45, 0), name="pestle")
	with tag(K.LIVING, 0.5, colour="7a8a3a"):
		L.cyl(0.085, 0.015, (-1.05, 0.82, top + 0.05), None, seg=20, name="powder")
	# chopping board, knife, chopped herbs, a cut stem
	with tag(K.WOOD, 0.55, grain=(1, 0, 0)):
		L.box((0.42, 0.26, 0.03), (-0.62, 0.78, top + 0.015), None, round_=0.01, name="board").rotation_euler.z = 0.12
	with tag(K.IRON, 0.8, grain=(1, 0, 0)):
		L.box((0.2, 0.04, 0.006), (-0.55, 0.72, top + 0.036), None, name="blade").rotation_euler.z = 0.4
	with tag(K.WOOD, 0.2, grain=(1, 0, 0)):
		L.box((0.11, 0.025, 0.022), (-0.4, 0.78, top + 0.04), None, round_=0.006, name="handle").rotation_euler.z = 0.4
	with tag(K.LIVING, 0.5, colour=HERBS[0]):
		for i in range(22):
			L.leaf(R.uniform(0.02, 0.05), 0.012, (-0.72 + R.uniform(-0.12, 0.1), 0.8 + R.uniform(-0.08, 0.08), top + 0.033), (0, 0, R.uniform(0, 6.28)), None, curl=0.04, name="chop")
	with tag(K.LIVING, 0.5, colour=HERBS[3]):
		L.tube([(-0.95, 0.66, top + 0.012), (-0.7, 0.6, top + 0.014)], 0.006, None, seg=5, name="stem")
		for t in range(5):
			L.leaf(0.08, 0.025, (-0.93 + t * 0.05, 0.65 - t * 0.01, top + 0.015), (0, 0.2, 1.4 + t * 0.6), None, name="stemleaf")
	# the open herbal, inkpot and quill
	with tag(K.CLOTH, 0.2, grain=(1, 0, 0)):
		L.box((0.44, 0.3, 0.025), (0.1, 0.82, top + 0.012), None, name="bookcover").rotation_euler.z = -0.2
	with tag(K.PAPERC, 0.95, grain=(1, 0, 0)):
		for s in (-1, 1):
			o = L.box((0.2, 0.28, 0.03), (0.1 + s * 0.1, 0.82 - s * 0.02, top + 0.035), None, name="page")
			o.rotation_euler = (0, -s * 0.08, -0.2)
	with tag(K.IRON, 0.04, grain=(1, 0, 0)):
		for s in (-1, 1):
			for li in range(7):
				L.box((0.14 if li % 3 else 0.09, 0.006, 0.003), (0.1 + s * 0.1, 0.92 - li * 0.03 - s * 0.02, top + 0.052), None, name="text").rotation_euler = (0, -s * 0.08, -0.2)
	with tag(K.IRON, 0.05, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.035, 0), (0.04, 0.03), (0.015, 0.055), (0.015, 0.06), (0, 0.06)], (0.33, 0.62, top), None, seg=14, name="inkpot")
	with tag(K.PAPERC, 0.95):
		L.tube([(0.33, 0.62, top + 0.05), (0.27, 0.7, top + 0.28)], 0.004, None, seg=4, name="quill")
		for t in range(8):
			p = (0.33 - 0.06 * (0.3 + t * 0.09), 0.62 + 0.08 * (0.3 + t * 0.09), top + 0.05 + 0.23 * (0.3 + t * 0.09))
			L.leaf(0.035, 0.01, p, (0, 0.2, 2.2), None, curl=0.0, name="vane")
	# a skull with a candle at the near corner, a bowl of roots, potions, scattered leaves
	skull((-1.42, 1.18, top), 1.0)
	K.candle((-1.425, 1.17, top + 0.14), h=0.1, r=0.02, lit=True)
	K.candle((0.3, 1.22, top), h=0.18, r=0.026, lit=True)
	with tag(K.WOOD, 0.45, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.07, 0), (0.12, 0.05), (0.13, 0.07), (0.115, 0.07), (0.06, 0.012), (0, 0.012)], (-1.32, 0.66, top), None, seg=20, name="bowl")
	with tag(K.LIVING, 0.5, colour="a07040"):
		for i in range(6):
			a = R.uniform(0, 6.28)
			L.tube([(-1.32 + 0.04 * math.cos(a), 0.66 + 0.04 * math.sin(a), top + 0.05), (-1.32 + 0.09 * math.cos(a + 0.5), 0.66 + 0.09 * math.sin(a + 0.5), top + R.uniform(0.04, 0.09))], 0.018, None, r_end=0.004, seg=6, name="root")
	for i, (px, py, kind) in enumerate(((-0.1, 1.28, "round"), (0.12, 1.25, "tall"), (0.22, 1.05, "squat"), (-1.2, 1.25, "tall"))):
		K.flask((px, py, top), 0.75, POTIONS[(i * 2 + 1) % len(POTIONS)], kind=kind)
	with tag(K.LIVING, 0.5, colour=HERBS[4]):
		for i in range(14):
			L.leaf(R.uniform(0.03, 0.07), 0.015, (R.uniform(x0 + 0.1, x1 - 0.1), R.uniform(y0 + 0.05, y1 - 0.05), top + 0.004), (0, 0, R.uniform(0, 6.28)), None, curl=0.02, name="strewn")


# ------------------------------------------------------------------ hanging things
def hanging():
	z_beam = 2.43 - 0.13
	for i in range(13):
		x = -2.05 + i * 0.33 + R.uniform(-0.06, 0.06)
		if (0.35 < x < 1.15 and R.random() < 0.5) or abs(x - LANTERN[0]) < 0.25:
			continue
		K.herb_bunch((x, 0.9 + R.uniform(-0.08, 0.08), z_beam - 0.07), R.uniform(0.3, 0.48), R.choice(HERBS), seed=100 + i, n=R.randint(7, 11),
			flower=R.choice(FLOWERS) if R.random() < 0.45 else None)
	for i, x in enumerate((-2.0, 2.05)):
		K.herb_bunch((x, -0.6 + R.uniform(-0.06, 0.06), z_beam - 0.07), R.uniform(0.3, 0.45), R.choice(HERBS), seed=200 + i, n=8)
	# garlic plait by the hearth
	with tag(K.CLOTH, 0.5):
		L.tube([(-1.9, 0.9, z_beam - 0.05), (-1.9, 0.9, z_beam - 0.75)], 0.01, None, seg=4, name="plait")
	with tag(K.LIVING, 0.5, colour="ece2cf"):
		for k in range(9):
			z = z_beam - 0.12 - k * 0.07
			for sx in (-1, 1):
				L.sphere(0.035, (-1.9 + sx * 0.03, 0.9 + R.uniform(-0.01, 0.01), z), None, scale=(1, 1, 1.1), sub=2, name="garlic")
	# a lit lantern over the room, an empty cage by the window, a dried bat
	K.lantern((LANTERN[0], LANTERN[1], LANTERN[2] - 0.1), s=1.0, lit=True, hang=z_beam)
	with tag(K.IRON, 0.1, grain=(0, 0, 1)):
		cx, cy, cz = 1.45, 1.9, 1.75
		for k in range(10):
			a = 2 * math.pi * k / 10
			L.tube([(cx + 0.11 * math.cos(a), cy + 0.11 * math.sin(a), cz), (cx + 0.09 * math.cos(a), cy + 0.09 * math.sin(a), cz + 0.25)], 0.003, None, seg=3, name="cage")
		for zz in (cz, cz + 0.12, cz + 0.25):
			rr = 0.11 if zz < cz + 0.2 else 0.09
			L.tube([(cx + rr * math.cos(t), cy + rr * math.sin(t), zz) for t in [2 * math.pi * k / 16 for k in range(17)]], 0.004, None, seg=3, name="cagering")
		L.tube([(cx, cy, cz + 0.25), (cx, cy, cz + 0.35), (cx, cy, z_beam + 0.12)], 0.004, None, seg=3, name="cagechain")
	with tag(K.IRON, 0.05):
		bx, by, bz = 0.15, 0.9, z_beam - 0.2
		L.sphere(0.03, (bx, by, bz), None, scale=(0.8, 0.8, 1.4), sub=2, name="bat")
		for sx in (-1, 1):
			L.leaf(0.16, 0.06, (bx, by, bz + 0.02), (0, 1.35, 0 if sx > 0 else math.pi), None, curl=0.3, name="batwing")
		L.tube([(bx, by, bz + 0.04), (bx, by, z_beam - 0.07)], 0.003, None, seg=3, name="batfoot")


# ------------------------------------------------------------------ floor clutter
def floor_things():
	# a pale cat asleep by the fire
	with tag(K.CLOTH, 0.84, grain=(0, 1, 0)):
		cx, cy = -1.55, 1.75
		L.sphere(0.15, (cx, cy, 0.09), None, scale=(1.0, 1.35, 0.6), sub=3, name="cat")
		L.sphere(0.075, (cx + 0.06, cy - 0.17, 0.11), None, scale=(1.0, 1.0, 0.9), sub=2, name="cathead")
		for sx in (-1, 1):
			L.lathe([(0, 0), (0.025, 0), (0, 0.05)], (cx + 0.06 + sx * 0.04, cy - 0.18, 0.165), None, seg=5, rot=(0.2, sx * 0.3, 0), name="catear")
		L.tube([(cx - 0.1, cy + 0.15, 0.05), (cx - 0.16, cy - 0.02, 0.04), (cx - 0.05, cy - 0.2, 0.04), (cx + 0.08, cy - 0.24, 0.05)], 0.028, None, r_end=0.02, seg=8, name="cattail")
	with tag(K.CLOTH, 0.4, grain=(1, 0, 0)):
		L.box((0.9, 1.3, 0.015), (-1.4, 1.1, 0.008), None, name="rug").rotation_euler.z = 0.08
	# baskets, a slumped sack, a broom in the corner, a stool, a dresser
	with tag(K.CLOTH, 0.48, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.18, 0), (0.24, 0.22), (0.25, 0.24), (0.22, 0.24), (0, 0.03)], (-1.8, 2.0, 0.0), None, seg=20, name="basket")
		L.tube([(-1.8 + 0.23 * math.cos(t), 2.0, 0.24 + 0.2 * math.sin(t)) for t in [math.pi * k / 10 for k in range(11)]], 0.012, None, seg=5, name="basketh")
	with tag(K.LIVING, 0.5, colour="a07040"):
		for i in range(5):
			L.sphere(0.05, (-1.8 + R.uniform(-0.1, 0.1), 2.0 + R.uniform(-0.1, 0.1), 0.24), None, scale=(1, 0.8, 0.7), sub=2, name="tuber")
	with tag(K.CLOTH, 0.62, grain=(0, 0, 1)):
		o = L.sphere(0.24, (0.05, 2.12, 0.2), None, scale=(1.0, 0.85, 1.05), sub=3, name="sack")
		L.sphere(0.12, (0.05, 2.12, 0.46), None, scale=(0.8, 0.8, 0.6), sub=2, name="sacktop")
	with tag(K.WOOD, 0.42):
		L.tube([(1.62, 2.27, 0.06), (1.42, 2.36, 1.55)], 0.016, None, seg=6, name="broomstick")
	with tag(K.CLOTH, 0.5, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.12, 0.0), (0.06, 0.32), (0.025, 0.36), (0, 0.36)], (1.63, 2.27, 0.0), None, seg=12, rot=(0, 0, 0), name="broomhead").rotation_euler = (0.06, 0.13, 0)
	with tag(K.WOOD, 0.32, grain=(0, 0, 1)):
		L.cyl(0.17, 0.04, (-1.2, -0.05, 0.42), None, seg=14, name="stool")
		for a in range(3):
			ang = a * 2.094
			L.tube([(-1.2 + 0.1 * math.cos(ang), -0.05 + 0.1 * math.sin(ang), 0.42), (-1.2 + 0.16 * math.cos(ang), -0.05 + 0.16 * math.sin(ang), 0.0)], 0.018, None, seg=5, name="stoolleg")
	K.flask((-1.25, -0.03, 0.46), 0.8, POTIONS[6], kind="round")
	# a crooked dresser on the right, crowded on top
	with tag(K.WOOD, 0.3, grain=(0, 0, 1)):
		L.box((0.5, 0.75, 1.3), (2.33, 1.85, 0.65), None, name="dresser")
	with tag(K.WOOD, 0.45, grain=(1, 0, 0)):
		for k in range(4):
			L.box((0.02, 0.66, 0.24), (2.07, 1.85, 0.2 + k * 0.29), None, name="drawer")
	with tag(K.BRASS, 0.6):
		for k in range(4):
			L.sphere(0.018, (2.05, 1.85, 0.2 + k * 0.29), None, sub=1, name="knob")
	for i in range(5):
		K.jar((2.35 + R.uniform(-0.12, 0.12), 1.55 + i * 0.14, 1.3), R.uniform(0.04, 0.07), R.uniform(0.12, 0.26), R.choice(POTIONS), fill=R.uniform(0.4, 0.9), lid=R.choice(("cork", "cloth")))
	K.potted((2.3, 2.15, 1.3), 0.08, 0.12, HERBS[5], flower_col=FLOWERS[0], height=0.35, stems=5, leaf_len=0.08, seed=13, flower="spike")


# ------------------------------------------------------------------ the night outside
def outside():
	with U.outdoors():
		K.night_view(2.75, x_range=(-45, 45), band=(34, 70), n=55, hmin=5, hmax=9,
			framing=[(-3.2, 11, 10), (4.0, 14, 12), (1.2, 22, 9), (-6.5, 18, 11)], seed=2, base=0.0, drop=0.03)


def markers():
	U.marker("Spawn", SPAWN)
	U.marker("Spawn_target", SPAWN_LOOK)
	U.marker("Light_fire", (-2.25, 1.35, 0.55))
	dx, dy = TABLE_SHIFT
	U.marker("Light_lantern", LANTERN)
	U.marker("Light_candle_skull", (-1.95, 0.995, 1.83))
	U.marker("Light_candle_table", (-1.425 + dx, 1.17 + dy, 1.13))
	U.marker("Light_candle_table2", (0.3 + dx, 1.22 + dy, 1.08))
	U.marker("Light_candle_sill", (0.8, 2.36, 1.04))
	U.marker("Light_moon", (0.9, 9.0, 5.2))
	U.marker("Light_moon_target", (0.55, 1.0, 0.3))
	U.marker("Moon", (-8.0, 150.0, 16.0))


def preview(path):
	cam = L.camera((SPAWN[0], SPAWN[1], 1.6), SPAWN_LOOK, lens=22)
	L.sun((0.1, -0.8, -0.5), 2.0)
	L.world("a0a0a0", 0.8)
	L.engine_workbench()
	bpy.context.scene.display.shading.color_type = "OBJECT"
	for o in bpy.data.objects:
		if o.type == "MESH":
			if o.get("colour"):
				o.color = L.lin(o["colour"])
			elif o.get("flame"):
				o.color = L.lin("f0a040")
			else:
				v = float(o.get("val", 0.7))
				o.color = (v, v, v * 0.95 + 0.05, 1)
	L.render(path, 960)


L.reset()
shell()
hearth()
mantel()
window()
shelves()
shifted(table, *TABLE_SHIFT)
hanging()
floor_things()
outside()
K.finish_tags()
U.apply_modifiers()
U.crookify(amount=1.5, lean_deg=4.0, skip=("snow", "tier", "tsnow", "trunk"))
if PREVIEW:
	preview(PREVIEW)
U.bake()
U.merge()
markers()
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
U.export(OUT)
