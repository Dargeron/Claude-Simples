"""The whole Lab, bigger: a room of 10 x 8 metres with the cauldron in the middle,
hung under a tall hood and chimney, and places for the Alchemy Table, the six path
stations and the plants (Albert, 29 October 2026: "the Lab room will need to be
much bigger ... more space atop the cauldron").

	[LAB_PREVIEW=preview.png] blender -b --factory-startup --python tools/blender/unity/lab_room.py -- <out.fbx>

Like lab_corner.py, it builds with the concepts kit, bends every line a little,
bakes the print data and writes an FBX. The Unity scene builder adds what has to
move or be worked (the Table, the stations' apparatus, the plants, the brew) at the
marker empties exported here.

Blender coordinates, metres, Z up. The back wall (two windows to the night) is at
y = 4, the door in the front wall at y = -4 (the lane and the village beyond it),
the hearth in the middle at (0, HY).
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
OUT = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "..", "unity", "Assets", "Simples", "Models", "LabRoom.fbx")
PREVIEW = os.environ.get("LAB_PREVIEW")
R = random.Random(29)

HERBS = ["5f8f3a", "7a9a3c", "3f7a4a", "8aa040", "6a8a30", "4f7f5a"]
FLOWERS = ["8a5ac8", "b04060", "e0b030", "d07a30", "c8a0e0", "f0e8d0"]
POTIONS = ["c03a4a", "4ab0a0", "8a5ad2", "e0b040", "5aa040", "d06a90", "3a6ac0", "a07a30", "6a3a8a"]

X0, X1, Y0, Y1 = -5.0, 5.0, -4.0, 4.0      # inside faces of the walls
WALL_H, CEIL = 3.4, 3.42
HY = 0.6                                   # the hearth's centre, a little toward the back
HOOD_Z0, HOOD_Z1 = 2.5, CEIL               # the hood's mouth and where it meets the ceiling
WINDOWS = [(-2.6, 1.0), (1.6, 1.0)]        # (x, width) on the back wall
DOOR = (-3.3, 1.0, 2.1)                    # x, width, height on the front wall
STATIONS = {                               # where each path's apparatus stands (Unity builds it)
	"Calcination": (-1.75, HY - 0.1, 0.62),     # the little furnace on the hearth's west side
	"Decoction": (1.75, HY - 0.1, 0.55),        # the brazier on its east side
	"Fermentation": (-1.6, -1.25, 0.42),        # a crock on a low stand, warm from the fire
	"Trituration": (-4.3, 0.2, 0.9),            # the worktable on the west wall
	"Distillation": (4.3, 1.4, 0.92),           # the east bench, its north end
	"Sublimation": (4.3, -0.6, 0.92),           # the east bench, its south end
}
TABLE = (2.35, -2.35)                      # the Alchemy Table (Unity builds it)
PLANTS = [(-3.75 + 0.5 * i, 3.5, 0.82) for i in range(6)]   # pots on the bench under the west window
CANDLE = (-2.35, -3.86, 1.3)                # the night candle on its bracket by the door (Unity builds it)
LECTERN = (4.35, -3.0, 0.0)                # the grimoire's lectern in the south-east corner (Unity builds it)
SPAWN = (0.0, -3.2, 0.0)
SPAWN_LOOK = (0.0, HY, 1.2)
LANTERNS = [(-2.4, -1.4, 2.55), (2.6, 1.9, 2.55), (-3.9, 2.4, 2.55)]


# ------------------------------------------------------------------ room shell
def shell():
	t, h = 0.3, WALL_H
	win = [((w, 0.6, 1.25), (x, Y1 + 0.15, 1.75)) for x, w in WINDOWS]
	K.wall_box((X1 - X0 + 2 * t, t, h), (0, Y1 + t / 2, h / 2), K.PLASTER, 0.82, grain=(1, 0, 0), openings=win)
	dx, dw, dh = DOOR
	K.wall_box((X1 - X0 + 2 * t, t, h), (0, Y0 - t / 2, h / 2), K.PLASTER, 0.8, grain=(1, 0, 0), openings=[((dw, 0.6, dh), (dx, Y0 - t / 2, dh / 2))])
	K.wall_box((t, Y1 - Y0, h), (X0 - t / 2, 0, h / 2), K.PLASTER, 0.8, grain=(0, 1, 0))
	K.wall_box((t, Y1 - Y0, h), (X1 + t / 2, 0, h / 2), K.PLASTER, 0.8, grain=(0, 1, 0))
	# the doorway: Unity hangs the door in it (a hatch in its upper half opens on the night callers);
	# here only its frame
	for sx in (-1, 1):
		K.beam((dx + sx * (dw / 2 + 0.06), Y0 + 0.02, 0.0), (dx + sx * (dw / 2 + 0.06) + R.uniform(-0.02, 0.02), Y0 + 0.02, dh + 0.08), 0.14, 0.1, val=0.2, seed=50 + sx)
	K.beam((dx - dw / 2 - 0.16, Y0 + 0.02, dh + 0.1), (dx + dw / 2 + 0.16, Y0 + 0.02, dh + 0.1), 0.12, 0.16, val=0.18, seed=53)
	# floor: boards, and flagstones round the hearth
	K.boards(X0, X1, Y0, Y1, 0.0, along="y", width=0.26, val=0.5, seed=8)
	K.flagstones(-2.2, 2.2, HY - 2.2, HY + 2.2, 0.012, val=0.6, seed=11, size=0.5)
	# the ceiling: boards on joists, two great beams, and a hole where the chimney goes up
	with tag(K.WOOD, 0.22, grain=(0, 1, 0)):
		x = X0
		while x < X1:
			w = R.uniform(0.2, 0.32)
			if abs(x + w / 2) < 0.62:
				# boards stop short of the chimney
				L.box((w - 0.01, HY - 0.62 - Y0, 0.03), (x + w / 2, (Y0 + HY - 0.62) / 2, CEIL), None, name="ceilboard")
				L.box((w - 0.01, Y1 - HY - 0.62, 0.03), (x + w / 2, (Y1 + HY + 0.62) / 2, CEIL), None, name="ceilboard")
			else:
				L.box((w - 0.01, Y1 - Y0, 0.03), (x + w / 2, 0, CEIL), None, name="ceilboard")
			x += w
	for y, sag in ((-2.3, 0.07), (2.6, 0.08)):
		K.beam((X0, y, CEIL - 0.15), (X1, y, CEIL - 0.15), 0.28, 0.3, val=0.18, seed=int(y * 10) + 5, sag=sag)
	for x in (-3.8, -2.0, 2.0, 3.8):
		K.beam((x, Y0, CEIL - 0.06), (x, Y1, CEIL - 0.06), 0.13, 0.11, val=0.25, seed=int(x * 10) + 40)
	# timber framing, none of it plumb
	for x in (-4.2, -1.0, 0.6, 3.3):
		K.beam((x + R.uniform(-0.03, 0.03), Y1 - 0.03, 0.0), (x + R.uniform(-0.06, 0.06), Y1 - 0.03, WALL_H - 0.1), 0.17, 0.08, val=0.24, seed=int(x * 7) + 60)
	for y in (-2.6, 0.2, 2.8):
		K.beam((X0 + 0.03, y, 0.0), (X0 + 0.03, y + R.uniform(-0.05, 0.05), WALL_H - 0.1), 0.17, 0.08, val=0.24, seed=int(y * 7) + 70)
		K.beam((X1 - 0.03, y, 0.0), (X1 - 0.03, y + R.uniform(-0.05, 0.05), WALL_H - 0.1), 0.17, 0.08, val=0.24, seed=int(y * 7) + 80)
	K.beam((X0 + 0.03, Y0 + 0.2, 1.3), (X0 + 0.03, Y1 - 0.2, 1.3), 0.12, 0.07, val=0.26, seed=91)
	K.beam((X1 - 0.03, Y0 + 0.2, 1.3), (X1 - 0.03, Y1 - 0.2, 1.3), 0.12, 0.07, val=0.26, seed=92)


# ------------------------------------------------------------------ the hearth, the hood, the cauldron
def stone_block(cx, cy, z0, w, h, d, axis="x", val=0.6):
	with tag(K.STONE, val * R.uniform(0.82, 1.12), grain=(0, 1, 0) if axis == "x" else (1, 0, 0)):
		size = (d, w, h) if axis == "x" else (w, d, h)
		o = L.box(size, (cx, cy, z0 + h / 2), None, round_=min(w, h) * 0.18, name="stone")
		o.rotation_euler = (R.uniform(-0.04, 0.04), R.uniform(-0.04, 0.04), R.uniform(-0.05, 0.05))
	return o


def hearth():
	half = 1.15
	# a low kerb of rough stones round a square of hearthstones
	for side in range(4):
		for k in range(6):
			u = -half + (k + 0.5) * (2 * half / 6)
			if side < 2:
				stone_block(u, HY + (half if side == 0 else -half), 0.0, 0.36, 0.26, 0.3, axis="y", val=0.55)
			else:
				stone_block((half if side == 2 else -half), HY + u, 0.0, 0.36, 0.26, 0.3, axis="x", val=0.55)
	with tag(K.STONE, 0.42, grain=(0, 1, 0)):
		L.box((2 * half - 0.2, 2 * half - 0.2, 0.2), (0, HY, 0.1), None, round_=0.03, name="hearthbed")
	with tag(K.STONE, 0.08):
		L.cyl(0.62, 0.03, (0, HY, 0.2), None, seg=24, name="ash")
	# the fire: logs, embers, flames
	with tag(K.WOOD, 0.18):
		for i, a in enumerate((0.3, -0.5, 1.1, 2.0, 2.7)):
			L.lathe([(0, -0.38), (0.07, -0.38), (0.075, 0.38), (0, 0.38)], (0.05 * math.cos(a), HY + 0.05 * math.sin(a), 0.3 + 0.04 * (i % 2)), None, seg=9, rot=(0, math.pi / 2, a), name="log")
	with tag(K.FLAME, 1.0, flame=True):
		for i, (dx, dy, s) in enumerate([(-0.12, 0.0, 0.9), (0.05, 0.08, 1.25), (0.15, -0.06, 0.85), (0.0, -0.12, 0.7), (-0.05, 0.14, 0.65)]):
			prof = [(0, 0), (0.12, 0.05), (0.14, 0.16), (0.1, 0.32), (0.035, 0.47), (0, 0.58)]
			L.lathe(prof, (dx, HY + dy, 0.3), None, seg=12, rot=(R.uniform(-0.2, 0.2), R.uniform(-0.25, 0.25), 0), scale=(s, s * 0.85, s), name="flame")
		for i in range(14):
			L.sphere(R.uniform(0.02, 0.045), (R.uniform(-0.3, 0.3), HY + R.uniform(-0.3, 0.3), 0.24), None, sub=1, name="ember")
	# the hood: a plastered frustum on timber, high above the fire, and the chimney
	with tag(K.PLASTER, 0.72, grain=(0, 0, 1)):
		rb, rt = 1.35 * math.sqrt(2), 0.5 * math.sqrt(2)
		prof = [(rb, 0.0), (rt, HOOD_Z1 - HOOD_Z0), (rt - 0.09, HOOD_Z1 - HOOD_Z0), (rb - 0.09, 0.0), (rb, 0.0)]
		L.lathe(prof, (0, HY, HOOD_Z0), None, seg=4, rot=(0, 0, math.pi / 4), name="hood")
		L.box((1.1, 1.1, 2.4), (0, HY, CEIL + 1.2), None, name="chimney")
	with tag(K.WOOD, 0.2, grain=(1, 0, 0)):
		for s in (-1, 1):
			L.box((2.9, 0.16, 0.16), (0, HY + s * 1.35, HOOD_Z0 - 0.02), None, name="hoodbeam")
			L.box((0.16, 2.9, 0.16), (s * 1.35, HY, HOOD_Z0 - 0.02), None, name="hoodbeam")
	# four posts hold the hood's frame: oak, a little crooked
	for sx in (-1, 1):
		for sy in (-1, 1):
			K.beam((sx * 1.3, HY + sy * 1.3, 0.26), (sx * 1.3 + R.uniform(-0.03, 0.03), HY + sy * 1.3, HOOD_Z0 - 0.06), 0.15, 0.15, val=0.22, seed=sx * 3 + sy + 100)
	# an iron bar across the hood's mouth, a long chain, and the great cauldron
	with tag(K.IRON, 0.06):
		L.tube([(-1.3, HY, HOOD_Z0 - 0.12), (1.3, HY, HOOD_Z0 - 0.12)], 0.025, None, seg=6, name="bar")
		cz = 0.5
		s = 1.35
		top = cz + 0.51 * s
		for k in range(int((HOOD_Z0 - 0.15 - (top + 0.3)) / 0.06)):
			z = HOOD_Z0 - 0.15 - k * 0.06
			L.tube([(0, HY, z), (0, HY, z - 0.045)], 0.012, None, seg=4, name="chain")
		prof = [(0, 0), (0.18, 0.01), (0.3, 0.08), (0.37, 0.2), (0.38, 0.31), (0.35, 0.42), (0.33, 0.46), (0.37, 0.48), (0.37, 0.51), (0.32, 0.51), (0.3, 0.46), (0.28, 0.4), (0, 0.4)]
		L.lathe(prof, (0, HY, cz), None, seg=48, scale=(s, s, s), name="cauldron")
		L.tube([(0.36 * s * math.cos(t), HY, top + 0.3 * s * math.sin(t)) for t in [math.pi * k / 12 for k in range(13)]], 0.012, None, seg=5, name="bail")
		for a in (0.3, 2.4, 4.4):
			L.tube([(0.3 * s * math.cos(a), HY + 0.3 * s * math.sin(a), cz + 0.05), (0.42 * s * math.cos(a), HY + 0.42 * s * math.sin(a), 0.2)], 0.02, None, seg=5, name="cauldronfoot")
	# the little furnace for calcining, on the hearth's west side: stones round a bed of coals
	fx, fy, _ = STATIONS["Calcination"]
	for k in range(5):
		a = k / 5 * 2 * math.pi
		stone_block(fx + 0.22 * math.cos(a), fy + 0.22 * math.sin(a), 0.2, 0.2, 0.36, 0.2, axis="x", val=0.5)
	with tag(K.FLAME, 1.0, flame=True):
		for i in range(8):
			L.sphere(R.uniform(0.03, 0.05), (fx + R.uniform(-0.1, 0.1), fy + R.uniform(-0.1, 0.1), 0.5), None, sub=1, name="ember")
	# a brazier on the east side, for the decoction pot
	bx, by, _ = STATIONS["Decoction"]
	with tag(K.IRON, 0.1):
		L.lathe([(0, 0), (0.18, 0.0), (0.24, 0.12), (0.22, 0.13), (0.16, 0.02), (0, 0.02)], (bx, by, 0.28), None, seg=20, name="brazier")
		for a in (0.5, 2.6, 4.7):
			L.tube([(bx + 0.2 * math.cos(a), by + 0.2 * math.sin(a), 0.33), (bx + 0.26 * math.cos(a), by + 0.26 * math.sin(a), 0.2)], 0.012, None, seg=4, name="brazierleg")
	with tag(K.FLAME, 1.0, flame=True):
		for i in range(7):
			L.sphere(R.uniform(0.025, 0.045), (bx + R.uniform(-0.1, 0.1), by + R.uniform(-0.1, 0.1), 0.38), None, sub=1, name="ember")
	# bellows, poker and tongs leaning on a post, a woodpile and a water bucket
	with tag(K.CLOTH, 0.32, grain=(0, 0, 1)):
		o = L.box((0.26, 0.04, 0.42), (-0.5, HY - 1.38, 0.5), None, round_=0.03, name="bellows")
		o.rotation_euler = (0.25, 0, 0)
	with tag(K.IRON, 0.08):
		L.tube([(1.22, HY - 1.2, 0.27), (1.26, HY - 1.26, 1.2)], 0.012, None, seg=5, name="poker")
		L.tube([(1.18, HY - 1.24, 0.27), (1.24, HY - 1.3, 1.15)], 0.01, None, seg=5, name="tongs")
	with tag(K.WOOD, 0.32):
		for row, n in enumerate((5, 4, 3)):
			for i in range(n):
				x = -0.6 + i * 0.16 + row * 0.08 + R.uniform(-0.015, 0.015)
				L.lathe([(0, -0.3), (0.075, -0.3), (0.078, 0.3), (0, 0.3)], (x, HY + 1.75, 0.08 + row * 0.14), None, seg=9, rot=(math.pi / 2, 0, R.uniform(-0.1, 0.1)), name="logpile")
	with tag(K.WOOD, 0.4, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.17, 0), (0.2, 0.34), (0.185, 0.34), (0.15, 0.02), (0, 0.02)], (0.85, HY - 1.75, 0.0), None, seg=20, name="bucket")


# ------------------------------------------------------------------ windows and the night
def windows():
	for cx, w in WINDOWS:
		z0, z1 = 1.15, 2.35
		K.window(cx, Y1 + 0.15, z0, z1, w, axis="y", depth=0.3, panes=(1, 1), val=0.2, sill=False, frame=0.045)
		with tag(K.IRON, 0.1):
			for c in [k * 0.16 for k in range(-8, 9)]:
				for sgn in (1, -1):
					pts = []
					for u in [-w / 2 + w * t / 20 for t in range(21)]:
						v = (z0 + z1) / 2 + sgn * (u - c)
						if z0 <= v <= z1:
							pts.append((cx + u, Y1 + 0.15, v))
					if len(pts) >= 2:
						L.tube([pts[0], pts[-1]], 0.005, None, seg=4, name="lead")
		K.winter_glass(cx, Y1 + 0.16, z0, z1, w, axis="y", panes=(4, 5), out=0.18, seed=int(cx * 10) + 3, frost=0.45)
		with tag(K.WOOD, 0.4, grain=(1, 0, 0)):
			L.box((w + 0.18, 0.34, 0.06), (cx, Y1 - 0.02, z0 - 0.03), None, name="sill")
		K.candle((cx + 0.3, Y1 - 0.05, z0), h=0.08, r=0.03, lit=True)
	for o in bpy.data.objects:
		if o.name.startswith("icicle"):
			o["outside"] = True
	with U.outdoors():
		K.night_view(Y1 + 0.35, x_range=(-45, 45), band=(36, 72), n=55, hmin=5, hmax=9,
			framing=[(-6.0, 13, 10), (5.0, 15, 12), (1.0, 24, 9), (-9.5, 20, 11)], seed=2, base=0.0, drop=0.03)


# ------------------------------------------------------------------ the lane outside the door
def lane_z(x, y):
	"""The ground south of the house: level at the doorstep, then falling gently to the village in its hollow."""
	d = max(0.0, (Y0 - 0.3) - y)
	roll = (K.ground_z(x, y, base=0.0)) * min(1.0, d / 14.0)
	return -0.05 - 0.045 * max(0.0, d - 4.0) + 0.5 * roll


def lane():
	"""What the door's hatch shows: the snow lane, a fence, pines, and the village's few lit windows far off."""
	dx = DOOR[0]
	with U.outdoors():
		K.terrain(-90, 90, -170, Y0 - 0.3, 60, 60, zf=lane_z)
		rr = random.Random(77)
		# a fence along the path from the door
		for sx in (-1, 1):
			for k in range(7):
				y = Y0 - 1.2 - k * 1.9
				x = dx + sx * (1.5 + 0.12 * k) + rr.uniform(-0.08, 0.08)
				with tag(K.WOOD, 0.15, grain=(0, 0, 1)):
					o = L.box((0.1, 0.1, 1.05), (x, y, lane_z(x, y) + 0.45), None, name="snowpost")
					o.rotation_euler = (rr.uniform(-0.08, 0.08), rr.uniform(-0.08, 0.08), rr.uniform(0, 1))
				with tag(K.SNOW, 1.0):
					L.box((0.15, 0.15, 0.06), (x, y, lane_z(x, y) + 1.0), None, round_=0.02, name="snowcap")
		# the village in its hollow: dark gables under snow, a lit window here and there, the church
		houses = [(-13, -34, 5.0, 2.6, 1), (-5, -41, 6.0, 2.8, 0), (4, -36, 5.0, 2.5, 1), (12, -44, 6.5, 3.0, 1), (-21, -47, 5.5, 2.6, 0),
			(20, -38, 4.5, 2.4, 0), (-2, -52, 5.0, 2.6, 1), (9, -58, 6.0, 2.8, 0), (-14, -60, 5.0, 2.6, 1), (27, -55, 5.5, 2.7, 1)]
		for i, (x, y, w, h, lit) in enumerate(houses):
			z = lane_z(x, y) - 0.2
			dpt = w * 0.75
			with tag(K.WOOD, 0.1, grain=(0, 0, 1)):
				L.box((w, dpt, h), (x, y, z + h / 2), None, name="snowhouse")
			with tag(K.SNOW, 1.0, grain=(1, 0, 0)):
				o = L.box((w + 0.5, dpt * 0.76, dpt * 0.76), (x, y, z + h), None, name="snowroof")
				o.rotation_euler = (math.pi / 4, 0, 0)
			with tag(K.WOOD, 0.1):
				L.box((0.5, 0.5, 1.2), (x + w * 0.3, y, z + h + dpt * 0.45), None, name="snowchimney")
			if lit:
				with tag(K.FLAME, 1.0, flame=True):
					# round, not flat: the flame shader prints faces seen square-on as bare paper
					L.sphere(0.42, (x - w * 0.2, y + dpt / 2 + 0.05, z + 1.4), None, scale=(1.0, 0.3, 1.1), sub=2, name="window_light")
		cx, cy = 2.0, -47.0
		cz = lane_z(cx, cy) - 0.2
		with tag(K.STONE, 0.12, grain=(0, 0, 1)):
			L.box((3.2, 3.2, 10.0), (cx, cy, cz + 5.0), None, name="snowtower")
			L.box((9.0, 4.5, 5.0), (cx + 6.0, cy, cz + 2.5), None, name="snownave")
		with tag(K.SNOW, 1.0, grain=(1, 0, 0)):
			o = L.box((9.4, 3.4, 3.4), (cx + 6.0, cy, cz + 5.0), None, name="snowroof")
			o.rotation_euler = (math.pi / 4, 0, 0)
			L.lathe([(0, 0), (2.3, 0), (0, 3.4)], (cx, cy, cz + 10.0), None, seg=4, rot=(0, 0, math.pi / 4), name="snowspire")
		# pines: a few near the path for depth, a dark band behind the village
		for (x, y, h) in [(dx - 5.5, Y0 - 7, 9), (dx + 6.5, Y0 - 10, 11), (dx - 11, Y0 - 16, 10), (dx + 13, Y0 - 20, 12), (-24, -30, 11), (30, -30, 12)]:
			K.pine(x, y, h, z0=lane_z(x, y) - 0.2, seed=rr.randrange(1000), width=0.26)
		for i in range(60):
			x = rr.uniform(-70, 70)
			y = rr.uniform(-110, -70)
			K.pine(x, y, rr.uniform(6, 10), z0=lane_z(x, y) - 0.2, seed=rr.randrange(1000), tiers=6, width=rr.uniform(0.22, 0.3), far=True)


# ------------------------------------------------------------------ furniture
def plant_bench():
	"""The bench under the west window, where the potted plants grow (Unity puts them)."""
	x0, x1, y = -4.0, -1.0, 3.5
	with tag(K.WOOD, 0.42, grain=(1, 0, 0)):
		L.box((x1 - x0, 0.6, 0.06), ((x0 + x1) / 2, y, 0.79), None, name="benchtop")
		L.box((x1 - x0 - 0.1, 0.5, 0.04), ((x0 + x1) / 2, y, 0.22), None, name="benchshelf")
	with tag(K.WOOD, 0.28, grain=(0, 0, 1)):
		for lx in (x0 + 0.08, (x0 + x1) / 2, x1 - 0.08):
			for ly in (y - 0.24, y + 0.24):
				L.box((0.07, 0.07, 0.76), (lx, ly, 0.38), None, name="benchleg")
	# a watering can, a trowel, spare pots underneath
	with tag(K.IRON, 0.45, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.1, 0), (0.1, 0.18), (0, 0.18)], (x1 - 0.25, y - 0.1, 0.24), None, seg=16, name="can")
		L.tube([(x1 - 0.17, y - 0.1, 0.3), (x1 - 0.02, y - 0.12, 0.42)], 0.012, None, seg=5, name="spout")
	with tag(K.STONE, 0.62, grain=(0, 0, 1)):
		for k in range(4):
			L.lathe([(0, 0), (0.07, 0), (0.09, 0.12), (0.08, 0.12), (0.065, 0.015), (0, 0.015)], (x0 + 0.3 + k * 0.22, y + 0.05, 0.24 + (k % 2) * 0.02), None, seg=14, name="sparepot")


def shelf_run(x0, x1, y, zs):
	"""Shelves on the back wall between x0 and x1, crowded with jars, books, scrolls and boxes."""
	for k, z in enumerate(zs):
		with tag(K.WOOD, 0.36, grain=(1, 0, 0)):
			L.box((x1 - x0, 0.27, 0.035), ((x0 + x1) / 2, y, z), None, name="shelf")
		with tag(K.WOOD, 0.3):
			for bx in (x0 + 0.12, (x0 + x1) / 2, x1 - 0.12):
				L.box((0.04, 0.22, 0.12), (bx, y + 0.03, z - 0.08), None, name="bracket")
		x = x0 + 0.05
		while x < x1 - 0.1:
			r = R.random()
			if r < 0.55:
				jr, jh = R.uniform(0.035, 0.075), R.uniform(0.09, 0.26)
				K.jar((x + jr, y - 0.01 + R.uniform(-0.04, 0.04), z + 0.018), jr, jh, R.choice(POTIONS + HERBS) if R.random() > 0.15 else None,
					fill=R.uniform(0.3, 0.9), lid=R.choice(("cork", "cloth", "cork", None)), neck=R.uniform(0.55, 0.9))
				x += jr * 2 + R.uniform(0.01, 0.04)
			elif r < 0.75:
				n = R.randint(2, 6)
				lean = R.uniform(-0.25, 0.25) if R.random() < 0.6 else 0
				for b in range(n):
					bh, bw = R.uniform(0.15, 0.25), R.uniform(0.03, 0.06)
					with tag(K.CLOTH, R.uniform(0.15, 0.6), grain=(0, 0, 1)):
						o = L.box((bw, 0.17, bh), (x + bw / 2, y, z + 0.018 + bh / 2), None, round_=0.004, name="book")
						o.rotation_euler.y = lean
					x += bw + 0.004
				x += 0.03
			elif r < 0.88:
				with tag(K.PAPERC, 0.9, grain=(1, 0, 0)):
					for s in range(R.randint(1, 3)):
						L.lathe([(0, -0.11), (0.022, -0.11), (0.022, 0.11), (0, 0.11)], (x + 0.12, y - 0.03 + s * 0.04, z + 0.04), None, seg=10, rot=(0, math.pi / 2, R.uniform(-0.3, 0.3)), name="scroll")
				x += 0.27
			else:
				with tag(K.WOOD, R.uniform(0.3, 0.55)):
					bw = R.uniform(0.1, 0.18)
					L.box((bw, 0.16, R.uniform(0.06, 0.12)), (x + bw / 2, y, z + 0.07), None, round_=0.006, name="box")
				x += bw + 0.03


def worktable_west():
	"""The long worktable on the west wall: the mortar's place (Unity), herbals, jars."""
	x0, x1, y0, y1, top = -4.85, -3.85, -1.4, 1.8, 0.86
	with tag(K.WOOD, 0.42, grain=(0, 1, 0)):
		L.box((x1 - x0, y1 - y0, 0.08), ((x0 + x1) / 2, (y0 + y1) / 2, top - 0.04), None, name="tabletop")
	with tag(K.WOOD, 0.26, grain=(0, 0, 1)):
		for (lx, ly) in ((x0 + 0.1, y0 + 0.1), (x1 - 0.1, y0 + 0.1), (x0 + 0.1, y1 - 0.1), (x1 - 0.1, y1 - 0.1), (x1 - 0.1, (y0 + y1) / 2)):
			L.box((0.1, 0.1, top - 0.08), (lx, ly, (top - 0.08) / 2), None, name="tableleg")
	# an open herbal, ink and quill toward the north end
	with tag(K.CLOTH, 0.2, grain=(0, 1, 0)):
		L.box((0.32, 0.46, 0.025), (-4.35, 1.25, top + 0.012), None, name="bookcover").rotation_euler.z = 0.1
	with tag(K.PAPERC, 0.95, grain=(0, 1, 0)):
		for s in (-1, 1):
			L.box((0.3, 0.21, 0.03), (-4.35, 1.25 + s * 0.11, top + 0.035), None, name="page").rotation_euler = (s * 0.08, 0, 0.1)
	with tag(K.IRON, 0.05, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.035, 0), (0.04, 0.03), (0.015, 0.055), (0.015, 0.06), (0, 0.06)], (-4.1, 1.6, top), None, seg=14, name="inkpot")
	K.candle((-4.6, 1.55, top), h=0.16, r=0.026, lit=True)
	# jars and a bowl of roots at the south end
	for i in range(5):
		K.jar((-4.6 + R.uniform(-0.1, 0.1), -1.2 + i * 0.13, top), R.uniform(0.04, 0.065), R.uniform(0.1, 0.22), R.choice(POTIONS), fill=R.uniform(0.4, 0.9), lid=R.choice(("cork", "cloth")))
	with tag(K.WOOD, 0.45, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.07, 0), (0.12, 0.05), (0.13, 0.07), (0.115, 0.07), (0.06, 0.012), (0, 0.012)], (-4.15, -0.75, top), None, seg=20, name="bowl")
	with tag(K.LIVING, 0.5, colour="a07040"):
		for i in range(6):
			a = R.uniform(0, 6.28)
			L.tube([(-4.15 + 0.04 * math.cos(a), -0.75 + 0.04 * math.sin(a), top + 0.05), (-4.15 + 0.09 * math.cos(a + 0.5), -0.75 + 0.09 * math.sin(a + 0.5), top + R.uniform(0.04, 0.09))], 0.018, None, r_end=0.004, seg=6, name="root")


