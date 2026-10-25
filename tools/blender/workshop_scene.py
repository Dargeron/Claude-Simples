"""Builds the Workshop concept scene (hearth and cauldron, worktable, potted
herb, shelf of jars, a bottle, hanging herbs, a window) and renders one pass.

  blender -b --factory-startup --python tools/blender/workshop_scene.py -- <pass> <out.png> [width]

Passes:
  diorama   Cycles, physically lit, shallow depth of field (final image)
  toon      EEVEE, three flat tones per material (cel and pixel art start here)
  soft      EEVEE, soft two-tone washes with pigment variation (watercolour)
  lines     EEVEE, white everything with clean Freestyle lines
  wobble    EEVEE, white everything with hand-wobbled, thicker Freestyle lines
  living    EEVEE mask: plants and potions white, everything else black
  warm      EEVEE, white diffuse lit by the fire alone (where firelight falls)
  layout    Workbench, quick check of the composition

The style images are then put together by tools/blender/style_post.py.
EEVEE passes need an X display (run under xvfb-run).
"""
import bpy, bmesh, math, os, random, sys
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ["layout", "/tmp/layout.png"]
PASS = argv[0]
OUT = argv[1]
WIDTH = int(argv[2]) if len(argv) > 2 else 1600
R = random.Random(7)

PALETTE = {
	"wall": "e6d8bc", "frame": "7a5236", "floor": "8c5e3c", "floor2": "7c5234",
	"table": "a87448", "table_dark": "8a5a36", "stone": "a39a8e", "stone2": "938a7e",
	"soot": "3a312b", "iron": "45434a", "brew": "49b49c", "bubble": "9fe6d2",
	"flame": "ff9a30", "flame_in": "ffe27a", "log": "6b4528", "terracotta": "c56b43",
	"soil": "4b3527", "leaf": "6e9a52", "leaf2": "5a8544", "stem": "6b7f45",
	"flower": "a596e2", "amber": "c98f2a", "jgreen": "6f9c5c", "jblue": "5f7fb6",
	"jclear": "cfe0dc", "cork": "bb8c5b", "label": "f3ebd8", "ink": "2b2118",
	"potion": "8a5ad2", "bottle": "b8d4cc", "mortar": "b3aba0", "pestle": "9a9187",
	"board": "c0915e", "blade": "c9ccd0", "handle": "5a3a26", "book": "6e3a2c",
	"page": "f4ebd6", "dried": "9a9150", "string": "c8b48a", "steam": "f4f1ea",
	"sky": "d6e6ef", "basket": "b8925a", "beam": "6e4a30",
}
LIVING = {"leaf", "leaf2", "stem", "flower", "dried", "brew", "bubble", "potion"}
EMISSIVE = {"flame": 6.0, "flame_in": 9.0, "sky": 1.6, "brew": 0.6, "bubble": 0.4}
GLASS = {"amber", "jgreen", "jblue", "jclear", "bottle"}


