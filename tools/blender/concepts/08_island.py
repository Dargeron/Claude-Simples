"""Concept 08: the herbalist's cottage on a floating island, low-poly.

Seen from outside, three-quarter and from a touch below: a rock island hanging
in a bright sky, roots and a waterfall spilling off its underside into the
clouds; on top a crooked cottage with a round tower, raised herb beds, a
glasshouse, a windmill, and the cauldron steaming under its own little roof.
Everything is faceted and flat-shaded (low segment counts, no smoothing),
lit by one soft sun in EEVEE.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/08_island.py -- out.png 1600 [preview]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix, Euler
import lib as L

PREVIEW = "preview" in L.ARGS
WB = "wb" in L.ARGS
RR = random.Random(11)
L.reset()


def flat(col, rough=0.85, name="flat"):
	return L.lit(col, rough=rough, name=name)


M = {
	"grass": flat("7cc24a", name="grass"),
	"grass2": flat("5fa83e", name="grass2"),
	"grassd": flat("4a8a34", name="grassd"),
	"dirt": flat("9a6a3e", name="dirt"),
	"stone1": flat("e0b884", name="stone1"),
	"stone2": flat("c89a6a", name="stone2"),
	"stone3": flat("a87a58", name="stone3"),
	"stone4": flat("86604a", name="stone4"),
	"stone5": flat("6a4c40", name="stone5"),
	"wall": flat("f2e2c4", name="wall"),
	"wall2": flat("e8cfa8", name="wall2"),
	"timber": flat("7a4a2e", name="timber"),
	"roof": flat("e2582e", name="roof"),
	"roof2": flat("c84426", name="roof2"),
	"wood": flat("a0683c", name="wood"),
	"wooddk": flat("6e4428", name="wooddk"),
	"soil": flat("5a3a26", name="soil"),
	"leaf": flat("3f9a44", name="leaf"),
	"leaf2": flat("2f7a3c", name="leaf2"),
	"leaf3": flat("9ccc4a", name="leaf3"),
	"pine": flat("2a6a48", name="pine"),
	"bark": flat("6a4630", name="bark"),
	"fl_purple": flat("9a6ae0", name="fl_purple"),
	"fl_yellow": flat("ffd23a", name="fl_yellow"),
	"fl_red": flat("ff5a4a", name="fl_red"),
	"fl_white": flat("fff4e0", name="fl_white"),
	"water": L.lit("d8f6f8", rough=0.5, emission=0.35, name="water"),
	"waterb": L.lit("8edaea", rough=0.5, emission=0.25, name="waterb"),
	"water2": flat("6ad0e0", rough=0.3, name="water2"),
	"foam": L.emit("ffffff", 1.25, name="foam"),
	"cloud": L.lit("ffffff", rough=1.0, emission=0.32, name="cloud"),
	"cloud2": L.lit("fff0dc", rough=1.0, emission=0.32, name="cloud2"),
	"window": L.emit("ffcf6a", 2.0, name="window"),
	"glass": L.glass("cff4ee", opacity=0.25, name="glass"),
	"frame": flat("f4f0e6", name="frame"),
	"iron": flat("3a3634", rough=0.6, name="iron"),
	"brew": L.emit("5cffa8", 4.0, name="brew"),
	"steam": L.lit("e4fff0", rough=1.0, emission=0.3, name="steam"),
	"fire": L.emit("ff8a2a", 3.0, name="fire"),
	"sail": flat("fff6e6", name="sail"),
	"root": flat("5a3c2a", name="root"),
	"bird": flat("2e3440", name="bird"),
	"cloak": flat("3a5a8a", name="cloak"),
	"hat": flat("5a3a2e", name="hat"),
	"skin": flat("f0c8a0", name="skin"),
	"hive": flat("f0c050", name="hive"),
}


# ------------------------------------------------------------------ helpers
def mesh_obj(name, verts, faces, mat_list, mat_idx=None):
	me = bpy.data.meshes.new(name)
	me.from_pydata([tuple(v) for v in verts], [], faces)
	me.update()
	o = bpy.data.objects.new(name, me)
	bpy.context.collection.objects.link(o)
	for m in mat_list:
		o.data.materials.append(m)
	if mat_idx is not None:
		for p, i in zip(o.data.polygons, mat_idx):
			p.material_index = i
	return o


def ico(r, loc, mat, scale=(1, 1, 1), sub=1, seed=None, jitter=0.12, name="ico"):
	"""A faceted lump: icosphere with its vertices nudged."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
	rr = random.Random(seed if seed is not None else RR.randint(0, 99999))
	for v in bm.verts:
		v.co *= 1.0 + rr.uniform(-jitter, jitter)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, mat, loc, (0, 0, rr.uniform(0, 6.28)), scale)


def cone(r, h, loc, mat, seg=6, r2=0.0, rot=(0, 0, 0), name="cone"):
	return L.cyl(r, h, loc, mat, seg=seg, r2=r2, rot=rot, name=name)