def wall_shelves_west():
	"""Shelves on the west wall above the worktable."""
	y0, y1 = -1.3, 1.7
	for k, z in enumerate((1.45, 1.9, 2.35)):
		with tag(K.WOOD, 0.36, grain=(0, 1, 0)):
			L.box((0.27, y1 - y0, 0.035), (X0 + 0.15, (y0 + y1) / 2, z), None, name="shelf")
		y = y0 + 0.05
		while y < y1 - 0.1:
			if R.random() < 0.6:
				jr, jh = R.uniform(0.035, 0.07), R.uniform(0.09, 0.24)
				K.jar((X0 + 0.15 + R.uniform(-0.03, 0.03), y + jr, z + 0.018), jr, jh, R.choice(POTIONS + HERBS), fill=R.uniform(0.3, 0.9), lid=R.choice(("cork", "cloth", None)))
				y += jr * 2 + R.uniform(0.01, 0.04)
			else:
				n = R.randint(2, 5)
				for b in range(n):
					bh, bw = R.uniform(0.15, 0.24), R.uniform(0.03, 0.06)
					with tag(K.CLOTH, R.uniform(0.15, 0.6), grain=(0, 0, 1)):
						L.box((0.17, bw, bh), (X0 + 0.15, y + bw / 2, z + 0.018 + bh / 2), None, round_=0.004, name="book")
					y += bw + 0.004
				y += 0.04