def lin(hexs):
	c = [int(hexs[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
	return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]


# ------------------------------------------------------------------ geometry
FINE = {"ink"}


def link(o, key, bevel=False):
	coll = bpy.context.collection
	if key in FINE:
		coll = bpy.data.collections.get("fine")
		if coll is None:
			coll = bpy.data.collections.new("fine")
			bpy.context.scene.collection.children.link(coll)
	coll.objects.link(o)
	o["key"] = key
	o["bevel"] = bevel
	return o


def box(name, size, loc, key, rot=(0, 0, 0), bevel=True):
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
	bm.to_mesh(me)
	bm.free()
	o = bpy.data.objects.new(name, me)
	o.location = loc
	o.rotation_euler = rot
	return link(o, key, bevel)


def lathe(name, prof, loc, key, seg=48, sharp=40.0, rot=(0, 0, 0), scale=(1, 1, 1)):
	"""Revolve a profile [(r, z), ...] that starts and ends on the axis."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rings = []
	for r, z in prof:
		if r < 1e-5:
			rings.append([bm.verts.new((0, 0, z))])
		else:
			rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
	for a, b in zip(rings, rings[1:]):
		if len(a) == 1 and len(b) == 1:
			continue
		for i in range(seg):
			j = (i + 1) % seg
			if len(a) == 1:
				bm.faces.new((a[0], b[j], b[i]))
			elif len(b) == 1:
				bm.faces.new((a[i], a[j], b[0]))
			else:
				bm.faces.new((a[i], a[j], b[j], b[i]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	for p in me.polygons:
		p.use_smooth = True
	me.set_sharp_from_angle(angle=math.radians(sharp))
	o = bpy.data.objects.new(name, me)
	o.location = loc
	o.rotation_euler = rot
	o.scale = scale
	return link(o, key)


def tube(name, pts, radius, key, seg=10, r_end=None):
	"""A tube along a polyline, tapering from radius to r_end."""
	r_end = radius if r_end is None else r_end
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	pts = [Vector(p) for p in pts]
	rings = []
	n = len(pts)
	for k, p in enumerate(pts):
		t = (pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized()
		side = t.cross(Vector((0, 0, 1)))
		if side.length < 1e-4:
			side = t.cross(Vector((1, 0, 0)))
		side.normalize()
		up = side.cross(t).normalized()
		r = radius + (r_end - radius) * k / max(1, n - 1)
		rings.append([bm.verts.new(p + (side * math.cos(2 * math.pi * i / seg) + up * math.sin(2 * math.pi * i / seg)) * r) for i in range(seg)])
	for a, b in zip(rings, rings[1:]):
		for i in range(seg):
			j = (i + 1) % seg
			bm.faces.new((a[i], a[j], b[j], b[i]))
	bm.faces.new(list(reversed(rings[0])))
	bm.faces.new(rings[-1])
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	for p in me.polygons:
		p.use_smooth = True
	o = bpy.data.objects.new(name, me)
	return link(o, key)


def leaf(name, length, width, key, loc, rot, curl=0.12):
	"""A pointed leaf along +x with a raised midrib, cupped a little."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	steps = 9
	rows = []
	for s in range(steps + 1):
		t = s / steps
		w = width * math.sin(math.pi * t) ** 0.8 * (1.0 - 0.25 * t)
		x = length * t
		z = curl * length * math.sin(math.pi * t * 0.9) - 0.25 * curl * length * t * t
		rows.append([bm.verts.new((x, -w, z - 0.15 * w)), bm.verts.new((x, 0, z + 0.04 * width)), bm.verts.new((x, w, z - 0.15 * w))])
	for a, b in zip(rows, rows[1:]):
		bm.faces.new((a[0], b[0], b[1], a[1]))
		bm.faces.new((a[1], b[1], b[2], a[2]))
	bm.to_mesh(me)
	bm.free()
	for p in me.polygons:
		p.use_smooth = True
	o = bpy.data.objects.new(name, me)
	o.location = loc
	o.rotation_euler = rot
	return link(o, key)


def ico(name, r, loc, key, sub=2, scale=(1, 1, 1)):
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
	bm.to_mesh(me)
	bm.free()
	for p in me.polygons:
		p.use_smooth = True
	o = bpy.data.objects.new(name, me)
	o.location = loc
	o.scale = scale
	return link(o, key)


def build():
	# room ---------------------------------------------------------------
	y = -4.0
	k = 0
	while y < 3.0:
		box("board%d" % k, (12.0, 0.5, 0.06), (0.4, y + 0.26, -0.03), "floor" if k % 2 else "floor2")
		y += 0.53
		k += 1
	# back wall with a window hole at x 0.0..1.1, z 1.45..2.85
	wy = 3.05
	wall = box("wall", (12.0, 0.1, 5.0), (0.4, wy, 2.5), "wall", bevel=False)
	hole = bpy.data.objects.new("hole", bpy.data.meshes.new("hole"))
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * 1.1, v.co.y * 0.6, v.co.z * 1.4))
	bm.to_mesh(hole.data)
	bm.free()
	hole.location = (0.55, wy, 2.15)
	bpy.context.collection.objects.link(hole)
	hole["key"] = "wall"
	hole.hide_render = True
	hole.hide_viewport = True
	cut = wall.modifiers.new("window", "BOOLEAN")
	cut.operation = "DIFFERENCE"
	cut.object = hole
	box("sill", (1.4, 0.32, 0.08), (0.55, wy - 0.14, 1.41), "frame")
	for i, (sx, sz, x, z) in enumerate([(1.3, 0.1, 0.55, 2.9), (0.1, 1.5, -0.05, 2.15), (0.1, 1.5, 1.15, 2.15), (1.1, 0.05, 0.55, 2.15), (0.05, 1.4, 0.55, 2.15)]):
		box("frame%d" % i, (sx, 0.12, sz), (x, wy - 0.06, z), "frame")
	box("pane", (1.1, 0.02, 1.4), (0.55, wy + 0.02, 2.15), "sky", bevel=False)
	box("skirting", (12.0, 0.06, 0.18), (0.4, wy - 0.07, 0.09), "frame")
	box("beam", (12.0, 0.3, 0.32), (0.4, 1.2, 3.75), "beam")
	# hearth -------------------------------------------------------------
	hx = -2.0
	for side, px in (("l", hx - 1.25), ("r", hx + 1.25)):
		z = 0.0
		for i in range(5):
			h = 0.4 + R.uniform(-0.04, 0.05)
			box("stone_%s%d" % (side, i), (0.55 + R.uniform(-0.04, 0.04), 0.62, h - 0.02), (px + R.uniform(-0.025, 0.025), 2.62, z + h / 2), "stone" if i % 2 else "stone2")
			z += h
	box("lintel", (3.1, 0.7, 0.42), (hx, 2.6, 2.25), "stone2")
	box("mantel", (3.5, 0.8, 0.12), (hx, 2.55, 2.52), "table_dark")
	box("recess", (2.0, 0.1, 2.05), (hx, 2.93, 1.02), "soot", bevel=False)
	box("hearth_floor", (3.3, 1.3, 0.14), (hx, 2.4, 0.07), "stone")
	for i, (a, dz) in enumerate([(0.35, 0.0), (-0.4, 0.0), (0.05, 0.12)]):
		lg = lathe("log%d" % i, [(0, -0.45), (0.09, -0.45), (0.095, 0.45), (0, 0.45)], (hx, 2.45, 0.24 + dz), "log", seg=12, rot=(0, math.pi / 2, a))
	for i, (dx, s) in enumerate([(-0.18, 0.9), (0.02, 1.25), (0.22, 0.85), (-0.05, 0.7)]):
		prof = [(0, 0), (0.12, 0.05), (0.14, 0.15), (0.1, 0.3), (0.04, 0.45), (0, 0.56)]
		lathe("flame%d" % i, prof, (hx + dx, 2.45, 0.28), "flame", seg=16, rot=(R.uniform(-0.15, 0.15), R.uniform(-0.2, 0.2), 0), scale=(s, s * 0.8, s))
		lathe("flamein%d" % i, prof, (hx + dx, 2.4, 0.3), "flame_in", seg=16, rot=(0, R.uniform(-0.15, 0.15), 0), scale=(s * 0.55, s * 0.45, s * 0.6))
	# cauldron on three legs over the fire
	cz = 0.62
	cprof = [(0, 0), (0.3, 0.02), (0.52, 0.14), (0.64, 0.36), (0.66, 0.55), (0.6, 0.76), (0.57, 0.82), (0.63, 0.86), (0.63, 0.9), (0.55, 0.9), (0.53, 0.82), (0.5, 0.7), (0, 0.7)]
	lathe("cauldron", cprof, (hx, 2.3, cz), "iron", seg=64)
	for i in range(3):
		a = 2 * math.pi * i / 3 + 0.4
		tube("leg%d" % i, [(hx + 0.42 * math.cos(a), 2.3 + 0.42 * math.sin(a), cz + 0.12), (hx + 0.55 * math.cos(a), 2.3 + 0.55 * math.sin(a), 0.14)], 0.045, "iron", r_end=0.03)
	lathe("brew", [(0, 0), (0.545, 0), (0.545, 0.03), (0, 0.03)], (hx, 2.3, cz + 0.75), "brew", seg=64)
	for i in range(7):
		a = R.uniform(0, 2 * math.pi)
		rr = R.uniform(0.05, 0.42)
		ico("bubble%d" % i, R.uniform(0.025, 0.06), (hx + rr * math.cos(a), 2.3 + rr * math.sin(a), cz + 0.78), "bubble", sub=2)
	for i in range(3):
		pts = []
		ph = R.uniform(0, 6.28)
		x0 = hx + (i - 1) * 0.22
		for s in range(16):
			t = s / 15
			pts.append((x0 + 0.1 * math.sin(ph + t * 7.0) + 0.12 * t, 2.2 + 0.05 * math.cos(ph + t * 5), cz + 0.82 + t * 0.72))
		tube("steam%d" % i, pts, 0.022, "steam", seg=10, r_end=0.006)
	# worktable ------------------------------------------------------------
	tx, ty, tz = 2.05, 1.05, 1.0
	box("tabletop", (2.9, 1.15, 0.1), (tx, ty, tz - 0.05), "table")
	for i, (dx, dy) in enumerate([(-1.3, -0.45), (1.3, -0.45), (-1.3, 0.45), (1.3, 0.45)]):
		box("tleg%d" % i, (0.11, 0.11, tz - 0.1), (tx + dx, ty + dy, (tz - 0.1) / 2), "table_dark")
	box("apron", (2.7, 0.04, 0.16), (tx, ty - 0.5, tz - 0.18), "table_dark")
	box("stretcher", (2.6, 0.06, 0.06), (tx, ty, 0.25), "table_dark")
	# potted herb (moon sage: opposite leaves, a violet spike)
	px, py = tx - 0.95, ty + 0.15
	lathe("pot", [(0, 0), (0.17, 0), (0.24, 0.3), (0.28, 0.31), (0.28, 0.38), (0.25, 0.38), (0.22, 0.33), (0, 0.33)], (px, py, tz), "terracotta", seg=40)
	lathe("soil", [(0, 0), (0.225, 0), (0.225, 0.02), (0, 0.02)], (px, py, tz + 0.31), "soil", seg=32)
	for si, (lean, h, ph) in enumerate([(0.06, 0.95, 0.0), (-0.24, 0.72, 1.3), (0.3, 0.62, 2.4), (-0.05, 0.5, 3.6), (0.18, 0.78, 4.4)]):
		pts = [(px + lean * (t / 6) ** 1.5 + 0.02 * math.sin(t + ph), py + 0.05 * math.sin(t * 0.7 + ph), tz + 0.32 + h * t / 6) for t in range(7)]
		tube("stem%d" % si, pts, 0.018, "stem", seg=8, r_end=0.01)
		for n in range(1, 6):
			p = Vector(pts[n])
			L = 0.36 * (1.0 - n * 0.11) * (1.0 if si == 0 else 0.85)
			for side in (0, 1):
				yaw = ph + n * math.pi / 2 + side * math.pi
				leaf("leaf%d_%d_%d" % (si, n, side), L, L * 0.32, "leaf" if (n + side) % 2 else "leaf2", p, (0, -0.35 - 0.06 * n, yaw))
		top = Vector(pts[-1])
		for f in range(9):
			ico("fl%d_%d" % (si, f), 0.04 - f * 0.0025, top + Vector((0.004 * math.sin(f * 2.1), 0.004 * math.cos(f * 2.1), 0.035 * f)), "flower", sub=1)
	# mortar and pestle
	mx, my = tx - 0.1, ty - 0.2
	lathe("mortar", [(0, 0), (0.18, 0), (0.22, 0.05), (0.24, 0.2), (0.21, 0.22), (0.18, 0.08), (0, 0.06)], (mx, my, tz), "mortar", seg=40)
	pe = lathe("pestle", [(0, 0), (0.05, 0.01), (0.055, 0.05), (0.035, 0.12), (0.03, 0.4), (0, 0.41)], (mx + 0.05, my, tz + 0.08), "pestle", seg=20, rot=(0.25, 0.55, 0))
	# a stoppered bottle of violet draught
	bx, by = tx + 0.55, ty - 0.25
	bprof = [(0, 0), (0.15, 0), (0.18, 0.06), (0.19, 0.16), (0.16, 0.26), (0.06, 0.33), (0.05, 0.46), (0.06, 0.48), (0, 0.48)]
	lathe("bottle", bprof, (bx, by, tz), "bottle", seg=40)
	lathe("potion", [(0, 0), (0.17, 0), (0.18, 0.14), (0.15, 0.22), (0, 0.22)], (bx, by, tz + 0.015), "potion", seg=40)
	lathe("bcork", [(0, 0), (0.045, 0), (0.05, 0.08), (0, 0.08)], (bx, by, tz + 0.46), "cork", seg=16)
	box("blabel", (0.16, 0.01, 0.1), (bx, by - 0.185, tz + 0.12), "label", bevel=False)
	# cutting board with chopped leaves and a knife
	box("board", (0.62, 0.38, 0.04), (tx + 0.45, ty + 0.25, tz + 0.02), "board")
	for i in range(9):
		leaf("bit%d" % i, R.uniform(0.05, 0.09), 0.02, "leaf", (tx + 0.3 + R.uniform(-0.15, 0.2), ty + 0.25 + R.uniform(-0.12, 0.12), tz + 0.045), (0, 0, R.uniform(0, 6.28)), curl=0.05)
	box("blade", (0.3, 0.06, 0.012), (tx + 0.62, ty + 0.18, tz + 0.05), "blade", rot=(0, 0, 0.3))
	box("khandle", (0.16, 0.035, 0.03), (tx + 0.84, ty + 0.25, tz + 0.055), "handle", rot=(0, 0, 0.3))
	# the old herbal, open
	box("cover", (0.62, 0.44, 0.03), (tx + 1.05, ty + 0.05, tz + 0.015), "book", rot=(0, 0, -0.15))
	for s in (-1, 1):
		pg = box("page%d" % s, (0.29, 0.4, 0.03), (tx + 1.05 + s * 0.145, ty + 0.05 - s * 0.022, tz + 0.045), "page", rot=(0, -s * 0.08, -0.15))
		for li in range(6):
			box("text%d_%d" % (s, li), (0.2 if li % 3 else 0.12, 0.012, 0.004), (tx + 1.05 + s * 0.15, ty + 0.17 - li * 0.045 - s * 0.022, tz + 0.063 + (0.005 if s < 0 else 0.0)), "ink", rot=(0, -s * 0.08, -0.15), bevel=False)
	# shelf of jars ----------------------------------------------------------
	sz = 2.15
	box("shelf", (2.7, 0.38, 0.06), (tx + 0.25, 2.82, sz), "table_dark")
	for i, dx in enumerate((-1.1, 1.1)):
		box("bracket%d" % i, (0.06, 0.3, 0.3), (tx + 0.25 + dx, 2.86, sz - 0.18), "table_dark")
	jars = [
		([(0, 0), (0.15, 0), (0.17, 0.05), (0.17, 0.42), (0.12, 0.46), (0.11, 0.5), (0, 0.5)], "amber", "dried"),
		([(0, 0), (0.12, 0), (0.13, 0.04), (0.13, 0.62), (0.09, 0.66), (0.085, 0.7), (0, 0.7)], "jgreen", "leaf2"),
		([(0, 0), (0.18, 0), (0.21, 0.08), (0.21, 0.28), (0.15, 0.33), (0.13, 0.37), (0, 0.37)], "jblue", "flower"),
		([(0, 0), (0.1, 0), (0.12, 0.05), (0.12, 0.34), (0.06, 0.4), (0.055, 0.47), (0, 0.47)], "jclear", "brew"),
		([(0, 0), (0.16, 0), (0.17, 0.06), (0.17, 0.5), (0.12, 0.55), (0.11, 0.58), (0, 0.58)], "amber", "terracotta"),
	]
	x = tx - 0.85
	for i, (prof, glass, fill) in enumerate(jars):
		r = max(p[0] for p in prof)
		h = prof[-1][1]
		lathe("jar%d" % i, prof, (x, 2.8, sz + 0.03), glass, seg=40)
		lathe("fill%d" % i, [(0, 0), (r * 0.82, 0), (r * 0.82, h * 0.55), (0, h * 0.55)], (x, 2.8, sz + 0.05), fill, seg=24)
		neck = prof[-2][0]
		lathe("cork%d" % i, [(0, 0), (neck * 0.95, 0), (neck * 1.05, 0.08), (0, 0.08)], (x, 2.8, sz + 0.03 + h - 0.02), "cork", seg=20)
		box("label%d" % i, (r * 1.1, 0.01, 0.1), (x, 2.8 - r - 0.006, sz + 0.03 + h * 0.45), "label", bevel=False)
		box("scrawl%d" % i, (r * 0.7, 0.012, 0.012), (x, 2.8 - r - 0.012, sz + 0.03 + h * 0.45), "ink", bevel=False)
		x += r + 0.3
	# herbs drying from the beam -----------------------------------------
	for i, (hxx, drop) in enumerate([(-0.7, 0.75), (-0.15, 0.6), (1.6, 0.7), (2.4, 0.55), (3.1, 0.8)]):
		top = Vector((hxx, 1.2, 3.59))
		bot = top - Vector((0, 0, drop))
		tube("string%d" % i, [top, bot], 0.008, "string", seg=6)
		box("tie%d" % i, (0.07, 0.07, 0.04), bot, "string", bevel=False)
		for j in range(9):
			yaw = 2 * math.pi * j / 9 + R.uniform(-0.2, 0.2)
			leaf("dry%d_%d" % (i, j), R.uniform(0.26, 0.36), 0.05, "dried" if j % 3 else "leaf2", bot, (0, math.pi / 2 - 0.25, yaw), curl=0.06)
	# a basket on the floor
	lathe("basket", [(0, 0), (0.32, 0), (0.4, 0.28), (0.42, 0.3), (0.38, 0.3), (0, 0.06)], (3.55, 0.55, 0.0), "basket", seg=32)
	pts = [(3.55 + 0.38 * math.cos(math.pi * t / 12), 0.55, 0.3 + 0.38 * math.sin(math.pi * t / 12)) for t in range(13)]
	tube("handle_b", pts, 0.02, "basket", seg=8)