def prism_roof(w, d, h, loc, mat, rot_z=0.0, over=0.18, name="roof"):
	"""Gable roof: ridge along local X."""
	x, y, z = loc
	hw, hd = w / 2 + over, d / 2 + over
	v = [(-hw, -hd, 0), (hw, -hd, 0), (hw, hd, 0), (-hw, hd, 0), (-hw, 0, h), (hw, 0, h)]
	f = [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
	o = mesh_obj(name, v, f, [mat])
	o.location = loc
	o.rotation_euler = (0, 0, rot_z)
	return o


# ------------------------------------------------------------------ the island
ISL = bpy.data.objects.new("island_root", None)
bpy.context.collection.objects.link(ISL)
TILT = Euler((math.radians(12), math.radians(-8), 0))
ISL.rotation_euler = TILT
ISL.location = (0, 0, 0)
ISLM = Matrix.Translation(ISL.location) @ TILT.to_matrix().to_4x4()
island_objs = []


def W(p):
	"""Island-local point to world."""
	return ISLM @ Vector(p)


N = 15
R0 = 6.2
base_ang = [2 * math.pi * i / N + RR.uniform(-0.12, 0.12) for i in range(N)]
base_r = [R0 * RR.uniform(0.86, 1.1) for i in range(N)]
# rings: (radius factor, z, jitter r, jitter z, material index for the band above-to-this ring)
RINGS = [(0.42, 0.32, 0.08, 0.1), (1.0, 0.0, 0.03, 0.08), (1.05, -0.4, 0.04, 0.12), (0.93, -1.35, 0.08, 0.25),
	(0.76, -2.6, 0.1, 0.3), (0.54, -4.3, 0.12, 0.3), (0.3, -6.2, 0.15, 0.3)]
verts = [(0.2, 0.3, 0.45)]
ring_idx = []
for (rf, z, jr, jz) in RINGS:
	idx = []
	for i in range(N):
		r = base_r[i] * rf * (1 + RR.uniform(-jr, jr))
		a = base_ang[i] + RR.uniform(-0.05, 0.05)
		idx.append(len(verts))
		verts.append((r * math.cos(a), r * math.sin(a), z + RR.uniform(-jz, jz)))
	ring_idx.append(idx)
verts.append((0.6, -0.5, -8.6))
tip = len(verts) - 1
faces, mats = [], []
mat_list = [M["grass"], M["grass2"], M["grassd"], M["stone1"], M["stone2"], M["stone3"], M["stone4"], M["stone5"]]
band_mat = [None, 1, 2, 3, 4, 5, 6]   # band between ring k-1 and k
for i in range(N):
	j = (i + 1) % N
	faces.append((0, ring_idx[0][i], ring_idx[0][j]))
	mats.append(0)
for k in range(1, len(RINGS)):
	A, B = ring_idx[k - 1], ring_idx[k]
	for i in range(N):
		j = (i + 1) % N
		# two triangles per quad, alternating diagonal: faceted look
		if (i + k) % 2:
			faces.append((A[i], B[i], B[j]))
			faces.append((A[i], B[j], A[j]))
		else:
			faces.append((A[i], B[i], A[j]))
			faces.append((A[j], B[i], B[j]))
		m = band_mat[k]
		if k >= 3:
			# strata: shade alternate facets
			mats += [m, m if RR.random() < 0.7 else min(m + 1, 7)]
		else:
			mats += [m, m]
last = ring_idx[-1]
for i in range(N):
	j = (i + 1) % N
	faces.append((last[i], tip, last[j]))
	mats.append(7)
isl = mesh_obj("island", verts, faces, mat_list, mats)
island_objs.append(isl)
TOPZ = 0.0


def ground_z(x, y):
	"""Approximate top surface height (local) at x, y."""
	r = math.hypot(x - 0.2, y - 0.3)
	return 0.42 * max(0.0, 1.0 - r / R0) + 0.03


class onisland:
	def __enter__(self):
		self.before = set(bpy.data.objects)

	def __exit__(self, *a):
		for o in bpy.data.objects:
			if o not in self.before and o.parent is None and o is not ISL:
				island_objs.append(o)


def G(x, y, dz=0.0):
	return (x, y, ground_z(x, y) + dz)


with onisland():
	# grass tufts and little lumps on top for a less bald surface
	for k in range(26):
		a = RR.uniform(0, 2 * math.pi)
		r = RR.uniform(1.0, 5.3)
		x, y = r * math.cos(a), r * math.sin(a)
		ico(RR.uniform(0.18, 0.35), G(x, y, -0.05), RR.choice([M["grass2"], M["grassd"], M["leaf3"]]), scale=(1, 1, 0.6), name="tuft")

	# ---------------------------------------------------------------- cottage
	CX, CY, CR = 0.6, 2.1, math.radians(18)
	cz = ground_z(CX, CY)
	body = L.box((2.8, 2.0, 1.9), (CX, CY, cz + 0.95), M["wall"], rot=(0, 0, CR), name="cottage")
	L.box((2.9, 2.1, 0.25), (CX, CY, cz + 0.12), M["stone3"], rot=(0, 0, CR), name="plinth")
	prism_roof(2.8, 2.0, 1.5, (CX, CY, cz + 1.9), M["roof"], rot_z=CR + 0.04, over=0.25, name="roof")
	c, s = math.cos(CR), math.sin(CR)

	def C(lx, ly, lz):
		return (CX + lx * c - ly * s, CY + lx * s + ly * c, cz + lz)

	# timber beams on the front, windows, door
	for lx in (-1.4, 1.4):
		L.box((0.12, 0.08, 1.9), C(lx, -1.02, 0.95), M["timber"], rot=(0, 0, CR), name="beam")
	L.box((2.9, 0.08, 0.12), C(0, -1.02, 1.85), M["timber"], rot=(0, 0, CR), name="beam")
	L.box((0.6, 0.06, 1.15), C(-0.35, -1.03, 0.6), M["wooddk"], rot=(0, 0, CR), name="door")
	for lx in (0.6,):
		L.box((0.55, 0.06, 0.5), C(lx, -1.03, 1.15), M["window"], rot=(0, 0, CR), name="window")
		L.box((0.7, 0.1, 0.08), C(lx, -1.06, 0.86), M["timber"], rot=(0, 0, CR), name="sill")
		L.box((0.5, 0.18, 0.12), C(lx, -1.12, 0.78), M["wood"], rot=(0, 0, CR), name="flowerbox")
		for f in range(4):
			ico(0.07, C(lx - 0.18 + f * 0.12, -1.13, 0.9), RR.choice([M["fl_red"], M["fl_yellow"], M["fl_purple"]]), name="boxflower")
	L.box((0.06, 0.45, 0.4), C(1.43, 0.2, 1.1), M["window"], rot=(0, 0, CR), name="window_side")
	# chimney with a little smoke
	L.box((0.35, 0.35, 1.1), C(-0.9, 0.35, 2.6), M["stone2"], rot=(0, 0, CR), name="chimney")
	for k in range(4):
		ico(0.18 + 0.08 * k, C(-0.95 - 0.2 * k, 0.4 + 0.1 * k, 3.35 + 0.45 * k), M["steam"], sub=1, name="smoke")
	# round tower at the back corner
	TX, TY = C(1.35, 0.85, 0)[:2]
	tz = ground_z(TX, TY)
	L.cyl(0.85, 3.7, (TX, TY, tz - 0.1), M["wall2"], seg=8, name="tower")
	L.cyl(0.95, 0.15, (TX, TY, tz + 3.55), M["timber"], seg=8, name="towerband")
	cone(1.15, 2.0, (TX, TY, tz + 3.7), M["roof2"], seg=8, name="towerroof")
	cone(0.05, 0.5, (TX, TY, tz + 5.65), M["iron"], seg=4, name="spire")
	for a in (-1.9, -1.1):
		L.box((0.12, 0.3, 0.45), (TX + 0.86 * math.cos(a), TY + 0.86 * math.sin(a), tz + 2.6), M["window"], rot=(0, 0, a), name="towerwin")

	# ---------------------------------------------------------------- herb beds
	bed_cols = [M["fl_purple"], M["fl_yellow"], M["fl_red"], M["fl_white"], None, M["fl_purple"]]
	k = 0
	for row in range(3):
		for col in range(2):
			bx, by = -3.0 + col * 1.9 + row * 0.25, -1.6 + row * 1.05
			bz = ground_z(bx, by)
			rot = math.radians(14)
			L.box((1.6, 0.62, 0.32), (bx, by, bz + 0.12), M["wood"], rot=(0, 0, rot), name="bed")
			L.box((1.5, 0.52, 0.04), (bx, by, bz + 0.29), M["soil"], rot=(0, 0, rot), name="bedsoil")
			for p in range(5):
				lx = -0.6 + p * 0.3
				px, py = bx + lx * math.cos(rot), by + lx * math.sin(rot)
				hgt = RR.uniform(0.25, 0.45)
				if (row + col) % 2:
					cone(0.15, hgt, (px, py, bz + 0.3), M["leaf2"] if p % 2 else M["leaf"], seg=5, name="herb")
				else:
					ico(0.16, (px, py, bz + 0.4), M["leaf3"] if p % 2 else M["leaf"], scale=(1, 1, 0.8), name="herb")
				fc = bed_cols[k % len(bed_cols)]
				if fc is not None and p % 2 == 0:
					ico(0.07, (px, py, bz + 0.33 + hgt), fc, name="bloom")
					ico(0.05, (px + 0.08, py - 0.05, bz + 0.25 + hgt), fc, name="bloom")
			k += 1

	# ---------------------------------------------------------------- glasshouse
	GX, GY, GR = -4.25, -0.35, math.radians(30)
	gz = ground_z(GX, GY)
	L.box((1.9, 1.3, 0.25), (GX, GY, gz + 0.1), M["stone2"], rot=(0, 0, GR), name="gh_base")
	L.box((1.8, 1.2, 1.0), (GX, GY, gz + 0.72), M["glass"], rot=(0, 0, GR), name="gh_glass")
	prism_roof(1.8, 1.2, 0.7, (GX, GY, gz + 1.22), M["glass"], rot_z=GR, over=0.04, name="gh_roof")
	cg, sg = math.cos(GR), math.sin(GR)
	for lx in (-0.9, -0.3, 0.3, 0.9):
		for ly in (-0.6, 0.6):
			L.box((0.05, 0.05, 1.0), (GX + lx * cg - ly * sg, GY + lx * sg + ly * cg, gz + 0.72), M["frame"], rot=(0, 0, GR), name="gh_bar")
		px, py = GX + lx * cg, GY + lx * sg
		L.box((0.05, 1.2, 0.05), (px, py, gz + 1.22), M["frame"], rot=(0, 0, GR), name="gh_bar")
	L.box((1.9, 0.06, 0.06), (GX, GY, gz + 1.92), M["frame"], rot=(0, 0, GR), name="gh_ridge")
	for k in range(5):
		ico(0.2, (GX - 0.6 + k * 0.3, GY - 0.2 + (k % 2) * 0.35, gz + 0.5), RR.choice([M["leaf"], M["leaf3"], M["leaf2"]]), name="gh_plant")
		if k % 2 == 0:
			ico(0.07, (GX - 0.6 + k * 0.3, GY - 0.2 + (k % 2) * 0.35, gz + 0.72), M["fl_red"], name="gh_bloom")

	# ---------------------------------------------------------------- windmill
	MX, MY = 3.7, -0.6
	mz = ground_z(MX, MY)
	L.cyl(0.85, 3.0, (MX, MY, mz - 0.1), M["stone1"], seg=6, r2=0.55, name="mill")
	cone(0.75, 0.9, (MX, MY, mz + 2.85), M["roof"], seg=6, name="millcap")
	L.box((0.4, 0.06, 0.65), (MX - 0.55, MY - 0.6, mz + 0.35), M["wooddk"], rot=(0, 0, -0.85), name="milldoor")
	cam_dir = Vector((-0.6, -0.8, 0)).normalized()
	hub = Vector((MX, MY, mz + 2.75)) + cam_dir * 0.75
	L.cyl(0.14, 0.3, tuple(hub), M["wooddk"], seg=6, rot=(math.pi / 2, 0, math.atan2(cam_dir.y, cam_dir.x) + math.pi / 2), name="hub")
	side = Vector((-cam_dir.y, cam_dir.x, 0))
	for b in range(4):
		a = b * math.pi / 2 + 0.35
		d = side * math.cos(a) + Vector((0, 0, 1)) * math.sin(a)
		# arm and sail cloth, oriented in the sail plane
		o = L.box((2.5, 0.06, 0.08), tuple(hub + d * 1.25 + cam_dir * 0.16), M["wooddk"], name="arm")
		o.rotation_euler = d.to_track_quat("X", "Y").to_euler()
		sail_off = Vector((0, 0, 1)) * math.cos(a) * -0.22 + side * math.sin(a) * 0.22
		o2 = L.box((1.7, 0.04, 0.42), tuple(hub + d * 1.45 + cam_dir * 0.12 + sail_off), M["sail"], name="sail")
		perp = d.cross(cam_dir)
		mtx = Matrix((d, cam_dir, perp)).transposed()
		o.rotation_euler = mtx.to_euler()
		o2.rotation_euler = mtx.to_euler()

	# ---------------------------------------------------------------- the outdoor cauldron
	KX, KY = 0.0, -2.9
	kz = ground_z(KX, KY)
	for dx in (-0.8, 0.8):
		for dy in (-0.6, 0.6):
			L.box((0.1, 0.1, 1.7), (KX + dx, KY + dy, kz + 0.85), M["timber"], name="post")
	prism_roof(1.6, 1.2, 0.7, (KX, KY, kz + 1.7), M["roof2"], rot_z=0.0, over=0.22, name="kroof")
	for k in range(7):
		a = 2 * math.pi * k / 7
		ico(0.15, (KX + 0.5 * math.cos(a), KY + 0.5 * math.sin(a), kz + 0.06), M["stone4"], scale=(1, 1, 0.6), name="hearthstone")
	for k in range(3):
		cone(0.12, 0.35, (KX + 0.12 * math.cos(k * 2.1), KY + 0.12 * math.sin(k * 2.1), kz + 0.05), M["fire"], seg=4, name="fire")
	prof = [(0, 0), (0.25, 0.02), (0.42, 0.15), (0.48, 0.38), (0.44, 0.58), (0.48, 0.64), (0.4, 0.64), (0, 0.55)]
	L.lathe([(r * 1.25, h * 1.15) for r, h in prof], (KX, KY, kz + 0.2), M["iron"], seg=8, name="cauldron")
	L.cyl(0.5, 0.04, (KX, KY, kz + 0.86), M["brew"], seg=8, name="brew")
	for k in range(4):
		ico(0.07, (KX + 0.25 * math.cos(k * 1.9), KY + 0.25 * math.sin(k * 1.9), kz + 0.92), L.emit("d8fff0", 2.5, name="bubble"), name="bubble")
	L.point((KX, KY, kz + 1.1), energy=60, color="6affb0", radius=0.3)
	for k in range(7):
		t = k / 6
		ico(0.18 + 0.22 * t, (KX + 0.15 * math.sin(k * 1.7) + 0.5 * t, KY - 0.2 * t, kz + 1.05 + 1.55 * t ** 0.9), M["steam"], sub=1, name="steam")
	# workbench beside it with jars and bottles
	L.box((1.0, 0.45, 0.07), (KX + 1.25, KY + 0.1, kz + 0.75), M["wood"], name="bench")
	for dx in (-0.42, 0.42):
		L.box((0.07, 0.4, 0.75), (KX + 1.25 + dx, KY + 0.1, kz + 0.37), M["wooddk"], name="benchleg")
	for k, col in enumerate(("ff6a8a", "6ad0ff", "ffd23a", "a07aff")):
		x = KX + 0.9 + k * 0.22
		L.cyl(0.07, 0.2, (x, KY + 0.1, kz + 0.79), L.emit(col, 1.3, name="potion"), seg=5, name="bottle")
		L.cyl(0.03, 0.08, (x, KY + 0.1, kz + 0.99), M["wood"], seg=4, name="cork")
	# the herbalist, stirring
	HX, HY = KX + 0.75, KY - 0.75
	hz = ground_z(HX, HY)
	cone(0.32, 1.0, (HX, HY, hz), M["cloak"], seg=6, r2=0.14, name="cloak")
	ico(0.17, (HX, HY, hz + 1.12), M["skin"], name="head")
	L.cyl(0.38, 0.04, (HX, HY, hz + 1.2), M["hat"], seg=7, name="hatbrim")
	cone(0.18, 0.45, (HX, HY, hz + 1.22), M["hat"], seg=6, r2=0.0, name="hatcone")
	L.tube([(HX - 0.15, HY + 0.1, hz + 0.75), (KX + 0.1, KY - 0.05, kz + 0.8), (KX + 0.05, KY, kz + 0.75)], 0.03, M["wood"], seg=4, name="spoon")

	# ---------------------------------------------------------------- drying racks
	for k, (rx, ry) in enumerate([(2.0, -3.0), (2.4, -1.9)]):
		rz = ground_z(rx, ry)
		for dx in (-0.6, 0.6):
			L.tube([(rx + dx, ry - 0.3, rz), (rx + dx, ry, rz + 1.3), (rx + dx, ry + 0.3, rz)], 0.04, M["wooddk"], seg=4, name="aframe")
		L.tube([(rx - 0.65, ry, rz + 1.28), (rx + 0.65, ry, rz + 1.28)], 0.03, M["wooddk"], seg=4, name="rackbar")
		for b in range(5):
			bx = rx - 0.48 + b * 0.24
			cone(0.09, 0.42, (bx, ry, rz + 0.85), RR.choice([M["leaf3"], M["fl_purple"], M["dirt"], M["leaf"], M["fl_yellow"]]), seg=4, name="bundle")

	# ---------------------------------------------------------------- path of stepping stones
	path = [(-0.35, 0.95), (-0.25, 0.3), (-0.05, -0.35), (0.05, -1.0), (0.1, -1.7), (0.6, -1.4), (1.2, -1.2), (1.9, -1.0), (2.6, -0.8), (-0.8, -0.2), (-1.4, -0.1)]
	for k, (px, py) in enumerate(path):
		L.cyl(0.24, 0.08, G(px, py, -0.04), M["stone1"] if k % 2 else M["stone2"], seg=5, rot=(0, 0, RR.uniform(0, 1)), name="step")

	# ---------------------------------------------------------------- trees, bushes, beehive, fence
	def tree(x, y, s, seed):
		z = ground_z(x, y)
		L.cyl(0.14 * s, 1.2 * s, (x, y, z - 0.05), M["bark"], seg=5, r2=0.09 * s, name="trunk")
		ico(0.75 * s, (x, y, z + 1.6 * s), M["leaf"], sub=1, seed=seed, name="crown")
		ico(0.55 * s, (x + 0.35 * s, y - 0.25 * s, z + 2.1 * s), M["leaf3"], sub=1, seed=seed + 1, name="crown")
		ico(0.5 * s, (x - 0.4 * s, y + 0.1 * s, z + 1.3 * s), M["leaf2"], sub=1, seed=seed + 2, name="crown")

	def pine(x, y, s):
		z = ground_z(x, y)
		L.cyl(0.1 * s, 0.6 * s, (x, y, z - 0.05), M["bark"], seg=5, name="ptrunk")
		for k in range(3):
			cone((0.8 - 0.2 * k) * s, 1.0 * s, (x, y, z + (0.45 + 0.6 * k) * s), M["pine"], seg=6, name="pinecone")

	tree(-1.0, 3.9, 1.3, 1)
	tree(-3.7, 2.3, 1.0, 5)
	tree(4.3, 2.6, 0.9, 9)
	pine(2.9, 4.3, 1.4)
	pine(-2.6, 4.2, 1.0)
	pine(5.0, 0.9, 0.9)
	for k, (x, y) in enumerate([(-1.6, 1.0), (1.9, 0.6), (-4.0, -2.5), (3.4, -2.7), (4.6, -1.8), (-2.2, 2.6)]):
		ico(0.38, G(x, y, 0.1), M["leaf2" if k % 2 else "leaf"], scale=(1, 1, 0.75), name="bush")
		if k % 2 == 0:
			ico(0.08, G(x + 0.15, y - 0.2, 0.4), M["fl_red"], name="berry")
	# beehive
	hx, hy = -2.9, 3.2
	for k in range(4):
		L.cyl(0.32 - 0.05 * k, 0.18, G(hx, hy, 0.18 * k), M["hive"], seg=7, r2=0.3 - 0.05 * k, name="hive")
	# fence posts along the garden's front
	for k in range(11):
		a = math.radians(-160 + k * 9)
		r = 5.0
		fx, fy = r * math.cos(a), r * math.sin(a)
		L.box((0.1, 0.1, 0.55), G(fx, fy, 0.2), M["wood"], rot=(0, 0, a), name="fencepost")
		if k:
			a0 = math.radians(-160 + (k - 1) * 9)
			p0 = Vector(G(5.0 * math.cos(a0), 5.0 * math.sin(a0), 0.38))
			p1 = Vector(G(fx, fy, 0.38))
			L.tube([p0, p1], 0.03, M["wood"], seg=4, name="rail")
	# barrel and crates by the door
	L.cyl(0.25, 0.55, G(-1.2, 1.4), M["wood"], seg=7, name="barrel")
	L.cyl(0.26, 0.05, G(-1.2, 1.4, 0.35), M["iron"], seg=7, name="hoop")
	L.box((0.4, 0.4, 0.35), G(-0.9, 0.85, 0.17), M["wooddk"], rot=(0, 0, 0.3), name="crate")

	# ---------------------------------------------------------------- the stream to the waterfall
	WTH = math.radians(-152)
	edge_r = 6.05
	stream_pts = [(-1.6, 0.4), (-2.4, -0.2), (-3.3, -1.2), (-4.3, -2.0), (edge_r * math.cos(WTH) * 0.99, edge_r * math.sin(WTH) * 0.99)]
	pond = L.cyl(0.8, 0.06, G(-1.4, 0.55, -0.02), M["water2"], seg=7, name="pond")
	sv, sf = [], []
	for k, (x, y) in enumerate(stream_pts):
		if k < len(stream_pts) - 1:
			d = Vector((stream_pts[k + 1][0] - x, stream_pts[k + 1][1] - y, 0)).normalized()
		n = Vector((-d.y, d.x, 0)) * (0.25 + 0.04 * k)
		z = ground_z(x, y) + 0.03 if k < len(stream_pts) - 1 else 0.06
		sv.append((x - n.x, y - n.y, z))
		sv.append((x + n.x, y + n.y, z))
		if k:
			sf.append((2 * k - 2, 2 * k - 1, 2 * k + 1, 2 * k))
	mesh_obj("stream", sv, sf, [M["water2"]])

for o in island_objs:
	o.parent = ISL

# ------------------------------------------------------------------ waterfall (world space, falls straight down)
lip = W((edge_r * math.cos(WTH), edge_r * math.sin(WTH), 0.05))
outw = Vector((math.cos(WTH), math.sin(WTH), 0))
across = Vector((-outw.y, outw.x, 0))
wv, wf, wm = [], [], []
rows = 12
for k in range(rows + 1):
	t = k / rows
	drop = 12.5 * t ** 1.15
	out = 0.2 + 1.2 * math.sqrt(t) + 0.3 * t
	w = 0.22 + 0.75 * t
	c = lip + outw * out - Vector((0, 0, drop))
	for j, f in enumerate((-1, -0.35, 0.35, 1)):
		jit = Vector((RR.uniform(-0.05, 0.05), RR.uniform(-0.05, 0.05), RR.uniform(-0.15, 0.15))) * (0 < k < rows)
		wv.append(tuple(c + across * w * f + outw * (0.18 * (1 - abs(f)) * (0.5 + t)) + jit))
	if k:
		b = (k - 1) * 4
		for j in range(3):
			wf.append((b + j, b + j + 1, b + j + 5))
			wf.append((b + j, b + j + 5, b + j + 4))
			wm += [0 if RR.random() < 0.6 else 1, 0 if RR.random() < 0.6 else 1]
mesh_obj("waterfall", wv, wf, [M["water"], M["waterb"]], wm)
for k in range(4):
	ico(0.22, lip + outw * 0.2 + across * RR.uniform(-0.3, 0.3) + Vector((0, 0, 0.05)), M["foam"], scale=(1, 1, 0.6), name="foam")

# ------------------------------------------------------------------ hanging roots (world space)
for k in range(13):
	a = RR.uniform(0, 2 * math.pi)
	ring = RR.choice([2, 3, 3, 4, 4, 5])
	rf, z = RINGS[ring][0], RINGS[ring][1]
	r = R0 * rf * 0.92
	p = W((r * math.cos(a), r * math.sin(a), z))
	ln = RR.uniform(1.2, 3.2)
	pts = [p]
	for s in range(1, 5):
		pts.append(p + Vector((RR.uniform(-0.2, 0.2), RR.uniform(-0.2, 0.2), -ln * s / 4)))
	L.tube(pts, 0.09, M["root"], r_end=0.02, seg=4, name="root")
	if RR.random() < 0.5:
		q = pts[2]
		L.tube([q, q + Vector((RR.uniform(-0.4, 0.4), RR.uniform(-0.4, 0.4), -0.9))], 0.04, M["root"], r_end=0.01, seg=3, name="rootlet")
# a rope ladder down the front for visitors who come by air
la = math.radians(-112)
top = W((R0 * 0.98 * math.cos(la), R0 * 0.98 * math.sin(la), 0.0))
ta = Vector((-math.sin(la), math.cos(la), 0)) * 0.28
for sgn in (-1, 1):
	L.tube([top + ta * sgn + Vector((0.35 * math.sin(f * 2.2) * f, -0.2 * f, -3.2 * f)) for f in (0, 0.25, 0.5, 0.75, 1.0)], 0.035, M["wood"], seg=4, name="ladderrope")
for k in range(1, 9):
	f = k / 8
	q = top + Vector((0.35 * math.sin(f * 2.2) * f, -0.2 * f, -3.2 * f))
	L.tube([q - ta, q + ta], 0.03, M["wooddk"], seg=4, name="rung")
# a few vines with leaves dangling over the lip
for k in range(6):
	a = math.radians(RR.uniform(-200, -40))
	p = W((R0 * 1.0 * math.cos(a), R0 * 1.0 * math.sin(a), -0.35))
	for s in range(5):
		ico(0.13, p + Vector((0, 0, -0.32 * s)), M["leaf2" if s % 2 else "leaf"], scale=(1, 1, 0.8), name="vine")


# ------------------------------------------------------------------ small floating rocks
def islet(c, r, depth, seed, top=None):
	rr = random.Random(seed)
	n = 7
	verts = []
	angs = [2 * math.pi * i / n + rr.uniform(-0.2, 0.2) for i in range(n)]
	for (rf, z) in ((1.0, 0.0), (0.75, -depth * 0.4), (0.35, -depth * 0.8)):
		for a in angs:
			rad = r * rf * rr.uniform(0.85, 1.1)
			verts.append((c[0] + rad * math.cos(a), c[1] + rad * math.sin(a), c[2] + z + rr.uniform(-0.05, 0.05) * r))
	verts.append((c[0], c[1], c[2] + r * 0.12))
	verts.append((c[0] + rr.uniform(-0.2, 0.2) * r, c[1], c[2] - depth))
	ct, tp = 3 * n, 3 * n + 1
	faces, mats = [], []
	for i in range(n):
		j = (i + 1) % n
		faces.append((ct, i, j)); mats.append(0)
		for k in range(2):
			A, B = k * n, (k + 1) * n
			faces.append((A + i, B + i, B + j)); mats.append(1 + k)
			faces.append((A + i, B + j, A + j)); mats.append(1 + k)
		faces.append((2 * n + i, tp, 2 * n + j)); mats.append(3)
	mesh_obj("islet", verts, faces, [M["grass"], M["stone2"], M["stone3"], M["stone4"]], mats)
	if top == "tree":
		L.cyl(0.08, 0.6, (c[0], c[1], c[2]), M["bark"], seg=4, name="trunk")
		ico(0.45, (c[0], c[1], c[2] + 0.85), M["leaf3"], sub=1, name="crown")
	elif top == "pine":
		for k in range(2):
			cone(0.45 - 0.12 * k, 0.6, (c[0], c[1], c[2] + 0.1 + 0.35 * k), M["pine"], seg=6, name="pinecone")
	elif top == "bush":
		ico(0.35, (c[0] - 0.2, c[1], c[2] + 0.2), M["leaf"], scale=(1, 1, 0.7), name="bush")
		ico(0.08, (c[0] - 0.1, c[1] - 0.25, c[2] + 0.42), M["fl_purple"], name="bloom")
	elif top == "rocks":
		ico(0.25, (c[0], c[1], c[2] + 0.15), M["stone1"], name="rock")


islet((-11.5, 2.0, 4.2), 1.3, 2.4, 1, "tree")
islet((-8.0, -4.5, -6.0), 0.7, 1.4, 2, "bush")
islet((9.8, -2.0, 2.4), 1.0, 2.0, 3, "pine")
islet((7.5, 3.5, -7.5), 0.55, 1.0, 4, "rocks")
islet((-14.0, 9.0, -2.5), 0.9, 1.8, 5, "pine")
islet((13.0, 8.0, 6.5), 0.6, 1.1, 6, None)


# ------------------------------------------------------------------ clouds and birds
def cloud(c, s, seed, mat=None, flat_=0.55):
	rr = random.Random(seed)
	mat = mat or M["cloud"]
	ico(1.2 * s, c, mat, scale=(1.4, 1.1, flat_ + 0.15), sub=1, seed=seed, name="cloud")
	for k in range(rr.randint(4, 7)):
		off = Vector((rr.uniform(-1.8, 1.8) * s, rr.uniform(-1.0, 1.0) * s, rr.uniform(-0.1, 0.6) * s))
		ico(rr.uniform(0.6, 1.1) * s, Vector(c) + off, mat, scale=(1.2, 1, 0.85), sub=1, seed=seed + k + 1, name="cloud")


# a sea of cloud below, where the waterfall vanishes
for k in range(22):
	x = RR.uniform(-26, 22)
	y = RR.uniform(-8, 24)
	cloud((x, y, -13.0 + RR.uniform(-1.0, 0.8)), RR.uniform(1.4, 2.6), 100 + k, M["cloud2"] if k % 3 == 0 else M["cloud"])
cloud((lip.x + outw.x * 1.6, lip.y + outw.y * 1.6, -12.2), 1.3, 300)
# puffy clouds behind and around
cloud((-6.0, 22.0, 7.0), 2.6, 400, M["cloud2"])
cloud((14.0, 26.0, 2.0), 3.0, 410)
cloud((-24.0, 30.0, 10.0), 3.4, 420)
cloud((18.0, 4.0, -4.0), 1.4, 430)
cloud((-17.0, 6.0, -9.0), 1.6, 440)
cloud((6.0, 30.0, 14.0), 2.4, 450, M["cloud2"])
# birds: little faceted chevrons
for k in range(7):
	c = Vector((3.0 + k * 1.2 + RR.uniform(-0.4, 0.4), -9.0 + RR.uniform(-1, 1) + 0.6 * k, 4.4 + RR.uniform(-0.5, 0.7) - 0.35 * k))
	s = RR.uniform(0.38, 0.52)
	flap = RR.uniform(0.1, 0.35)
	v = [c, c + Vector((-s, 0.25 * s, flap)), c + Vector((-s * 0.4, 0.05, 0.02)), c + Vector((s, 0.25 * s, flap)), c + Vector((s * 0.4, 0.05, 0.02))]
	mesh_obj("bird", v, [(0, 1, 2), (0, 4, 3)], [M["bird"]])


# ------------------------------------------------------------------ flat shading everywhere
for o in bpy.data.objects:
	if o.type == "MESH":
		o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
		o.data.update()


# ------------------------------------------------------------------ sky
s = bpy.context.scene
w = bpy.data.worlds.new("sky")
s.world = w
w.use_nodes = True
nt = w.node_tree
bg = nt.nodes["Background"]
tc = nt.nodes.new("ShaderNodeTexCoord")
sep = nt.nodes.new("ShaderNodeSeparateXYZ")
nt.links.new(tc.outputs["Generated"], sep.inputs[0])
ramp = nt.nodes.new("ShaderNodeValToRGB")
els = ramp.color_ramp.elements
els[0].position = 0.0
els[0].color = L.lin("fff2d6")
els[1].position = 1.0
els[1].color = L.lin("2fb4cc")
e = els.new(0.45)
e.color = L.lin("a8e2dc")
mr = nt.nodes.new("ShaderNodeMapRange")
mr.inputs["From Min"].default_value = -0.25
mr.inputs["From Max"].default_value = 0.55
nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0

# soft sun from the left, a touch behind the camera
sun = L.sun((0.75, 0.15, -0.55), strength=4.2, color="fff1d8", angle=4.0)
cam = L.camera((-15.5, -24.5, -1.2), (-0.6, 0.4, -1.6), lens=36)

if WB:
	L.engine_workbench()
	s.display.shading.light = "FLAT"
else:
	L.engine_eevee(samples=16 if PREVIEW else 64, transform="Standard", exposure=0.0)
	ee = s.eevee
	try:
		ee.shadow_ray_count = 2
		ee.shadow_step_count = 8
	except Exception:
		pass
s.view_settings.look = "None"

L.render()