def bench_east():
	"""The east bench: a brick stove top for the still and the aludel (Unity builds them)."""
	x0, x1, y0, y1, top = 3.85, 4.85, -1.5, 2.2, 0.9
	with tag(K.STONE, 0.55, grain=(0, 1, 0)):
		L.box((x1 - x0, y1 - y0, top), ((x0 + x1) / 2, (y0 + y1) / 2, top / 2), None, round_=0.02, name="stove")
	with tag(K.STONE, 0.45, grain=(0, 1, 0)):
		# brick courses on its face
		for k in range(6):
			L.box((0.02, y1 - y0 - 0.04, 0.012), (x0 - 0.005, (y0 + y1) / 2, 0.12 + k * 0.14), None, name="course")
	with tag(K.STONE, 0.05):
		for y in (STATIONS["Distillation"][1], STATIONS["Sublimation"][1]):
			L.box((0.02, 0.3, 0.22), (x0 - 0.008, y, 0.3), None, name="firemouth")
	with tag(K.FLAME, 1.0, flame=True):
		for y in (STATIONS["Distillation"][1], STATIONS["Sublimation"][1]):
			for i in range(4):
				L.sphere(R.uniform(0.02, 0.035), (x0 + 0.01, y + R.uniform(-0.1, 0.1), 0.24), None, sub=1, name="ember")
	shelf_run(3.0, 4.75, Y1 - 0.15, (1.3, 1.75, 2.2))