# ------------------------------------------------------------------ materials
def nodes_mat(name):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	return m, nt, out


def mat_emit(name, col, strength=1.0):
	m, nt, out = nodes_mat(name)
	e = nt.nodes.new("ShaderNodeEmission")
	e.inputs["Color"].default_value = col
	e.inputs["Strength"].default_value = strength
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def mat_lit(name, key):
	"""Physically based, for the diorama."""
	col = lin(PALETTE[key])
	m, nt, out = nodes_mat(name)
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Base Color"].default_value = col
	b.inputs["Roughness"].default_value = 0.65
	if key in EMISSIVE:
		b.inputs["Emission Color"].default_value = col
		b.inputs["Emission Strength"].default_value = EMISSIVE[key] * (1.6 if key.startswith("flame") else 1.0)
	if key == "iron":
		b.inputs["Metallic"].default_value = 0.7
		b.inputs["Roughness"].default_value = 0.45
	if key in ("blade",):
		b.inputs["Metallic"].default_value = 1.0
		b.inputs["Roughness"].default_value = 0.25
	if key in GLASS:
		b.inputs["Transmission Weight"].default_value = 0.92
		b.inputs["Roughness"].default_value = 0.06
		b.inputs["IOR"].default_value = 1.45
	if key in ("leaf", "leaf2", "flower"):
		b.inputs["Subsurface Weight"].default_value = 0.25
		b.inputs["Subsurface Radius"].default_value = (0.05, 0.08, 0.03)
	if key == "steam":
		b.inputs["Alpha"].default_value = 0.35
	if key == "brew":
		b.inputs["Roughness"].default_value = 0.08
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	return m


