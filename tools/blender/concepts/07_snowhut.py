"""Concept 07: snowy hut at night, as a three-colour linocut.

This script renders the flat source image (EEVEE, emission and diffuse tones,
Freestyle key lines, transparent sky). 07_snowhut_post.py then cuts it into
three inks plus paper, carves the sky and snow, and prints it.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/07_snowhut.py -- raw.png 1600 [preview|wb]
	python3 tools/blender/concepts/07_snowhut_post.py raw.png out.png

Tone contract with the post script: very dark = indigo key, mid neutral =
blue-grey, warm = orange, bright = paper, alpha 0 = sky.
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import lib as L

MODE = L.ARGS[2] if len(L.ARGS) > 2 else ""
L.reset()
RR = random.Random(77)

INK = "141a33"       # key block: timber, pines, iron
GREY = "6b7896"      # blue-grey: far forest, footprints
WARM = "e8902f"      # lamplight
HOT = "fffaf2"       # fire core, brew (prints as paper inside the orange)

_m = {}


def E(col, s=1.0):
	k = (col, s)
	if k not in _m:
		_m[k] = L.emit(col, s, name="e" + col)
	return _m[k]


def D(col="ffffff"):
	"""Diffuse surface for snow and smoke: the moon and the lamps decide its ink."""
	k = ("d", col)
	if k not in _m:
		m, nt, out = L._mat("d" + col)
		d = nt.nodes.new("ShaderNodeBsdfDiffuse")
		d.inputs["Color"].default_value = L.lin(col)
		nt.links.new(d.outputs[0], out.inputs["Surface"])
		_m[k] = m
	return _m[k]


K = E(INK)
G = E(GREY)
W = E(WARM)
SNOW = D("ffffff")


# ------------------------------------------------------------------ terrain
def ground_z(x, y):
	z = 0.32 * math.sin(0.21 * x + 0.6) * math.cos(0.16 * y - 0.3) + 0.22 * math.sin(0.37 * x - 0.13 * y)
	z += 0.9 * math.exp(-((x + 8.5) ** 2 / 26 + (y + 4) ** 2 / 14))
	z += 0.7 * math.exp(-((x - 7.5) ** 2 / 20 + (y + 6) ** 2 / 10))
	z += 0.25 * math.exp(-((x - 1) ** 2 / 60 + (y + 13) ** 2 / 8))
	# gentle rise behind the hut toward the forest
	z += max(0.0, y - 6) * 0.12
	# flatten round the hut and the path
	dh = max(abs(x - 0.8) - 3.8, abs(y) - 2.6, 0.0)
	f = min(1.0, dh / 2.5)
	z = z * f * f * (3 - 2 * f)
	# drifts banked against the hut's left and back walls
	z += 0.55 * math.exp(-((x + 2.6) ** 2 / 0.5)) * (1.0 if -1.9 < y < 2.2 else 0.0) * 0.9
	return z


def terrain(x0, x1, y0, y1, nx, ny, mat):
	me = bpy.data.meshes.new("snow")
	bm = bmesh.new()
	vs = []
	for j in range(ny + 1):
		row = []
		for i in range(nx + 1):
			x = x0 + (x1 - x0) * i / nx
			y = y0 + (y1 - y0) * j / ny
			row.append(bm.verts.new((x, y, ground_z(x, y))))
		vs.append(row)
	for j in range(ny):
		for i in range(nx):
			bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
	bm.to_mesh(me)
	bm.free()
	return L._obj("snow", me, mat, smooth=True)


terrain(-40, 40, -30, 60, 160, 180, SNOW)

# far hills and the far forest (blue-grey layer)
for (x, y, sx, sz) in [(-25, 55, 40, 7), (20, 60, 45, 9), (0, 70, 60, 12)]:
	L.sphere(1.0, (x, y, -2), SNOW, scale=(sx, 6, sz), sub=4)


def pine(x, y, h, mat, snow_mat=None, tiers=7, seed=0, width=0.36):
	rr = random.Random(seed)
	z0 = ground_z(x, y) - 0.2
	L.cyl(0.08 * h ** 0.6, h * 0.3, (x, y, z0), mat, seg=8)
	for t in range(tiers):
		f = t / (tiers - 1)
		top = z0 + h * (0.28 + 0.72 * (t + 1.6) / (tiers + 0.6))
		bot = z0 + h * (0.16 + 0.68 * t / tiers)
		r = h * width * (1.0 - 0.82 * f) + 0.15
		n = 14
		me = bpy.data.meshes.new("tier")
		bm = bmesh.new()
		apex = bm.verts.new((0, 0, top - bot))
		ring = []
		for i in range(n * 2):
			a = math.pi * i / n + rr.uniform(-0.08, 0.08)
			rad = r * (1.0 if i % 2 == 0 else 0.68) * rr.uniform(0.85, 1.1)
			droop = -0.18 * r if i % 2 == 0 else 0.05 * r
			ring.append(bm.verts.new((rad * math.cos(a), rad * math.sin(a), droop)))
		for i in range(n * 2):
			bm.faces.new((ring[i], ring[(i + 1) % (n * 2)], apex))
		bm.faces.new(list(reversed(ring)))
		bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
		bm.to_mesh(me)
		bm.free()
		L._obj("tier", me, mat, (x, y, bot))
		if snow_mat is not None and t < tiers - 1:
			# a snow shelf on the upper side of each tier
			me = bpy.data.meshes.new("tsnow")
			bm = bmesh.new()
			ap = bm.verts.new((0, 0, (top - bot) * 0.62 + 0.05))
			rg = []
			for i in range(n):
				a = 2 * math.pi * i / n + rr.uniform(-0.1, 0.1)
				rad = r * rr.uniform(0.55, 0.78)
				rg.append(bm.verts.new((rad * math.cos(a), rad * math.sin(a), (top - bot) * 0.62 * (1 - rad / r) + 0.04 - 0.1 * r)))
			for i in range(n):
				bm.faces.new((rg[i], rg[(i + 1) % n], ap))
			bm.to_mesh(me)
			bm.free()
			L._obj("tsnow", me, snow_mat, (x, y, bot), smooth=True)


# near pines: key block, with snow shelves
for (x, y, h, s) in [(-9.5, 4, 12, 1), (-12.5, 10, 15, 2), (-15.5, 1, 10, 4), (-7, 12, 8, 3),
		(9.0, 5, 10, 5), (13, 11, 14, 6), (15.5, 1, 11, 10), (6.5, 13, 6.5, 7),
		(-3.8, 15, 6, 9), (3.8, 17, 5.5, 8)]:
	pine(x, y, h, K, SNOW, tiers=8, seed=s, width=0.25)
# far forest: blue-grey silhouettes along the ridge
for i in range(70):
	x = -45 + i * 1.3 + RR.uniform(-0.5, 0.5)
	y = 34 + RR.uniform(0, 10)
	h = RR.uniform(4, 8)
	pine(x, y, h, G, None, tiers=4, seed=100 + i, width=0.3)

# ------------------------------------------------------------------ the hut
HX0, HX1, HY0, HY1 = -2.2, 2.2, -1.8, 1.8
LR = 0.15
WALL_H = 2.4
FRONT_OPEN = [(-1.4, -0.25, 0.0, 2.0), (0.55, 1.45, 0.95, 1.75)]   # door, window (x0, x1, z0, z1)
LEFT_OPEN = [(-1.05, -0.2, 1.0, 1.7)]                                 # window (y0, y1, z0, z1)


def spans(a0, a1, opens, z):
	cuts = sorted([(o0, o1) for (o0, o1, z0, z1) in opens if z0 - LR * 0.5 < z < z1 + LR * 0.5])
	out, cur = [], a0
	for o0, o1 in cuts:
		if o0 > cur:
			out.append((cur, o0))
		cur = max(cur, o1)
	if cur < a1:
		out.append((cur, a1))
	return out


n_logs = int(WALL_H / (2 * LR * 0.92))
for k in range(n_logs):
	z = LR + k * 2 * LR * 0.92
	off = LR if k % 2 else 0.0
	for (a, b) in spans(HX0 - 0.35, HX1 + 0.35, FRONT_OPEN, z):
		L.tube([(a, HY0, z + off * 0.0), (b, HY0, z)], LR, K, seg=10, name="log")
	L.tube([(HX0 - 0.35, HY1, z), (HX1 + 0.35, HY1, z)], LR, K, seg=10, name="log")
	zz = z + LR * 0.92
	for (a, b) in spans(HY0 - 0.35, HY1 + 0.35, LEFT_OPEN, zz):
		L.tube([(HX0, a, zz), (HX0, b, zz)], LR, K, seg=10, name="log")
	L.tube([(HX1, HY0 - 0.35, zz), (HX1, HY1 + 0.35, zz)], LR, K, seg=10, name="log")
# carved highlight along the top of each front and left log
for k in range(n_logs):
	z = LR + k * 2 * LR * 0.92
	for (a, b) in spans(HX0 - 0.3, HX1 + 0.3, FRONT_OPEN, z):
		L.tube([(a, HY0 - LR * 0.75, z + LR * 0.55), (b, HY0 - LR * 0.75, z + LR * 0.55)], 0.028, G, seg=6)
	zz = z + LR * 0.92
	for (a, b) in spans(HY0 - 0.3, HY1 + 0.3, LEFT_OPEN, zz):
		L.tube([(HX0 - LR * 0.75, a, zz + LR * 0.55), (HX0 - LR * 0.75, b, zz + LR * 0.55)], 0.028, G, seg=6)
# log ends at the corners catch a little moonlight: blue-grey discs
for k in range(n_logs):
	z = LR + k * 2 * LR * 0.92
	for x in (HX0 - 0.35, HX1 + 0.35):
		L.cyl(LR * 0.8, 0.02, (x - 0.012 * (1 if x < 0 else -1), HY0, z), G, seg=12, rot=(0, math.pi / 2, 0))

# gable (front and back): vertical boards up to the ridge
RIDGE = 5.3
for yy in (HY0 + 0.02, HY1 - 0.02):
	pts = [(HX0 - 0.15, WALL_H), (HX1 + 0.15, WALL_H), (0, RIDGE)]
	me = bpy.data.meshes.new("gable")
	bm = bmesh.new()
	vs = [bm.verts.new((x, yy, z)) for x, z in pts]
	bm.faces.new(vs)
	bm.to_mesh(me)
	bm.free()
	L._obj("gable", me, K)
	for i in range(-6, 7):
		x = i * 0.32
		ztop = RIDGE - abs(x) * (RIDGE - WALL_H) / (HX1 + 0.15)
		L.box((0.055, 0.04, ztop - WALL_H - 0.1), (x + 0.16, yy - 0.03 * (1 if yy < 0 else -1), (ztop + WALL_H) / 2), G, name="board")
L.box((HX1 - HX0 + 0.5, 0.3, 0.2), (0, HY0, WALL_H - 0.02), K, name="plate")
L.box((HX1 - HX0 + 0.5, 0.3, 0.2), (0, HY1, WALL_H - 0.02), K, name="plate")
# a small round vent in the front gable, lamplit
L.cyl(0.22, 0.05, (0, HY0 - 0.02, 3.75), W, seg=24, rot=(math.pi / 2, 0, 0))
L.tube([(-0.22, HY0 - 0.06, 3.75), (0.22, HY0 - 0.06, 3.75)], 0.025, K)
L.tube([(0, HY0 - 0.06, 3.53), (0, HY0 - 0.06, 3.97)], 0.025, K)

# roof: two steep slabs, ridge along Y, deep snow on top
pitch = math.atan2(RIDGE - WALL_H, HX1 + 0.15)
half = (HX1 + 0.85) / math.cos(pitch)
for s in (-1, 1):
	cx = s * (HX1 + 0.85) / 2
	cz = RIDGE - (HX1 + 0.85) / 2 * math.tan(pitch)
	L.box((half, HY1 - HY0 + 1.2, 0.16), (cx, 0, cz + 0.02), K, rot=(0, s * pitch, 0), name="roof")
	sn = L.box((half + 0.1, HY1 - HY0 + 1.3, 0.42), (cx - s * 0.02 * math.sin(pitch) + s * 0.18 * math.sin(pitch), 0, cz + 0.3 * math.cos(pitch)), SNOW, rot=(0, s * pitch, 0), round_=0.16, name="roofsnow")
	# snow overhang lip, drooping a little at the eave
	ex = s * (HX1 + 0.85) * 0.995
	ez = RIDGE - (HX1 + 0.85) * math.tan(pitch)
	L.tube([(ex, HY0 - 0.6 + 0.1 * i, ez + 0.1 - 0.06 * math.sin(i * 0.9) ** 2) for i in range(int((HY1 - HY0 + 1.2) / 0.1) + 1)], 0.16, SNOW, seg=10)
	# icicles
	for i in range(18):
		y = HY0 - 0.5 + (HY1 - HY0 + 1.0) * (i + RR.uniform(0, 0.6)) / 18
		ln = RR.uniform(0.15, 0.6)
		L.cyl(0.04, ln, (ex - s * 0.05, y, ez - ln), SNOW, seg=6, r2=0.0, rot=(math.pi, 0, 0)).location.z = ez - 0.02
# front edge of the snow, a soft roll along both rakes
for s in (-1, 1):
	pts = []
	for i in range(21):
		t = i / 20
		x = s * (HX1 + 0.85) * t
		pts.append((x, HY0 - 0.62, RIDGE + 0.32 - (HX1 + 0.85) * t * math.tan(pitch)))
	L.tube(pts, 0.14, SNOW, seg=10)
# bargeboards under the snow edge
for s in (-1, 1):
	L.tube([(0, HY0 - 0.6, RIDGE + 0.05), (s * (HX1 + 0.85), HY0 - 0.6, RIDGE + 0.05 - (HX1 + 0.85) * math.tan(pitch))], 0.08, K, seg=8)

# stone chimney through the right slope, near the back
CHX, CHY = 1.15, 0.75
CHTOP = 6.5
for k in range(int(CHTOP / 0.32)):
	z = 2.2 + k * 0.32
	if z > CHTOP:
		break
	for j in range(2):
		dx = (j - 0.5) * 0.36 + (0.09 if k % 2 else -0.09)
		L.box((0.34, 0.68, 0.28), (CHX + dx, CHY, z), K, name="stone")
		L.box((0.30, 0.02, 0.22), (CHX + dx, CHY - 0.345, z), G if (k + j) % 3 == 0 else K, name="stoneface")
L.box((0.95, 0.85, 0.12), (CHX, CHY, CHTOP + 0.05), K)
L.box((1.0, 0.9, 0.12), (CHX, CHY, CHTOP + 0.17), SNOW, round_=0.05)
L.cyl(0.18, 0.2, (CHX, CHY, CHTOP + 0.1), E("1d2443"), seg=12)

# smoke: a metaball plume drifting left and up
mb = bpy.data.metaballs.new("smoke")
mb.resolution = 0.12 if MODE != "wb" else 0.3
mb.render_resolution = 0.1
for i in range(18):
	t = i / 17
	x = CHX - 0.1 - 6.5 * t ** 2.2 + 0.35 * math.sin(t * 11)
	z = CHTOP + 0.5 + 6.0 * t ** 0.85
	y = CHY + 1.5 * t
	e = mb.elements.new()
	e.co = (x, y, z)
	e.radius = 0.28 + 0.75 * t + 0.12 * math.sin(i * 1.7)
	e.stiffness = 2.0
smoke = bpy.data.objects.new("smoke", mb)
bpy.context.collection.objects.link(smoke)
smoke.data.materials.append(E("d4dae6"))

# ------------------------------------------------------------------ interior (lamplit, seen through the openings)
INW = E("d9822c")
L.box((HX1 - HX0 - 0.3, 0.05, WALL_H), (0, HY1 - 0.2, WALL_H / 2), INW, name="inback")
L.box((0.05, HY1 - HY0 - 0.3, WALL_H), (HX1 - 0.2, 0, WALL_H / 2), INW, name="inright")
L.box((HX1 - HX0, HY1 - HY0, 0.05), (0, 0, 0.02), E("b8681f"), name="infloor")
L.box((HX1 - HX0, HY1 - HY0, 0.05), (0, 0, WALL_H), K, name="inceil")
# hearth on the back wall, straight through the door
FX = -0.8
L.box((1.3, 0.5, 1.3), (FX, HY1 - 0.45, 0.65), K, name="hearth")
L.box((0.8, 0.52, 0.65), (FX, HY1 - 0.47, 0.42), E("f2a541", 1.0), name="firebox")
for i, dx in enumerate((-0.2, 0.05, 0.25)):
	L.flame((FX + dx, HY1 - 0.78, 0.12), E(WARM, 1.0), E(HOT, 1.0), s=0.75 - 0.1 * (i % 2), seed=i)
L.box((1.5, 0.6, 0.12), (FX, HY1 - 0.45, 1.36), K, name="mantel")
# cauldron on its own little fire in the middle of the room, right in the doorway's view
CY_ = -0.1
for i, dx in enumerate((-0.18, 0.0, 0.18)):
	L.flame((FX + dx, CY_ - 0.05, 0.03), E(WARM, 1.0), E(HOT, 1.0), s=0.55, seed=10 + i)
cz = 0.35
L.lathe([(0, 0), (0.22, 0.02), (0.36, 0.14), (0.4, 0.3), (0.36, 0.46), (0.32, 0.5), (0.37, 0.52), (0.37, 0.56), (0, 0.56)], (FX, CY_, cz), K, seg=32)
L.cyl(0.33, 0.02, (FX, CY_, cz + 0.56), E(HOT, 1.0), seg=32)
L.tube([(FX - 0.35, CY_, cz + 0.55), (FX, CY_, cz + 1.1), (FX + 0.35, CY_, cz + 0.55)], 0.015, K, seg=6)
L.tube([(FX, CY_, cz + 1.1), (FX, CY_, 2.4)], 0.02, K, seg=6)
for k in range(5):
	L.sphere(0.06 + 0.025 * k, (FX + 0.12 * math.sin(k * 1.3) - 0.15, CY_ - 0.2, cz + 0.72 + 0.2 * k), E(HOT), sub=2)
# shelves of jars and hanging bunches on the back wall (seen through the window)
for z in (1.3, 1.75):
	L.box((1.4, 0.25, 0.05), (1.0, HY1 - 0.35, z), K)
	for k in range(5):
		x = 0.45 + 0.27 * k
		hh = RR.uniform(0.18, 0.32)
		L.cyl(RR.uniform(0.06, 0.09), hh, (x, HY1 - 0.35, z + 0.03), K, seg=12)
		L.cyl(0.03, 0.06, (x, HY1 - 0.35, z + 0.03 + hh), K, seg=8)
for k in range(4):
	x = 0.5 + 0.32 * k
	L.tube([(x, -0.2, WALL_H), (x, -0.2, 2.05)], 0.01, K, seg=4)
	L.cyl(0.09, 0.32, (x, -0.2, 1.73), K, seg=8, r2=0.02)
# a table and a stool in the room
L.box((1.0, 0.6, 0.06), (0.2, 0.3, 0.8), K)
L.box((0.06, 0.06, 0.8), (-0.2, 0.1, 0.4), K)
L.box((0.06, 0.06, 0.8), (0.6, 0.5, 0.4), K)
L.sphere(0.12, (0.0, 0.3, 0.92), K, sub=2)
L.cyl(0.06, 0.3, (0.35, 0.25, 0.83), K, seg=10)
# lamp inside: the spill on the snow comes from here
L.point((-0.6, -0.6, 1.3), energy=1400, color="ffa040", radius=0.05)
L.point((-1.4, -0.4, 1.35), energy=500, color="ffa040", radius=0.05)

# door, half open inward, hinged at its left edge
DX0, DX1, DH = FRONT_OPEN[0][0], FRONT_OPEN[0][1], FRONT_OPEN[0][3]
dw = DX1 - DX0
door = L.box((dw, 0.08, DH), (dw / 2, 0, DH / 2), K, name="door")
door.location = (DX0, HY0 + 0.05, 0.0)
door.rotation_euler = (0, 0, math.radians(72))
bpy.context.view_layer.update()
# door frame and lintel
L.box((0.14, 0.34, DH + 0.15), (DX0 - 0.07, HY0, (DH + 0.15) / 2), K)
L.box((0.14, 0.34, DH + 0.15), (DX1 + 0.07, HY0, (DH + 0.15) / 2), K)
L.box((dw + 0.4, 0.36, 0.18), ((DX0 + DX1) / 2, HY0, DH + 0.1), K)
# front window: frame, cross bars, a sill heaped with snow, a pot on it
WX0, WX1, WZ0, WZ1 = FRONT_OPEN[1]
for (a, b) in [((WX0, WZ0), (WX1, WZ0)), ((WX0, WZ1), (WX1, WZ1)), ((WX0, WZ0), (WX0, WZ1)), ((WX1, WZ0), (WX1, WZ1)),
		(((WX0 + WX1) / 2, WZ0), ((WX0 + WX1) / 2, WZ1)), ((WX0, (WZ0 + WZ1) / 2), (WX1, (WZ0 + WZ1) / 2))]:
	L.tube([(a[0], HY0 - 0.12, a[1]), (b[0], HY0 - 0.12, b[1])], 0.045, K, seg=6)
L.box((WX1 - WX0 + 0.3, 0.3, 0.08), ((WX0 + WX1) / 2, HY0 - 0.15, WZ0 - 0.06), K)
L.box((WX1 - WX0 + 0.3, 0.32, 0.12), ((WX0 + WX1) / 2, HY0 - 0.16, WZ0 + 0.02), SNOW, round_=0.05)
# shutters folded back
for x in (WX0 - 0.3, WX1 + 0.3):
	L.box((0.42, 0.06, WZ1 - WZ0 + 0.1), (x, HY0 - 0.2, (WZ0 + WZ1) / 2), K)
	L.box((0.3, 0.02, 0.04), (x, HY0 - 0.235, (WZ0 + WZ1) / 2), G)
# left window
WY0, WY1, LZ0, LZ1 = LEFT_OPEN[0]
for (a, b) in [((WY0, LZ0), (WY1, LZ0)), ((WY0, LZ1), (WY1, LZ1)), ((WY0, LZ0), (WY0, LZ1)), ((WY1, LZ0), (WY1, LZ1)),
		(((WY0 + WY1) / 2, LZ0), ((WY0 + WY1) / 2, LZ1)), ((WY0, (LZ0 + LZ1) / 2), (WY1, (LZ0 + LZ1) / 2))]:
	L.tube([(HX0 - 0.12, a[0], a[1]), (HX0 - 0.12, b[0], b[1])], 0.04, K, seg=6)
L.box((0.32, WY1 - WY0 + 0.3, 0.12), (HX0 - 0.16, (WY0 + WY1) / 2, LZ0 + 0.0), SNOW, round_=0.05)
L.point((HX0 + 0.6, -0.6, 1.4), energy=350, color="ffa040", radius=0.05)
# the spill: lamplight thrown out through the door and windows onto the snow
L.spot(((DX0 + DX1) / 2 + 0.2, HY0 + 0.9, 1.7), ((DX0 + DX1) / 2 - 0.6, HY0 - 3.5, 0.0), energy=8000, color="ff9a30", angle=56, blend=0.2, radius=0.02)
L.spot(((WX0 + WX1) / 2, HY0 + 0.8, 1.45), ((WX0 + WX1) / 2 + 0.3, HY0 - 2.6, 0.0), energy=2200, color="ff9a30", angle=48, blend=0.3, radius=0.02)
L.spot((HX0 + 0.8, (WY0 + WY1) / 2, 1.4), (HX0 - 2.0, (WY0 + WY1) / 2 - 0.6, 0.0), energy=1600, color="ff9a30", angle=45, blend=0.3, radius=0.02)

# herb bundles under the front eave (they catch the door light)
for k in range(5):
	t = (k + 0.5) / 5
	x = -(HX1 + 0.85) * (0.25 + 0.6 * t)
	ztop = RIDGE + 0.05 - abs(x) * math.tan(pitch) - 0.05
	y = HY0 - 0.55
	ln = 0.35 + 0.1 * (k % 2)
	L.tube([(x, y, ztop), (x, y, ztop - 0.25)], 0.01, K, seg=4)
	b = L.cyl(0.13, ln, (x, y, ztop - 0.25 - ln), D("ffd2a0"), seg=10, r2=0.04)
	L.cyl(0.05, 0.06, (x, y, ztop - 0.27), K, seg=8)
	for j in range(5):
		a = 2 * math.pi * j / 5
		L.leaf(0.22, 0.05, (x, y, ztop - 0.3), (0, 1.9, a), D("ffd2a0"))

# lantern on a post by the door
LPX, LPY = 0.15, HY0 - 1.1
L.box((0.12, 0.12, 1.9), (LPX, LPY, 0.95), K)
L.box((0.55, 0.08, 0.08), (LPX - 0.2, LPY, 1.85), K)
L.box((0.26, 0.26, 0.34), (LPX - 0.42, LPY, 1.55), E("ffcf73", 1.0))
L.box((0.32, 0.32, 0.06), (LPX - 0.42, LPY, 1.75), K)
L.box((0.34, 0.34, 0.1), (LPX - 0.42, LPY, 1.82), SNOW, round_=0.04)
L.box((0.16, 0.16, 2.0), (LPX, LPY, 1.95), SNOW, round_=0.0).scale = (1, 1, 0.03)
L.point((LPX - 0.42, LPY - 0.1, 1.5), energy=180, color="ffb050", radius=0.05)

# ------------------------------------------------------------------ lean-to glasshouse on the right
GX0, GX1, GY0, GY1 = HX1 + 0.1, HX1 + 2.9, -1.4, 1.4
GZH, GZL = 2.4, 1.6
FR = E(INK)


def gz(x):
	return GZH + (GZL - GZH) * (x - GX0) / (GX1 - GX0)


# lit interior: the hut wall inside glows from the lamp hanging there
L.box((0.04, GY1 - GY0, GZH), (GX0 + 0.05, 0, GZH / 2), E("e08a35"), name="glowwall")
L.box((GX1 - GX0, 0.04, GZH), ((GX0 + GX1) / 2, GY1 - 0.05, GZH / 2), E("e08a35"), name="glowback")
L.box((0.04, GY1 - GY0, GZL), (GX1 - 0.05, 0.3, GZL / 2), E("d47f30"), name="glowend")
L.box((GX1 - GX0, GY1 - GY0, 0.04), ((GX0 + GX1) / 2, 0, 0.02), E("b8681f"))
L.sphere(0.12, (GX0 + 0.8, -0.1, 1.85), E(HOT), sub=2)
L.tube([(GX0 + 0.8, -0.1, 1.97), (GX0 + 0.8, -0.1, gz(GX0 + 0.8))], 0.01, K, seg=4)
L.point((GX0 + 0.8, -0.3, 1.7), energy=120, color="ffa040", radius=0.05)
# bench and plant silhouettes
L.box((GX1 - GX0 - 0.3, 0.6, 0.06), ((GX0 + GX1) / 2, GY0 + 0.6, 0.75), K)
for x in (GX0 + 0.3, GX1 - 0.3):
	L.box((0.06, 0.06, 0.75), (x, GY0 + 0.4, 0.37), K)
for k, (dx, h, fl) in enumerate([(0.35, 0.6, "spike"), (0.85, 0.85, "ball"), (1.35, 0.5, "spike"), (1.8, 0.7, None)]):
	p = L.pot((GX0 + dx, GY0 + 0.62, 0.78), K, r=0.12, h=0.16)
	L.plant(p, K, K, K if fl else None, height=h, stems=4, leaf_len=0.2, seed=40 + k, spread=0.25, flower=fl or "spike")
# a tall potted bay on the floor and a seed tray
p = L.pot((GX1 - 0.45, GY1 - 0.6, 0.02), K, r=0.2, h=0.3)
L.plant(p, K, K, None, height=1.3, stems=5, leaf_len=0.28, seed=55, spread=0.3)
# frame: posts, rafters, glazing bars
bars = []
for i in range(5):
	x = GX0 + (GX1 - GX0) * i / 4
	bars.append(([(x, GY0, 0), (x, GY0, gz(x))], 0.04))
	bars.append(([(x, GY0, gz(x)), (x, GY1, gz(x))], 0.035))
bars.append(([(GX0, GY0, gz(GX0)), (GX1, GY0, gz(GX1))], 0.05))
bars.append(([(GX0, GY0, 0.95), (GX1, GY0, 0.95)], 0.035))
bars.append(([(GX1, GY0, 0), (GX1, GY1, 0)], 0.04))
bars.append(([(GX1, GY0, GZL), (GX1, GY1, GZL)], 0.04))
for j in range(1, 4):
	y = GY0 + (GY1 - GY0) * j / 4
	bars.append(([(GX1, y, 0), (GX1, y, GZL)], 0.035))
for pts, r in bars:
	L.tube(pts, r, FR, seg=6)
# snow on the glass roof, with two bare panes near the eave
for i in range(4):
	xa = GX0 + (GX1 - GX0) * i / 4
	xb = GX0 + (GX1 - GX0) * (i + 1) / 4
	zm = (gz(xa) + gz(xb)) / 2
	L.box(((xb - xa) * 1.05, GY1 - GY0 + 0.15, 0.2), ((xa + xb) / 2, 0.08 if i != 2 else 0.5, zm + 0.12), SNOW, rot=(0, math.atan2(GZH - GZL, GX1 - GX0), 0), round_=0.08).scale.y = 1.0 if i != 2 else 0.7
L.tube([(GX1 + 0.05, GY0 - 0.08 + 0.15 * i, GZL + 0.08 - 0.05 * (i % 2)) for i in range(20)], 0.1, SNOW, seg=8)
# frost: white feathered patches in the pane corners
FROST = E("ffffff", 1.0)
for i in range(4):
	xa = GX0 + (GX1 - GX0) * i / 4
	xb = GX0 + (GX1 - GX0) * (i + 1) / 4
	for (zb, zt) in [(0.0, 0.95), (0.95, gz(xb))]:
		for corner in (0, 1):
			cx = xa + 0.04 if corner == 0 else xb - 0.04
			sgn = 1 if corner == 0 else -1
			for f in range(7):
				ln = RR.uniform(0.12, 0.45 if zb == 0 else 0.26)
				ang = RR.uniform(0.15, 1.4)
				base = (cx, GY0 - 0.02, zb + 0.04 + RR.uniform(0, 0.06))
				tip = (cx + sgn * ln * math.cos(ang), GY0 - 0.02, base[2] + ln * math.sin(ang))
				L.tube([base, tip], 0.026, FROST, r_end=0.006, seg=4)
				for b in range(3):
					t = (b + 1) / 4
					p = (base[0] + (tip[0] - base[0]) * t, GY0 - 0.02, base[2] + (tip[2] - base[2]) * t)
					L.tube([p, (p[0] + sgn * 0.08, GY0 - 0.02, p[2] + 0.09)], 0.014, FROST, r_end=0.004, seg=4)
		# a drift of snow against the bottom panes
	L.box((xb - xa, 0.25, 0.3), ((xa + xb) / 2, GY0 - 0.12, 0.08), SNOW, round_=0.1)

# ------------------------------------------------------------------ yard: woodpile, block, sled, footprints, things
# woodpile against the left wall, end grain toward us
for row in range(6):
	n = 6 - row // 2
	for k in range(n):
		x = HX0 - 0.35 - k * 0.27 - (0.13 if row % 2 else 0)
		z = 0.14 + row * 0.24
		if x < HX0 - 1.85:
			continue
		L.tube([(x, 0.1, z), (x, 1.6, z)], 0.13, K, seg=10, name="logpile")
		L.cyl(0.115, 0.02, (x, 0.08, z), G if (row + k) % 2 else D("f0f0f0"), seg=14, rot=(math.pi / 2, 0, 0))
		L.cyl(0.05, 0.01, (x, 0.065, z), K, seg=10, rot=(math.pi / 2, 0, 0))
L.box((1.75, 1.6, 0.22), (HX0 - 1.0, 0.85, 1.6), SNOW, round_=0.1)
# chopping block and axe
cbx, cby = HX0 - 1.6, -1.2
L.cyl(0.32, 0.5, (cbx, cby, ground_z(cbx, cby) - 0.05), K, seg=16)
L.cyl(0.34, 0.12, (cbx, cby, ground_z(cbx, cby) + 0.45), SNOW, seg=16)
L.tube([(cbx + 0.05, cby, ground_z(cbx, cby) + 0.5), (cbx + 0.35, cby - 0.25, ground_z(cbx, cby) + 1.2)], 0.035, K, seg=6)
L.box((0.2, 0.05, 0.14), (cbx + 0.05, cby, ground_z(cbx, cby) + 0.5), K)
# sled with two baskets
SX, SY, SA = -2.9, -3.6, math.radians(-25)
ca, sa = math.cos(SA), math.sin(SA)


def sp(u, v, w):
	return (SX + u * ca - v * sa, SY + u * sa + v * ca, ground_z(SX, SY) + w)


for v in (-0.35, 0.35):
	L.tube([sp(-0.9, v, 0.05), sp(0.7, v, 0.05), sp(0.95, v, 0.15), sp(1.05, v, 0.4), sp(0.95, v, 0.5)], 0.03, K, seg=6)
	for u in (-0.7, -0.1, 0.5):
		L.tube([sp(u, v, 0.05), sp(u, v, 0.28)], 0.025, K, seg=6)
for u in [-0.8 + 0.18 * i for i in range(9)]:
	L.box((0.12, 0.85, 0.03), sp(u, 0, 0.3), K, rot=(0, 0, SA))
for (u, r, h) in [(-0.45, 0.28, 0.4), (0.25, 0.24, 0.32)]:
	L.lathe([(0, 0), (r * 0.85, 0), (r, h), (0, h)], sp(u, 0, 0.32), K, seg=20)
	L.lathe([(0, 0), (r * 0.98, 0), (r * 0.7, 0.1), (0, 0.13)], sp(u, 0, 0.32 + h), SNOW, seg=20)
	L.tube([sp(u - r * 0.9, 0, 0.32 + h), sp(u, 0, 0.32 + h + r * 1.1), sp(u + r * 0.9, 0, 0.32 + h)], 0.02, K, seg=6)
L.tube([sp(1.0, 0, 0.45), sp(1.6, 0.4, 0.05), sp(2.1, 0.6, 0.0)], 0.015, K, seg=4)
# footprints: from the bottom left of the frame, past the sled, to the door
path = [(-7.0, -15.0), (-5.6, -11.5), (-3.6, -8.4), (-2.0, -5.6), (-1.0, -3.6), (-0.8, -2.2)]


def path_at(t):
	f = t * (len(path) - 1)
	i = min(int(f), len(path) - 2)
	k = f - i
	a, b = path[i], path[i + 1]
	return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, math.atan2(b[1] - a[1], b[0] - a[0])


PRINT = E("56637f")
nsteps = 34
for i in range(nsteps):
	x, y, ang = path_at(i / (nsteps - 1))
	side = 0.17 if i % 2 else -0.17
	px, py = x - side * math.sin(ang), y + side * math.cos(ang)
	o = L.cyl(0.12, 0.02, (px, py, ground_z(px, py) + 0.015), PRINT, seg=14)
	o.scale = (1.7, 0.85, 1)
	o.rotation_euler = (0, 0, ang)
# a barrel and a bucket by the door, a shovel stuck in the drift
L.lathe([(0, 0), (0.3, 0), (0.36, 0.4), (0.3, 0.8), (0, 0.8)], (0.95, HY0 - 0.7, 0.0), K, seg=20)
L.lathe([(0, 0), (0.33, 0), (0.28, 0.1), (0, 0.16)], (0.95, HY0 - 0.7, 0.8), SNOW, seg=20)
L.lathe([(0, 0), (0.16, 0), (0.2, 0.3), (0, 0.3)], (1.55, HY0 - 0.55, 0.0), K, seg=16)
L.tube([(-2.15, -2.6, ground_z(-2.15, -2.6) - 0.2), (-2.25, -2.55, 1.35)], 0.03, K, seg=6)
L.box((0.32, 0.05, 0.4), (-2.12, -2.6, ground_z(-2.15, -2.6) + 0.05), K, rot=(0.1, 0.0, 0.3))
# a short fence running off to the right, posts capped with snow
for i in range(7):
	x = 5.2 + i * 1.3
	y = -2.5 - i * 0.6
	z0 = ground_z(x, y)
	L.box((0.14, 0.14, 1.2), (x, y, z0 + 0.4), K)
	L.cyl(0.11, 0.12, (x, y, z0 + 1.0), SNOW, seg=10)
	if i < 6:
		x2, y2 = x + 1.3, y - 0.6
		for h in (0.45, 0.85):
			L.tube([(x, y, z0 + h), (x2, y2, ground_z(x2, y2) + h)], 0.035, K, seg=5)
# rocks humped under snow, and a few dead stalks poking out
for (x, y, r) in [(-5.5, -7.5, 0.5), (3.2, -5.5, 0.4), (-8.5, -2, 0.7), (6, -9, 0.6)]:
	L.sphere(r, (x, y, ground_z(x, y) - r * 0.3), SNOW, scale=(1.4, 1, 0.7), sub=3)
	L.sphere(r * 0.9, (x + r * 0.3, y - r * 0.2, ground_z(x, y) - r * 0.5), K, scale=(1.1, 0.9, 0.5), sub=2)
for i in range(14):
	x = RR.uniform(-12, 10)
	y = RR.uniform(-14, -4)
	z0 = ground_z(x, y)
	h = RR.uniform(0.2, 0.5)
	L.tube([(x, y, z0 - 0.05), (x + RR.uniform(-0.1, 0.1), y, z0 + h)], 0.012, K, r_end=0.004, seg=4)

# ------------------------------------------------------------------ lights, camera
# moon from behind the hut, on the right: shadows fall toward us and to the left
L.sun((-0.75, -0.35, -0.62), strength=3.2, color="dfe6ff", angle=0.6)
L.world("6b7896", 0.6)
L.camera((-4.2, -18.0, 1.6), (0.6, 0.0, 5.2), lens=30)
sc = bpy.context.scene
sc.render.film_transparent = True
if MODE == "wb":
	L.engine_workbench()
else:
	L.engine_eevee(samples=8 if MODE == "preview" else 32, transform="Standard")
	sc.eevee.shadow_ray_count = 2
	sc.eevee.shadow_step_count = 8
	L.freestyle(thickness=1.6, color=INK, crease=125, wobble=0.6)
	ls = bpy.context.view_layer.freestyle_settings.linesets[0]
	ls.select_border = False
	sc.render.line_thickness = 1.3
print("OBJECTS", len(bpy.data.objects))
L.render()