def floor_things():
	# rugs: under the Table, before the hearth
	with tag(K.CLOTH, 0.4, grain=(1, 0, 0)):
		L.box((2.4, 2.2, 0.015), (TABLE[0], TABLE[1], 0.008), None, name="rug").rotation_euler.z = 0.04
	with tag(K.CLOTH, 0.52, grain=(0, 1, 0)):
		L.box((1.6, 1.0, 0.015), (0.0, HY - 2.0, 0.02), None, name="rug").rotation_euler.z = -0.05
	# a pale cat asleep by the fire
	with tag(K.CLOTH, 0.84, grain=(0, 1, 0)):
		cx, cy = 1.55, HY + 1.55
		L.sphere(0.15, (cx, cy, 0.09), None, scale=(1.0, 1.35, 0.6), sub=3, name="cat")
		L.sphere(0.075, (cx + 0.06, cy - 0.17, 0.11), None, scale=(1.0, 1.0, 0.9), sub=2, name="cathead")
		for sx in (-1, 1):
			L.lathe([(0, 0), (0.025, 0), (0, 0.05)], (cx + 0.06 + sx * 0.04, cy - 0.18, 0.165), None, seg=5, rot=(0.2, sx * 0.3, 0), name="catear")
		L.tube([(cx - 0.1, cy + 0.15, 0.05), (cx - 0.16, cy - 0.02, 0.04), (cx - 0.05, cy - 0.2, 0.04), (cx + 0.08, cy - 0.24, 0.05)], 0.028, None, r_end=0.02, seg=8, name="cattail")
	# baskets and sacks by the door, a broom, a dresser on the south wall
	with tag(K.CLOTH, 0.48, grain=(0, 0, 1)):
		for (bx, by) in ((-4.4, -3.4), (-1.9, -3.55)):
			L.lathe([(0, 0), (0.18, 0), (0.24, 0.22), (0.25, 0.24), (0.22, 0.24), (0, 0.03)], (bx, by, 0.0), None, seg=20, name="basket")
	with tag(K.CLOTH, 0.62, grain=(0, 0, 1)):
		for (sx, sy) in ((-4.55, -2.7), (-4.5, -2.15)):
			L.sphere(0.24, (sx, sy, 0.2), None, scale=(1.0, 0.85, 1.05), sub=3, name="sack")
	with tag(K.WOOD, 0.42):
		L.tube([(-2.5, Y0 + 0.12, 0.06), (-2.62, Y0 + 0.18, 1.55)], 0.016, None, seg=6, name="broomstick")
	with tag(K.CLOTH, 0.5, grain=(0, 0, 1)):
		L.lathe([(0, 0), (0.12, 0.0), (0.06, 0.32), (0.025, 0.36), (0, 0.36)], (-2.5, Y0 + 0.12, 0.0), None, seg=12, name="broomhead")
	with tag(K.WOOD, 0.3, grain=(0, 0, 1)):
		L.box((1.4, 0.5, 1.2), (0.6, Y0 + 0.28, 0.6), None, name="dresser")
	with tag(K.WOOD, 0.45, grain=(1, 0, 0)):
		for k in range(3):
			L.box((1.3, 0.02, 0.3), (0.6, Y0 + 0.54, 0.25 + k * 0.36), None, name="drawer")
	for i in range(6):
		K.jar((0.05 + i * 0.22 + R.uniform(-0.03, 0.03), Y0 + 0.3, 1.2), R.uniform(0.04, 0.07), R.uniform(0.12, 0.26), R.choice(POTIONS), fill=R.uniform(0.4, 0.9), lid=R.choice(("cork", "cloth")))
	# the fermentation crock's low stand, warm by the fire
	fx, fy, _ = STATIONS["Fermentation"]
	with tag(K.WOOD, 0.32, grain=(0, 0, 1)):
		L.cyl(0.24, 0.05, (fx, fy, 0.36), None, seg=16, name="stand")
		for a in range(3):
			ang = a * 2.094
			L.tube([(fx + 0.14 * math.cos(ang), fy + 0.14 * math.sin(ang), 0.36), (fx + 0.22 * math.cos(ang), fy + 0.22 * math.sin(ang), 0.0)], 0.022, None, seg=5, name="standleg")