def mat_ramp(name, key, stops, interp, noise=0.0):
	"""Diffuse lighting through Shader to RGB, mapped by a ramp and multiplied by
	the base colour: flat cel tones or soft washes."""
	col = lin(PALETTE[key])
	if key in EMISSIVE:
		return mat_emit(name, col, 1.0)
	m, nt, out = nodes_mat(name)
	d = nt.nodes.new("ShaderNodeBsdfDiffuse")
	d.inputs["Color"].default_value = (1, 1, 1, 1)
	s2r = nt.nodes.new("ShaderNodeShaderToRGB")
	nt.links.new(d.outputs[0], s2r.inputs[0])
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.interpolation = interp
	els = ramp.color_ramp.elements
	while len(els) > 1:
		els.remove(els[-1])
	els[0].position, els[0].color = stops[0]
	for pos, c in stops[1:]:
		e = els.new(pos)
		e.color = c
	nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
	mix = nt.nodes.new("ShaderNodeMix")
	mix.data_type = "RGBA"
	mix.blend_type = "MULTIPLY"
	mix.inputs["Factor"].default_value = 1.0
	nt.links.new(ramp.outputs["Color"], mix.inputs[6])
	base = col
	if noise > 0.0:
		nz = nt.nodes.new("ShaderNodeTexNoise")
		nz.inputs["Scale"].default_value = 3.5
		nz.inputs["Detail"].default_value = 6.0
		mr = nt.nodes.new("ShaderNodeMapRange")
		mr.inputs["To Min"].default_value = 1.0 - noise
		mr.inputs["To Max"].default_value = 1.0 + noise * 0.5
		nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
		m2 = nt.nodes.new("ShaderNodeMix")
		m2.data_type = "RGBA"
		m2.blend_type = "MULTIPLY"
		m2.inputs["Factor"].default_value = 1.0
		m2.inputs[6].default_value = base
		nt.links.new(mr.outputs["Result"], m2.inputs[7])
		nt.links.new(m2.outputs[2], mix.inputs[7])
	else:
		mix.inputs[7].default_value = base
	e = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(mix.outputs[2], e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


TOON = [(0.0, (0.5, 0.47, 0.66, 1)), (0.16, (0.78, 0.76, 0.84, 1)), (0.5, (1.0, 1.0, 1.0, 1))]
SOFT = [(0.0, (0.62, 0.62, 0.78, 1)), (0.55, (1.0, 0.99, 0.96, 1))]


def assign(kind):
	cache = {}
	for o in bpy.data.objects:
		if o.type != "MESH":
			continue
		key = o["key"]
		if key not in cache:
			if kind == "lit":
				cache[key] = mat_lit("lit_" + key, key)
			elif kind == "toon":
				cache[key] = mat_ramp("toon_" + key, key, TOON, "CONSTANT")
			elif kind == "soft":
				cache[key] = mat_ramp("soft_" + key, key, SOFT, "LINEAR", noise=0.32)
			elif kind == "white":
				cache[key] = cache.get("_white") or mat_emit("white", (1, 1, 1, 1), 1.0)
				cache["_white"] = cache[key]
			elif kind == "living":
				# mask: plants and potions white, everything else black
				on = key in LIVING
				cache[key] = mat_emit("live_" + key, (1, 1, 1, 1) if on else (0, 0, 0, 1), 1.0)
			elif kind == "warm":
				# plain white diffuse, so the render is the firelight alone
				m = bpy.data.materials.new("warm_" + key)
				m.use_nodes = True
				m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.8, 0.8, 0.8, 1)
				m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 1.0
				cache[key] = mat_emit("warm_" + key, (1, 1, 1, 1), 1.0) if key in EMISSIVE and key.startswith("flame") else m
		o.data.materials.clear()
		o.data.materials.append(cache[key])