def hanging():
	"""Herbs drying from the beams, garlic, the lanterns."""
	for y_beam in (-2.3, 2.6):
		z = CEIL - 0.15 - 0.15
		for i in range(18):
			x = X0 + 0.5 + i * 0.52 + R.uniform(-0.1, 0.1)
			if abs(x) < 1.6 or any(abs(x - lx) < 0.3 and abs(y_beam - ly) < 1.5 for lx, ly, _ in LANTERNS):
				continue
			K.herb_bunch((x, y_beam + R.uniform(-0.06, 0.06), z - 0.05), R.uniform(0.3, 0.5), R.choice(HERBS), seed=300 + i + int(y_beam * 10), n=R.randint(7, 11),
				flower=R.choice(FLOWERS) if R.random() < 0.45 else None)
	for lx, ly, lz in LANTERNS:
		K.lantern((lx, ly, lz - 0.1), s=1.1, lit=True, hang=CEIL - 0.05)
	with tag(K.CLOTH, 0.5):
		L.tube([(-1.45, HY + 1.45, HOOD_Z0 - 0.1), (-1.45, HY + 1.45, HOOD_Z0 - 0.9)], 0.01, None, seg=4, name="plait")
	with tag(K.LIVING, 0.5, colour="ece2cf"):
		for k in range(9):
			z = HOOD_Z0 - 0.17 - k * 0.07
			for sx in (-1, 1):
				L.sphere(0.035, (-1.45 + sx * 0.03, HY + 1.45, z), None, scale=(1, 1, 1.1), sub=2, name="garlic")


def markers():
	U.marker("Spawn", SPAWN)
	U.marker("Spawn_target", SPAWN_LOOK)
	U.marker("Light_fire", (0.0, HY, 0.75))
	for i, (lx, ly, lz) in enumerate(LANTERNS):
		U.marker("Light_lantern%d" % i, (lx, ly, lz - 0.25))
	U.marker("Light_candle_desk", (-4.6, 1.55, 1.12))
	for i, (cx, w) in enumerate(WINDOWS):
		U.marker("Light_candle_sill%d" % i, (cx + 0.3, Y1 - 0.05, 1.3))
	U.marker("Light_furnace", (STATIONS["Calcination"][0], STATIONS["Calcination"][1], 0.7))
	U.marker("Light_moon", (0.0, 12.0, 6.5))
	U.marker("Light_moon_target", (-0.5, 1.0, 0.3))
	U.marker("Moon", (-8.0, 150.0, 16.0))
	U.marker("Cauldron", (0.0, HY, 0.5 + 0.44 * 1.35))
	U.marker("Table", (TABLE[0], TABLE[1], 0.0))
	U.marker("Door", (DOOR[0], Y0, 0.0))
	U.marker("Caller", (DOOR[0], Y0 - 1.75, lane_z(DOOR[0], Y0 - 1.75)))
	U.marker("Candle", CANDLE)
	U.marker("Lectern", LECTERN)
	U.marker("Village", (2.0, -45.0, lane_z(2.0, -45.0)))
	for name, p in STATIONS.items():
		U.marker("Station_" + name, p)
	for i, p in enumerate(PLANTS):
		U.marker("Plant_%d" % i, p)


def preview(path):
	L.camera((SPAWN[0], SPAWN[1], 1.6), SPAWN_LOOK, lens=18)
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
windows()
lane()
plant_bench()
worktable_west()
wall_shelves_west()
bench_east()
floor_things()
hanging()
K.finish_tags()
U.apply_modifiers()
U.crookify(amount=1.5, lean_deg=4.0, skip=("snow", "tier", "tsnow", "trunk", "hood", "chimney"))
if PREVIEW:
	preview(PREVIEW)
U.bake()
U.merge()
markers()
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
U.export(OUT)