# ------------------------------------------------------------------ scene
def look(o, target):
	d = Vector(target) - o.location
	o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()


def setup(kind):
	s = bpy.context.scene
	s.render.resolution_x = WIDTH
	s.render.resolution_y = WIDTH * 10 // 16
	s.render.film_transparent = False
	cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
	s.collection.objects.link(cam)
	cam.location = (0.55, -4.3, 3.35)
	look(cam, (0.5, 2.0, 1.2))
	cam.data.lens = 27
	cam.data.shift_y = 0.07
	s.camera = cam
	world = bpy.data.worlds.new("w")
	s.world = world
	world.use_nodes = True
	bg = world.node_tree.nodes["Background"]
	bg.inputs["Color"].default_value = (0.42, 0.38, 0.34, 1)
	bg.inputs["Strength"].default_value = 0.35
	sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
	s.collection.objects.link(sun)
	sun.location = (-2, -4, 6)
	look(sun, (0.6, 1.8, 0.6))
	sun.data.energy = 3.2
	sun.data.angle = math.radians(6 if kind == "diorama" else 0.3)
	fire = bpy.data.objects.new("fire", bpy.data.lights.new("fire", "POINT"))
	s.collection.objects.link(fire)
	fire.location = (-2.0, 1.95, 0.55)
	fire.data.color = (1.0, 0.55, 0.22)
	fire.data.energy = 260
	fire.data.shadow_soft_size = 0.3
	win = bpy.data.objects.new("win", bpy.data.lights.new("win", "AREA"))
	s.collection.objects.link(win)
	win.location = (0.55, 2.85, 2.15)
	look(win, (0.9, 0.0, 0.6))
	win.data.size = 1.1
	win.data.color = (0.8, 0.88, 1.0)
	win.data.energy = 220
	if kind == "diorama":
		s.render.engine = "CYCLES"
		s.cycles.samples = 96
		s.cycles.use_denoising = True
		s.cycles.device = "CPU"
		s.view_settings.view_transform = "AgX"
		s.view_settings.look = "AgX - High Contrast"
		s.view_settings.exposure = -0.45
		cam.data.dof.use_dof = True
		cam.data.dof.focus_distance = (Vector((0.3, 1.6, 1.1)) - cam.location).length
		cam.data.dof.aperture_fstop = 0.55
		bg.inputs["Strength"].default_value = 0.5
		for o in bpy.data.objects:
			if o.type == "MESH" and o.get("bevel"):
				mod = o.modifiers.new("bevel", "BEVEL")
				mod.width = 0.015
				mod.segments = 2
		assign("lit")
	elif kind == "layout":
		s.render.engine = "BLENDER_WORKBENCH"
		s.display.shading.color_type = "OBJECT"
		for o in bpy.data.objects:
			if o.type == "MESH":
				o.color = lin(PALETTE[o["key"]])
	else:
		s.render.engine = "BLENDER_EEVEE_NEXT"
		s.eevee.taa_render_samples = 16
		s.view_settings.view_transform = "Standard"
		s.view_settings.look = "None"
		if kind in ("toon", "soft"):
			assign(kind)
		elif kind == "living":
			assign("living")
			bg.inputs["Color"].default_value = (0, 0, 0, 1)
		if kind in ("toon", "living") and os.environ.get("NOGLASS"):
			# glass drawn only by the line pass, so the contents show through
			for o in bpy.data.objects:
				if o.type == "MESH" and o.get("key") in GLASS:
					o.hide_render = True
		elif kind == "warm":
			assign("warm")
			sun.data.energy = 0.0
			win.data.energy = 0.0
			fire.data.energy = 420
			bg.inputs["Strength"].default_value = 0.0
		else:
			# lines: everything white, Freestyle draws the edges
			assign("white")
			bg.inputs["Color"].default_value = (1, 1, 1, 1)
			bg.inputs["Strength"].default_value = 1.0
			s.render.use_freestyle = True
			s.render.line_thickness_mode = "RELATIVE"
			fs = bpy.context.view_layer.freestyle_settings
			fs.crease_angle = math.radians(128)
			ls = fs.linesets[0]
			ls.select_by_visibility = True
			ls.select_silhouette = ls.select_border = ls.select_crease = True
			ls.select_external_contour = True
			if bpy.data.collections.get("fine"):
				ls.select_by_collection = True
				ls.collection = bpy.data.collections["fine"]
				ls.collection_negation = "EXCLUSIVE"
			st = ls.linestyle
			st.color = (0, 0, 0)
			st.thickness = 1.6 if kind == "lines" else 2.6
			if kind == "wobble":
				noise = st.geometry_modifiers.new("wobble", "PERLIN_NOISE_1D")
				noise.frequency = 8.0
				noise.amplitude = 2.2
				th = st.thickness_modifiers.new("taper", "ALONG_STROKE")
				th.mapping = "CURVE"
				th.blend = "MULTIPLY"
	s.render.filepath = OUT
	s.render.image_settings.file_format = "PNG"


for o in list(bpy.data.objects):
	bpy.data.objects.remove(o, do_unlink=True)
build()
setup(PASS)
bpy.ops.render.render(write_still=True)
print("RENDERED", PASS, OUT)
