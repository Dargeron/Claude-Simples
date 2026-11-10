"""The static bodies of the six stations' apparatus, the cauldron's bellows and
the garden kit, for the Unity game to put in place of the boxes and cylinders
it builds in code. What moves or changes colour stays in code (the crucible,
the crock's lid and foam, the receiving flask and its drops, the pestle and
paste, the decoction pot and its hook, the aludel's foot and lid, the
brews); here are only places for them, marked with empties.

	xvfb-run -a blender -b --factory-startup --python tools/blender/unity/apparatus.py -- <out.fbx>

	APPARATUS_PREVIEWS=<dir>   also renders a preview PNG or two of each group into <dir>
	APPARATUS_STATS=<file>     writes the names, triangle counts, sizes and anchors as JSON
	APPARATUS_ONLY=A,B         builds only those groups (a quick look while modelling)

Groups and pieces (a piece is what the game parents as one thing):
	Calcination    Calcination
	Fermentation   Fermentation
	Distillation   Distillation
	Trituration    Trituration, Pendulum, PendulumBob
	Decoction      Decoction
	Sublimation    Sublimation, SubBellows, SubBellowsTop, SubBellowsLeather   (a hand bellows, hinged; optional)
	Bellows        Bellows, BellowsTop, BellowsLeather   (by the great cauldron)
	Garden         Pot, PotSaucer, PotSoil, Can, Bucket, BucketLadle, SeedTwist
	Cauldron       CauldronJug, CauldronWhisk, CauldronSalt, CauldronTray, CauldronGlass   (the setting tools, in the Brew's frame)

Each piece is joined into one object per material kind, named
<Piece>__<Kind> (Ink, Living, Glass, Flame), under an empty named <Piece>;
its anchors are empties <Piece>__Anchor_<What> under the same empty.

Coordinates. Every piece is modelled in its station's own frame, with the
station's origin at the origin, in metres: Blender +Z up and the front (the
side the player works from) toward Blender -Y. Unity's station frame has y up
and its front toward local -z, and the room's export maps Blender (x, y, z) to
Unity (-x, z, -y) (LabSceneBuilder.B). So before export every piece is turned
half round about Z, about its own origin: in the FBX each piece faces Blender
+Y, and in Unity a point modelled at (x, y, z) here lands at (x, z, y) in the
station's frame: x to the player's right, y up, z away from the player. The
code's own coordinates (Calcination's crucible at Unity (0, -0.07, 0)) are
used here with y and z swapped. The bellows belong to the cauldron's Brew
object, which is not turned: its frame is Unity's world frame, whose +z is
toward the room's front, where the player stands.

The print data (unity_export.bake: tone, class, carved-line UVs) is baked per
group before the groups are laid side by side in the file, so the line
coordinates are metres in the station's own frame. The wobble that makes
things hand-made is held still at each group's critical point (where a code
part meets the piece), and glass, round vessels and moving parts are left true.
"""
import bpy, bmesh, json, math, os, random, sys
from mathutils import Vector, Matrix, noise

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "concepts"))
sys.path.insert(0, HERE)
import lib as L
import house_kit as K
from house_kit import tag
import unity_export as U

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = ARGS[0] if ARGS else os.path.join(REPO, "art", "staging", "apparatus", "Apparatus.fbx")
PREVIEWS = os.environ.get("APPARATUS_PREVIEWS")
STATS = os.environ.get("APPARATUS_STATS")
ONLY = [s for s in os.environ.get("APPARATUS_ONLY", "").split(",") if s]

EXPORT_ROT = Matrix.Rotation(math.pi, 4, "Z")   # the half turn: front from Blender -Y to +Y
HERB = ["5f8f3a", "7a9a3c", "4f7f4a", "8aa040"]

# tones (0 black .. 1 paper): dark iron, mid wood, pale clay and linen
IRON, WOODV, CLAY, LINEN, BRASSV = 0.08, 0.38, 0.62, 0.86, 0.66


# ------------------------------------------------------------------ bookkeeping
PIECES = {}     # piece -> {group, anchors {what: Vector in the station frame}}
GROUPS = {}     # group -> {pieces, offset}


class grab:
	"""Collects the mesh objects made inside the block."""

	def __enter__(self):
		self.before = set(bpy.data.objects.keys())
		self.objs = []
		return self

	def __exit__(self, *a):
		self.objs.extend(o for o in bpy.data.objects
			if o.name not in self.before and o.type == "MESH" and not o.name.startswith("cutter"))
		return False


class piece(grab):
	"""Everything made inside belongs to the piece `name` of group `group`."""

	def __init__(self, name, group):
		self.name, self.group = name, group
		PIECES.setdefault(name, dict(group=group, anchors={}))
		g = GROUPS.setdefault(group, dict(pieces=[], offset=Vector()))
		if name not in g["pieces"]:
			g["pieces"].append(name)

	def __exit__(self, *a):
		super().__exit__(*a)
		for o in self.objs:
			o["piece"] = self.name
			o["group"] = self.group
		return False


def anchor(pname, what, loc):
	PIECES[pname]["anchors"][what] = Vector(loc)


def true(objs):
	"""Keep these as made: no wobble (glassware, round vessels, moving parts)."""
	for o in objs:
		o["true"] = True
	return objs


def place(objs, M):
	"""Move objects built in a local frame into place, grain and all."""
	R = M.to_3x3().normalized()
	for o in objs:
		o.matrix_basis = M @ o.matrix_basis      # (matrix_world is stale on objects just made)
		if "grain" in o:
			o["grain"] = tuple((R @ Vector(o["grain"])).normalized())


def frame(origin, xdir, zdir=(0, 0, 1)):
	x = Vector(xdir).normalized()
	z = Vector(zdir)
	z = (z - x * z.dot(x)).normalized()
	y = z.cross(x)
	o = Vector(origin)
	return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0, 0, 0, 1)))


# ------------------------------------------------------------------ shapes
def lathe(prof, loc=(0, 0, 0), seg=20, name="lathe", rot=(0, 0, 0), scale=(1, 1, 1), sharp=40.0):
	return L.lathe(prof, loc, None, seg=seg, rot=rot, scale=scale, name=name, sharp=sharp)


def ring(r, z, w, t, loc=(0, 0, 0), seg=24, name="hoop_cyl"):
	"""A flat band round a vessel: inner radius r, height w, thickness t."""
	return lathe([(r, z - w / 2), (r + t, z - w / 2), (r + t, z + w / 2), (r, z + w / 2), (r, z - w / 2)], loc, seg, name)


def prof_r(prof, z):
	"""The outer radius of a lathe profile at height z (the first crossing, going up the outside)."""
	for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
		if z0 <= z <= z1 and z1 > z0:
			return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
	return max(r for r, _ in prof)


def rounded_rect(x0, x1, y0, y1, r, n=4):
	"""Counter-clockwise outline of a rectangle with rounded corners."""
	pts = []
	for cx, cy, a0 in ((x1 - r, y0 + r, -math.pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, math.pi / 2), (x0 + r, y0 + r, math.pi)):
		for k in range(n + 1):
			a = a0 + (math.pi / 2) * k / n
			pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
	return pts


def tube(pts, r, r_end=None, seg=6, name="tube"):
	return L.tube(pts, r, None, r_end=r_end, seg=seg, name=name)


def bevel_mod(o, w):
	m = o.modifiers.new("chamfer", "BEVEL")
	m.width = w
	m.segments = 1
	m.limit_method = "ANGLE"
	return o


def stone(size, loc, rot=(0, 0, 0), seed=0, chamfer=0.01, jit=0.005, name="stone"):
	"""A chamfered block, its corners knocked about a little."""
	rr = random.Random(seed)
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
	bmesh.ops.bevel(bm, geom=list(bm.edges), offset=chamfer, offset_type="OFFSET", segments=1, profile=0.5, affect="EDGES")
	for v in bm.verts:
		v.co += Vector((rr.uniform(-jit, jit), rr.uniform(-jit, jit), rr.uniform(-jit, jit)))
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, loc, rot)


def lump(r, loc, seed, squash=0.7, name="lump"):
	"""A faceted lump: a coal, an ember, a crumb."""
	rr = random.Random(seed)
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
	for v in bm.verts:
		v.co = Vector((v.co.x * rr.uniform(0.75, 1.25), v.co.y * rr.uniform(0.75, 1.25), v.co.z * squash * rr.uniform(0.8, 1.2)))
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, loc, (rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 6.28)))


def stud(r, loc, name="stud"):
	"""A nail head: an octahedron, too small to need more."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	vs = [bm.verts.new(v) for v in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r), (0, 0, -r))]
	for a, b in ((0, 2), (2, 1), (1, 3), (3, 0)):
		bm.faces.new((vs[a], vs[b], vs[4]))
		bm.faces.new((vs[b], vs[a], vs[5]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, loc)


def bar(p0, p1, w, h, up=(0, 0, 1), name="bar"):
	"""A box from p0 to p1, w wide and h high (h along `up`)."""
	p0, p1 = Vector(p0), Vector(p1)
	d = p1 - p0
	x = d.normalized()
	z = Vector(up)
	z = z - x * z.dot(x)
	if z.length < 1e-6:
		z = Vector((0, 1, 0)) - x * x.y
	z.normalize()
	y = z.cross(x)
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * d.length, v.co.y * w, v.co.z * h))
	bm.to_mesh(me)
	bm.free()
	o = L._obj(name, me, None)
	m = (p0 + p1) / 2
	o.matrix_basis = Matrix(((x.x, y.x, z.x, m.x), (x.y, y.y, z.y, m.y), (x.z, y.z, z.z, m.z), (0, 0, 0, 1)))
	return o


def prism(pts, z0, z1, name="slab", chamfer=0.0):
	o = L.poly_prism(pts, z0, z1, None, name=name)
	if chamfer:
		bevel_mod(o, chamfer)
	return o


def blob_outline(cx, cy, rx, ry, n, seed, jit=0.06, corner=None):
	"""A hand-cut outline: an ellipse (or a rounded rectangle), a little uneven, counter-clockwise."""
	rr = random.Random(seed)
	pts = []
	for i in range(n):
		a = 2 * math.pi * i / n
		c, s = math.cos(a), math.sin(a)
		if corner is not None:
			# superellipse: squarer the bigger `corner`
			e = 2.0 / corner
			c = math.copysign(abs(c) ** e, c)
			s = math.copysign(abs(s) ** e, s)
		k = 1 + rr.uniform(-jit, jit)
		pts.append((cx + rx * c * k, cy + ry * s * k))
	return pts


def drape(a, prof, width=0.17, segs=9, seed=0, name="cloth"):
	"""A cloth laid over an edge: prof is [(radius, z), ...] from its inner edge to the hem,
	in the vertical plane at angle a round the origin; folds deepen as it hangs."""
	rr = random.Random(seed)
	radial = Vector((math.cos(a), math.sin(a), 0))
	tang = Vector((-math.sin(a), math.cos(a), 0))
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rows = []
	n = len(prof)
	for j, (rad, z) in enumerate(prof):
		f = j / (n - 1)
		row = []
		for i in range(segs + 1):
			s = -width / 2 + width * i / segs
			off = (0.010 * math.sin(s * 52 + 1.3) + 0.004 * math.sin(s * 131)) * f * f
			zz = z + (rr.uniform(-0.008, 0.004) if j == n - 1 else 0.0)
			row.append(bm.verts.new(radial * (rad + off) + tang * (s * (1 - 0.06 * f)) + Vector((0, 0, zz))))
		rows.append(row)
	for j in range(n - 1):
		for i in range(segs):
			bm.faces.new((rows[j][i], rows[j + 1][i], rows[j + 1][i + 1], rows[j][i + 1]))
	bm.to_mesh(me)
	bm.free()
	o = L._obj(name, me, None, smooth=True)
	m = o.modifiers.new("thick", "SOLIDIFY")
	m.thickness = 0.004
	return o


def leaflet(length, width, loc, rot, name="leaflet"):
	"""A small pointed leaf along +x, a little cupped: 16 triangles."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rows = []
	for k in range(5):
		t = k / 4
		w = width * math.sin(math.pi * t) ** 0.7 * (1 - 0.3 * t)
		z = 0.1 * length * math.sin(math.pi * t)
		rows.append([bm.verts.new((length * t, -w, z - 0.2 * w)), bm.verts.new((length * t, 0, z)), bm.verts.new((length * t, w, z - 0.2 * w))])
	for a, b in zip(rows, rows[1:]):
		bm.faces.new((a[0], b[0], b[1], a[1]))
		bm.faces.new((a[1], b[1], b[2], a[2]))
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, loc, rot, smooth=True)     # one-sided, face up: it lies on a board


def sprig(base, yaw, length, colour, seed, leaves=5, lift=0.0):
	"""A cut sprig lying on a board: a stem and pairs of small leaves."""
	rr = random.Random(seed)
	b = Vector(base)
	d = Vector((math.cos(yaw), math.sin(yaw), 0))
	side = Vector((-d.y, d.x, 0))
	bend = rr.uniform(-0.15, 0.15)
	pts = [b + d * (length * t) + side * (bend * length * t * t) + Vector((0, 0, lift * math.sin(math.pi * t))) for t in (0, 0.35, 0.7, 1.0)]
	with tag(K.LIVING, 0.5, colour=colour):
		tube(pts, 0.0028, 0.0016, seg=4, name="stem")
		for k in range(leaves):
			t = 0.2 + 0.8 * k / max(1, leaves - 1)
			p = b + d * (length * t) + side * (bend * length * t * t)
			ln = 0.028 * (1.1 - 0.4 * t) * rr.uniform(0.85, 1.15)
			for sgn in (1, -1):
				leaflet(ln, ln * 0.38, p + Vector((0, 0, 0.002)), (rr.uniform(-0.1, 0.1), rr.uniform(-0.05, 0.12), yaw + sgn * rr.uniform(0.7, 1.1)))
		if leaves:
			leaflet(0.022, 0.009, pts[-1] + Vector((0, 0, 0.002)), (0, 0.05, yaw))


# ------------------------------------------------------------------ bellows (the big pair and the hand pair)
def pear_outline(Lb, W, w0, tongue=None, n=9):
	"""A bellows board in its frame, counter-clockwise: the narrow end at x = 0, the
	wide end at x = Lb; tongue = (length, width) adds the handle."""
	lo = []
	for i in range(n + 1):
		t = 0.7 * i / n
		hw = w0 / 2 + (W / 2 - w0 / 2) * math.sin(min(1.0, t / 0.7) * math.pi / 2) ** 0.8
		lo.append((t * Lb, -hw))
	cap = []
	m = 12
	for j in range(1, m):
		ph = math.pi * j / m
		cap.append((0.7 * Lb + 0.3 * Lb * math.sin(ph), -W / 2 * math.cos(ph)))
	if tongue:
		tl, tw = tongue
		xr = 0.7 * Lb + 0.3 * Lb * math.sqrt(max(0.0, 1 - (tw / W) ** 2)) - 0.002
		r = tw / 2
		out = []
		done = False
		for (x, y) in cap:
			if abs(y) < tw / 2:
				if not done:
					out += [(xr, -tw / 2), (Lb + tl - r, -tw / 2)]
					for k in range(1, 6):
						a = -math.pi / 2 + math.pi * k / 6
						out.append((Lb + tl - r + r * math.cos(a), r * math.sin(a)))
					out += [(Lb + tl - r, tw / 2), (xr, tw / 2)]
					done = True
				continue
			out.append((x, y))
		cap = out
	hi = [(x, -y) for (x, y) in reversed(lo)]
	return lo + cap + hi


def _normals2d(pts):
	ns = []
	n = len(pts)
	for i in range(n):
		ax, ay = pts[i - 1]
		bx, by = pts[(i + 1) % n]
		tx, ty = bx - ax, by - ay
		ln = math.hypot(tx, ty) or 1.0
		ns.append((ty / ln, -tx / ln))      # outward for a counter-clockwise outline
	return ns


def bellows(Lb, W, w0, t, theta, noz_len, noz_r, tongue, block_len, nails=0.0, boss=False, feet=0.0, wood=WOODV, seed=0):
	"""A pair of bellows in its own frame: the hinge line along +y through (0, 0, t),
	the boards toward +x, the nozzle toward -x. The top board is open by `theta`.
	Returns (base, top, leather) object lists and a dict of points in the frame."""
	rr = random.Random(seed)
	outline = pear_outline(Lb, W, w0, tongue)
	plain = pear_outline(Lb, W, w0, None)
	base, top, leather = [], [], []
	# the bottom board, its head block, nozzle and feet
	with grab() as g:
		with tag(K.WOOD, wood, grain=(1, 0, 0)):
			prism(outline, 0.0, t, name="board", chamfer=min(0.004, t * 0.2))
		with tag(K.WOOD, wood - 0.1, grain=(0, 1, 0)):
			stone((block_len, w0 * 1.25, 2 * t + 0.014), (-block_len / 2 + 0.004, 0, t), seed=seed, chamfer=0.004, jit=0.001, name="headblock")
		with tag(K.BRASS, BRASSV - 0.12):
			tube([(-block_len + 0.002, 0, t), (-block_len - noz_len * 0.5, 0, t), (-block_len - noz_len, 0, t)], noz_r, noz_r * 0.45, seg=10, name="nozzle")
			ring(noz_r * 0.9, 0.0, noz_r * 0.9, noz_r * 0.35, loc=(-block_len - 0.004, 0, t), seg=10, name="collar").rotation_euler = (0, math.pi / 2, 0)
		if feet:
			with tag(K.WOOD, wood - 0.12, grain=(0, 1, 0)):
				for sy in (-1, 1):
					stone((0.05, 0.035, feet), (0.7 * Lb, sy * W * 0.28, -feet / 2), seed=seed + sy, chamfer=0.004, jit=0.002, name="foot")
		if nails:
			with tag(K.BRASS, BRASSV + 0.06):
				for (x, y), (nx, ny) in _every(plain, nails):
					stud(t * 0.22, (x + nx * 0.001, y + ny * 0.001, t * 0.55), name="nail")
	base += g.objs
	# the top board, made flat (z from 0 to t) and turned up about the hinge
	with grab() as g:
		with tag(K.WOOD, wood + 0.04, grain=(1, 0, 0)):
			prism(outline, 0.0, t, name="board", chamfer=min(0.004, t * 0.2))
		if nails:
			with tag(K.BRASS, BRASSV + 0.06):
				for (x, y), (nx, ny) in _every(plain, nails):
					stud(t * 0.22, (x + nx * 0.001, y + ny * 0.001, t * 0.45), name="nail")
		if boss:
			with tag(K.BRASS, BRASSV + 0.04):
				lathe([(0, 0), (0.034, 0), (0.03, 0.006), (0.016, 0.012), (0, 0.013)], (0.56 * Lb, 0, t), seg=16, name="boss_cyl")
				for k in range(8):
					a = k * math.pi / 4 + 0.2
					stud(0.004, (0.56 * Lb + 0.042 * math.cos(a), 0.042 * math.sin(a), t + 0.002), name="nail")
		with tag(K.IRON, IRON + 0.04, grain=(1, 0, 0)):
			bar((-0.01, 0, t + 0.002), (0.17 * Lb + 0.04, 0, t + 0.002), 0.026 * (W / 0.3) + 0.008, 0.004, name="strap")
			for x in (0.04 * Lb + 0.015, 0.17 * Lb + 0.025):
				stud(0.0045, (x, 0, t + 0.005), name="rivet")
	for o in g.objs:
		o.matrix_basis = Matrix.Translation((0, 0, t)) @ Matrix.Rotation(-theta, 4, "Y") @ o.matrix_basis
		if "grain" in o:
			o["grain"] = tuple(Matrix.Rotation(-theta, 3, "Y") @ Vector(o["grain"]))
	top += g.objs
	# the leather between, pleated, bulging a little
	inset = [(x - nx * 0.006, y - ny * 0.006) for (x, y), (nx, ny) in zip(plain, _normals2d(plain))]
	nrm = _normals2d(inset)
	me = bpy.data.meshes.new("leather")
	bm = bmesh.new()
	pleat = (0.0, 1.0, 0.25, 1.0, 0.0)
	K_ = len(pleat) - 1
	grid = []
	for (x, y), (nx, ny) in zip(inset, nrm):
		col = []
		h = max(0.0, x) * math.sin(theta)
		bulge = min(0.016 * (W / 0.3), 0.45 * h)
		for k in range(K_ + 1):
			f = k / K_
			px = x * (1 - f) + x * math.cos(theta) * f
			pz = t + h * f
			col.append(bm.verts.new((px + nx * bulge * pleat[k], y + ny * bulge * pleat[k], pz)))
		grid.append(col)
	n = len(grid)
	for i in range(n):
		a, b = grid[i], grid[(i + 1) % n]
		for k in range(K_):
			bm.faces.new((a[k], b[k], b[k + 1], a[k + 1]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	with grab() as g:
		with tag(K.CLOTH, 0.3, grain=(1, 0, 0)):
			L._obj("leather_cyl", me, None, smooth=True)
	leather += g.objs
	pts = dict(hinge=Vector((0, 0, t)), nozzle=Vector((-block_len - noz_len, 0, t)), axis=Vector((0, 1, 0)),
		handle=Vector((Lb + (tongue[0] if tongue else 0), 0, t)))
	return base, top, leather, pts


def _every(pts, step):
	"""Points spaced about `step` apart along a closed outline, with their outward normals."""
	ns = _normals2d(pts)
	out = []
	acc = step * 0.5
	n = len(pts)
	for i in range(n):
		ax, ay = pts[i]
		bx, by = pts[(i + 1) % n]
		seg = math.hypot(bx - ax, by - ay)
		if ax < 0.012 and bx < 0.012:
			continue        # not across the narrow end, where the head block is
		while acc <= seg:
			f = acc / seg
			out.append(((ax + (bx - ax) * f, ay + (by - ay) * f), ns[i]))
			acc += step
		acc -= seg
	return out


def tongs(length=0.62):
	"""Crucible tongs in their frame: the handle ends at x = 0, the jaws at x = length,
	the two arms spread in the xy plane."""
	s = length / 0.62
	objs = []
	with grab() as g:
		with tag(K.IRON, IRON):
			for sg in (1, -1):
				pts = [(0.0, 0.026 * sg), (0.16 * s, 0.024 * sg), (0.33 * s, 0.016 * sg), (0.48 * s, 0.005 * sg), (0.5 * s, 0.0),
					(0.53 * s, -0.024 * sg), (0.565 * s, -0.036 * sg), (0.6 * s, -0.026 * sg), (0.62 * s, -0.008 * sg)]
				tube([(x, y, 0.004 * sg) for x, y in pts], 0.0065, seg=5, name="tongarm")
				c = Vector((-0.012, 0.026 * sg, 0.004 * sg))
				tube([c + Vector((0.012 * math.cos(a), 0.012 * math.sin(a), 0)) for a in [math.pi * k / 4 for k in range(9)]], 0.004, seg=4, name="tongcurl")
			L.cyl(0.009, 0.022, (0.5 * s, 0, -0.011), None, seg=8, name="rivet")
	objs += g.objs
	return objs


# ------------------------------------------------------------------ 1. Calcination
def calcination():
	G = "Calcination"
	F = -0.62           # the floor, below the station's origin (lab_room: STATIONS z 0.62)
	with piece(G, G):
		with tag(K.STONE, 0.5, grain=(1, 0.2, 0)):
			stone((0.36, 0.6, 0.08), (-0.13, 0.03, F + 0.04), seed=1, chamfer=0.014, jit=0.008, name="plinth")
			stone((0.32, 0.54, 0.072), (0.2, 0.0, F + 0.036), rot=(0, 0, 0.07), seed=2, chamfer=0.014, jit=0.008, name="plinth")
		# the furnace: a daubed clay drum, a fire-pot in its mouth
		with tag(K.PLASTER, 0.64, grain=(0, 0, 1)):
			prof = [(0, -0.545), (0.228, -0.545), (0.247, -0.515), (0.258, -0.45), (0.257, -0.34), (0.244, -0.21), (0.222, -0.11), (0.204, -0.062),
				(0.209, -0.052), (0.226, -0.04), (0.229, -0.025), (0.217, -0.013), (0.17, -0.011), (0.135, -0.024), (0.128, -0.07), (0.124, -0.115), (0, -0.115)]
			body = lathe(prof, seg=26, name="kiln_lathe")
			L.cut(body, (0.15, 0.2, 0.135), (0, -0.26, -0.452))
		# the ash door: a dark hole under a lintel, coals glowing in it
		with tag(K.STONE, 0.03):
			L.box((0.146, 0.06, 0.13), (0, -0.19, -0.452), None, name="dark")
		with tag(K.STONE, 0.52, grain=(1, 0, 0)):
			stone((0.28, 0.075, 0.062), (0, -0.24, -0.352), rot=(0.05, 0, 0.02), seed=5, name="lintel")
			for sx in (-1, 1):
				for k, z in enumerate((-0.49, -0.42)):
					stone((0.056, 0.06, 0.066), (sx * 0.102, -0.243 + 0.006 * k, z), rot=(0, 0, sx * 0.4), seed=6 + k + sx, name="jamb")
		with tag(K.IRON, IRON, grain=(0, 0, 1)):
			for z, w in ((-0.27, 0.034), (-0.15, 0.03)):
				ring(prof_r(prof, z) - 0.003, z, w, 0.009, seg=26)
		# a spy-hole on the right, stopped with a clay bung
		with tag(K.PLASTER, 0.5):
			tube([(0.2, -0.08, -0.2), (0.262, -0.1, -0.205)], 0.024, 0.021, seg=8, name="bung")
		# the tuyere where the bellows blow, on the left
		with tag(K.PLASTER, 0.58):
			tube([(-0.2, 0, -0.47), (-0.33, 0, -0.5)], 0.034, 0.036, seg=10, name="tuyere")
		with tag(K.STONE, 0.03):
			tube([(-0.329, 0, -0.4998), (-0.334, 0, -0.501)], 0.024, seg=10, name="dark")
		# the coal bed round the crucible
		with tag(K.STONE, 0.05):
			lathe([(0, -0.115), (0.127, -0.115), (0.127, -0.098), (0, -0.098)], seg=20, name="ash_cyl")
		rr = random.Random(3)
		with tag(K.FLAME, 1.0, flame=True):
			for i in range(12):
				a = i * 2 * math.pi / 12 + rr.uniform(-0.2, 0.2)
				r = rr.uniform(0.072, 0.108)
				lump(rr.uniform(0.016, 0.024), (r * math.cos(a), r * math.sin(a), -0.087), seed=40 + i, name="ember")
			for i in range(6):
				lump(rr.uniform(0.014, 0.02), (rr.uniform(-0.05, 0.05), rr.uniform(-0.24, -0.205), -0.512), seed=60 + i, name="ember")
		with tag(K.STONE, 0.06):
			for i in range(7):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0.07, 0.11)
				lump(rr.uniform(0.016, 0.022), (r * math.cos(a), r * math.sin(a), -0.08), seed=80 + i, name="coal")
			for i in range(6):
				lump(rr.uniform(0.018, 0.028), (0.27 + rr.uniform(-0.05, 0.05), 0.17 + rr.uniform(-0.06, 0.06), F + 0.085), seed=100 + i, name="coal")
		# the hand bellows, nozzle in the tuyere, handles on the floor
		base, top, lea, p = bellows(0.27, 0.135, 0.045, 0.016, math.radians(9), 0.1, 0.011, (0.075, 0.032), 0.035, seed=7)
		tip = Vector((-0.318, 0, -0.4975))
		alpha = math.radians(13)
		xdir = Vector((-math.cos(alpha), 0.06, -math.sin(alpha)))
		M = frame(tip, xdir) @ Matrix.Translation(-p["nozzle"])
		place(base + top + lea, M)
		# the tongs, jaws hooked on the rim, leaning to the floor at the front right
		T = Vector((0.142, -0.16, -0.012))
		D = Vector((0.17, -0.22, -0.6)).normalized()
		length = 0.665
		H = T + D * length
		outward = Vector((T.x, T.y, 0)).normalized()
		objs = tongs(length)
		place(objs, frame(H, T - H, outward))
	anchor(G, "Crucible", (0, 0, -0.07))
	anchor(G, "CruciblePulled", (0.05, -0.05, 0.16))
	return dict(wob=(0.011, (0, 0, -0.07)),
		views=[("view", (0, 0, 0.06), 0.8, 0.5, 48), ("3q", (0, 0, -0.25), 1.55, 0.9, 40)],
		floor=F)


# ------------------------------------------------------------------ 2. Fermentation
def fermentation():
	G = "Fermentation"
	F = -0.42
	with piece(G, G):
		# a three-legged oak stand; the crock stands on its top at the origin
		with tag(K.WOOD, 0.42, grain=(1, 0.3, 0)):
			prism(blob_outline(0, 0, 0.232, 0.226, 18, seed=4, jit=0.025), -0.048, 0.0, name="standtop", chamfer=0.006)
		legs = []
		for k, a in enumerate((math.radians(90), math.radians(215), math.radians(325))):
			legs.append(a)
			with tag(K.WOOD, 0.3):
				tube([(0.13 * math.cos(a), 0.13 * math.sin(a), -0.04), (0.17 * math.cos(a + 0.03), 0.17 * math.sin(a + 0.03), -0.23), (0.215 * math.cos(a), 0.215 * math.sin(a), F)],
					0.024, 0.02, seg=7, name="standleg")
		def leg_at(a, z):
			f = (-0.04 - z) / (-0.04 - F)
			r = 0.13 + (0.215 - 0.13) * f
			return Vector((r * math.cos(a), r * math.sin(a), z))
		with tag(K.WOOD, 0.34):
			for i in range(3):
				tube([leg_at(legs[i], -0.3), leg_at(legs[(i + 1) % 3], -0.3)], 0.011, seg=6, name="rung")
		# the crock: pale stoneware below, a dark glaze above, a mouth for the code's foam and lid
		with grab() as g:
			with tag(K.STONE, 0.62, grain=(0, 0, 1)):
				lathe([(0, 0), (0.094, 0), (0.104, 0.01), (0.126, 0.05), (0.139, 0.1), (0.141, 0.135), (0, 0.135)], seg=28, name="crock_pot")
			with tag(K.STONE, 0.24, grain=(0, 0, 1)):
				lathe([(0, 0.135), (0.141, 0.135), (0.137, 0.165), (0.126, 0.2), (0.113, 0.226), (0.112, 0.236), (0.124, 0.241), (0.13, 0.249),
					(0.127, 0.257), (0.118, 0.26), (0.109, 0.255), (0.106, 0.24), (0.102, 0.229), (0, 0.229)], seg=28, name="crock_pot")
				rr = random.Random(8)
				for i in range(7):
					a = rr.uniform(0, 6.28)
					ln = rr.uniform(1.6, 3.2)
					L.sphere(0.0065, (0.1405 * math.cos(a), 0.1405 * math.sin(a), 0.135 - 0.0065 * ln * 0.6), None, scale=(1, 1, ln), sub=1, name="drip")
				for a in (math.radians(-28), math.radians(152)):
					c, s = math.cos(a), math.sin(a)
					pts = [(0.124, 0.205), (0.142, 0.212), (0.157, 0.198), (0.158, 0.178), (0.147, 0.163), (0.137, 0.158)]
					tube([(r * c, r * s, z) for r, z in pts], 0.008, seg=6, name="lug")
			with tag(K.FLOOR, 0.1, grain=(1, 0, 0)):
				lathe([(0, 0.229), (0.103, 0.229), (0.103, 0.232), (0, 0.232)], seg=20, name="must")
		true(g.objs)
		# a wooden ladle hung from the right lug, its bowl on the stand
		a = math.radians(-28)
		c, s = math.cos(a), math.sin(a)
		with tag(K.WOOD, 0.5, grain=(0, 0, 1)):
			bowl_c = Vector((0.19 * c, 0.19 * s, 0.0))
			lathe([(0, 0), (0.02, 0.001), (0.032, 0.01), (0.037, 0.025), (0.034, 0.027), (0.029, 0.013), (0.018, 0.007), (0, 0.006)], bowl_c, seg=14, name="ladle_bowl")
			tube([bowl_c + Vector((-0.03 * c, -0.03 * s, 0.022)), Vector((0.163 * c, 0.163 * s, 0.12)), Vector((0.163 * c, 0.163 * s, 0.205)),
				Vector((0.152 * c, 0.152 * s, 0.222)), Vector((0.142 * c, 0.142 * s, 0.214))], 0.0075, 0.006, seg=6, name="ladle_handle")
		# a linen cloth thrown over the left of the stand
		with tag(K.CLOTH, LINEN, grain=(0, 0, 1)):
			drape(math.radians(186), [(0.155, 0.004), (0.2, 0.005), (0.228, 0.0), (0.24, -0.03), (0.244, -0.08), (0.242, -0.13), (0.236, -0.18)],
				width=0.18, segs=9, seed=3)
		# a small cask on the floor at the left, a cup on its head
		cx, cy = -0.44, 0.08
		with tag(K.WOOD, 0.42, grain=(0, 0, 1)):
			lathe([(0, 0), (0.1, 0), (0.112, 0.04), (0.122, 0.11), (0.124, 0.15), (0.122, 0.19), (0.112, 0.26), (0.1, 0.3), (0.094, 0.3), (0.094, 0.288), (0, 0.288)],
				(cx, cy, F), seg=16, name="cask", sharp=10.0)
		with tag(K.IRON, IRON):
			for z, r in ((0.028, 0.104), (0.078, 0.117), (0.222, 0.117), (0.272, 0.104)):
				ring(r, z, 0.02, 0.006, loc=(cx, cy, F), seg=16)
		with tag(K.WOOD, 0.3):
			tube([(cx + 0.06, cy - 0.095, F + 0.07), (cx + 0.075, cy - 0.15, F + 0.068)], 0.011, 0.009, seg=6, name="spigot")
			L.box((0.008, 0.012, 0.03), (cx + 0.076, cy - 0.145, F + 0.084), None, name="spigotkey")
			tube([(cx + 0.104, cy + 0.054, F + 0.15), (cx + 0.118, cy + 0.06, F + 0.15)], 0.012, seg=6, name="bung")
		with tag(K.WOOD, 0.5, grain=(0, 0, 1)):
			lathe([(0, 0), (0.026, 0), (0.033, 0.05), (0.03, 0.05), (0.023, 0.004), (0, 0.004)], (cx + 0.02, cy - 0.01, F + 0.288), seg=12, name="cup_bowl")
	anchor(G, "Lid", (0, 0, 0.26))
	anchor(G, "Foam", (0, 0, 0.255))
	return dict(wob=(0.009, (0, 0, 0)),
		views=[("view", (0, 0, 0.2), 0.95, 0.7, 48), ("3q", (-0.1, 0, -0.05), 1.5, 0.75, 40)],
		floor=F)


# ------------------------------------------------------------------ 3. Distillation
def distillation():
	G = "Distillation"
	B = -0.02           # the stove bench's top, below the station's origin (lab_room: top 0.9, STATIONS z 0.92)
	with piece(G, G):
		# a little brick furnace, its door to the front
		rr = random.Random(11)
		ch = 0.036
		with tag(K.STONE, 0.04, grain=(0, 0, 1)):
			lathe([(0, B), (0.114, B), (0.114, B + 3 * ch), (0, B + 3 * ch)], seg=16, name="core_cyl")
		for c in range(3):
			n = 11
			for i in range(n):
				a = (i + 0.5 * (c == 2)) * 2 * math.pi / n - math.pi / 2     # the door's two courses line up
				if c < 2 and i == 0:
					continue                                              # the door
				r = 0.131
				ln = 2 * math.pi * r / n - 0.005
				with tag(K.STONE, rr.uniform(0.42, 0.6)):
					stone((ln, 0.036, ch - 0.004), (r * math.cos(a), r * math.sin(a), B + ch * (c + 0.5)), rot=(0, 0, a + math.pi / 2 + rr.uniform(-0.04, 0.04)),
						seed=200 + c * 20 + i, chamfer=0.004, jit=0.0015, name="brick")
		with tag(K.IRON, IRON, grain=(1, 0, 0)):
			bar((-0.075, -0.128, B + 2 * ch + 0.004), (0.075, -0.128, B + 2 * ch + 0.004), 0.03, 0.008, name="lintel")
		with tag(K.FLAME, 1.0, flame=True):
			for i in range(6):
				lump(rr.uniform(0.011, 0.016), (rr.uniform(-0.028, 0.028), rr.uniform(-0.132, -0.116), B + 0.011), seed=300 + i, name="ember")
		with tag(K.PLASTER, 0.6, grain=(0, 0, 1)):
			lathe([(0.106, 0.088), (0.154, 0.088), (0.157, 0.099), (0.149, 0.109), (0.113, 0.111), (0.106, 0.1), (0.106, 0.088)], seg=24, name="collar_lathe")
		# the cucurbit, its liquor, the alembic head and its long beak: glass, kept true
		with grab() as g:
			with tag(K.GLASS, 0.9, glass=True):
				lathe([(0, 0.02), (0.06, 0.024), (0.092, 0.05), (0.104, 0.09), (0.103, 0.135), (0.094, 0.17), (0.072, 0.2), (0.047, 0.222), (0.039, 0.236),
					(0.038, 0.268), (0.042, 0.272), (0.04, 0.276), (0, 0.276)], seg=24, name="flask_cucurbit")
				lathe([(0, 0.262), (0.048, 0.258), (0.06, 0.266), (0.063, 0.281), (0.057, 0.291), (0.058, 0.314), (0.048, 0.338), (0.03, 0.356),
					(0.013, 0.363), (0.012, 0.373), (0.016, 0.377), (0, 0.379)], seg=20, name="flask_head")
				tube([(0.054, 0, 0.282), (0.2, 0, 0.232), (0.328, 0, 0.187), (0.351, 0, 0.177), (0.36, 0, 0.168)], 0.0115, 0.0045, seg=8, name="beak")
			with tag(K.LIVING, 0.6, colour="6e8f3c", contents=True):
				lathe([(0, 0.026), (0.056, 0.03), (0.085, 0.055), (0.096, 0.09), (0.095, 0.15), (0, 0.15)], seg=20, name="fill")
		true(g.objs)
		with tag(K.PLASTER, 0.68, grain=(0, 0, 1)):
			lathe([(0.039, 0.254), (0.053, 0.254), (0.057, 0.263), (0.05, 0.272), (0.039, 0.27), (0.039, 0.254)], seg=16, name="lute_cyl")
		# the earthenware dish under the drip, where the flask is set
		with grab() as g:
			with tag(K.STONE, 0.5, grain=(0, 0, 1)):
				lathe([(0, B), (0.05, B), (0.07, -0.006), (0.077, 0.011), (0.071, 0.014), (0.059, 0.004), (0, 0.001)], (0.36, 0, 0), seg=18, name="dish_bowl")
		true(g.objs)
		# a poker leaning on the furnace and a little charcoal
		with tag(K.IRON, IRON):
			tube([(-0.215, -0.07, B + 0.004), (-0.158, 0.0, 0.215)], 0.0055, seg=5, name="poker")
			tube([(-0.158 + 0.014 * math.cos(a), 0.0, 0.215 + 0.014 + 0.014 * math.sin(a)) for a in [math.pi * k / 4 - math.pi / 2 for k in range(9)]], 0.004, seg=4, name="pokerring")
		with tag(K.STONE, 0.06):
			for i in range(6):
				lump(rr.uniform(0.014, 0.022), (-0.2 + rr.uniform(-0.04, 0.04), 0.1 + rr.uniform(-0.04, 0.04), B + 0.012), seed=320 + i, name="coal")
	anchor(G, "SpoutTip", (0.36, 0, 0.162))
	anchor(G, "FlaskIn", (0.36, 0, 0.0))
	anchor(G, "FlaskOut", (0.36, -0.22, 0.0))
	return dict(wob=(0.006, (0, 0, 0.1)),
		views=[("view", (0.16, 0, 0.16), 0.95, 0.45, 48), ("3q", (0.1, 0, 0.14), 1.2, 0.55, 40)],
		bench=B)


# ------------------------------------------------------------------ 4. Trituration, and the pendulum that keeps its pace
def trituration():
	G = "Trituration"
	T = -0.04           # the worktable's top (lab_room: top 0.86, STATIONS z 0.9): a granite block fills the gap
	with piece(G, G):
		with tag(K.STONE, 0.5, grain=(1, 0.3, 0)):
			prism(blob_outline(0, 0.01, 0.155, 0.135, 12, seed=21, jit=0.03, corner=3.0), T - 0.025, 0.0, name="quern", chamfer=0.006)
		# an oak board with a knife and the herbs being cut
		with grab() as gb:
			with tag(K.WOOD, 0.46, grain=(1, 0, 0)):
				prism(rounded_rect(-0.13, 0.14, -0.085, 0.085, 0.03), -0.004, 0.018, name="board", chamfer=0.004)
				prism(rounded_rect(-0.2, -0.11, -0.022, 0.022, 0.016), -0.004, 0.018, name="board", chamfer=0.004)
			with tag(K.STONE, 0.05):
				L.cyl(0.007, 0.024, (-0.178, 0, -0.005), None, seg=8, name="hole")
			with tag(K.IRON, 0.18, grain=(1, 0, 0)):
				blade = [(0, -0.009), (0.09, -0.011), (0.12, -0.006), (0.135, 0.004), (0.12, 0.007), (0, 0.009)]
				prism(blade, 0.018, 0.0215, name="blade")
				L.box((0.008, 0.024, 0.016), (-0.004, 0, 0.026), None, name="bolster")
			with tag(K.WOOD, 0.26, grain=(1, 0, 0)):
				tube([(-0.008, 0, 0.0275), (-0.05, 0, 0.028), (-0.092, 0, 0.0275)], 0.0092, 0.0082, seg=7, name="haft")
		knife = [o for o in gb.objs if o.name.startswith(("blade", "bolster", "haft"))]
		place(knife, frame((0.02, -0.03, 0), (-0.9, 0.42, 0)))
		place(gb.objs, frame((-0.33, -0.09, T), (1, 0.08, 0)))
		for k in range(4):
			sprig((-0.43 + 0.022 * k, -0.06 + 0.012 * k, T + 0.018), 0.15 + 0.17 * k, 0.12 + 0.02 * (k % 2), HERB[k % 4], seed=30 + k)
		rr = random.Random(23)
		with tag(K.LIVING, 0.5, colour=HERB[1]):
			for i in range(10):
				lump(rr.uniform(0.004, 0.007), (-0.265 + rr.uniform(-0.03, 0.03), -0.125 + rr.uniform(-0.02, 0.02), T + 0.02), seed=400 + i, squash=0.35, name="crumb")
	# the pendulum on its stand, at the back right; its bob swings left and right
	px, py, pz = 0.3, 0.112, 0.302
	with piece("Pendulum", G):
		with tag(K.WOOD, 0.3, grain=(1, 0, 0)):
			stone((0.13, 0.095, 0.026), (px, 0.15, T + 0.011), seed=24, chamfer=0.005, jit=0.001, name="plinth")
		with tag(K.WOOD, 0.26, grain=(0, 0, 1)):
			top_ = pz + 0.022
			stone((0.024, 0.024, top_ - (T + 0.02)), (px, 0.172, (top_ + T + 0.02) / 2), seed=25, chamfer=0.003, jit=0.0005, name="post")
		with tag(K.BRASS, BRASSV, grain=(0, 1, 0)):
			bar((px, 0.184, pz + 0.012), (px, py - 0.008, pz + 0.012), 0.012, 0.01, name="arm")
			L.box((0.018, 0.012, 0.012), (px, py, pz + 0.002), None, name="pivotblock")
			lathe([(0, 0), (0.015, 0), (0.016, 0.006), (0.009, 0.012), (0.011, 0.02), (0.005, 0.03), (0, 0.032)], (px, 0.172, top_), seg=12, name="finial_lathe")
			arc = [Vector((px + 0.27 * math.sin(a), 0.131, pz - 0.27 * math.cos(a))) for a in [math.radians(-21 + 3.5 * k) for k in range(13)]]
			tube(arc, 0.0035, seg=4, name="scale")
			for k in range(7):
				a = math.radians(-18 + 6 * k)
				d = Vector((math.sin(a), 0, -math.cos(a)))
				c = Vector((px, 0.129, pz)) + d * 0.27
				bar(c - d * 0.011, c - d * (0.003 if k % 3 else -0.002), 0.003, 0.003, up=(0, 1, 0), name="tick")
			tube([(px, 0.131, T + 0.024), (px, 0.131, pz - 0.27 - 0.003)], 0.003, seg=5, name="scalestem")
	with piece("PendulumBob", G):
		with grab() as g:
			with tag(K.BRASS, BRASSV, grain=(0, 0, 1)):
				tube([(px, py, pz - 0.002), (px, py, 0.09)], 0.0021, seg=5, name="rod")
				tube([(px + 0.005 * math.cos(a), py, pz + 0.005 * math.sin(a)) for a in [2 * math.pi * k / 8 for k in range(9)]], 0.0016, seg=4, name="eye")
			with tag(K.BRASS, BRASSV + 0.08, grain=(0, 0, 1)):
				L.sphere(0.028, (px, py, 0.066), None, scale=(1, 0.36, 1), sub=2, name="bob")
		true(g.objs)
	for p in ("Pendulum", "PendulumBob"):
		anchor(p, "Pivot", (px, py, pz))
	anchor(G, "Mortar", (0, 0, 0))
	return dict(wob=(0.006, (0, 0, 0)),
		views=[("view", (0, 0, 0.1), 0.7, 0.6, 48), ("3q", (0.0, 0.05, 0.08), 1.25, 0.65, 40)],
		bench=T)


# ------------------------------------------------------------------ 5. Decoction
def decoction():
	G = "Decoction"
	F = -0.55
	with piece(G, G):
		# an iron brazier on three legs, its coals heaped under where the pot comes down
		with tag(K.IRON, 0.1, grain=(0, 0, 1)):
			lathe([(0, -0.315), (0.1, -0.315), (0.18, -0.27), (0.222, -0.2), (0.238, -0.148), (0.252, -0.135), (0.246, -0.123), (0.229, -0.131),
				(0.211, -0.18), (0.17, -0.24), (0, -0.25)], seg=24, name="brazier_bowl")
			ring(0.262, -0.43, 0.016, 0.008, seg=20, name="stretcher_cyl")
		with tag(K.STONE, 0.06, grain=(1, 0, 0)):
			lathe([(0, -0.168), (0.09, -0.172), (0.16, -0.188), (0.212, -0.205), (0.17, -0.245), (0, -0.248)], seg=20, name="coalbed")
		rr = random.Random(51)
		with tag(K.FLAME, 1.0, flame=True):
			for i in range(14):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0.06, 0.2)
				z = -0.168 - (r / 0.212) ** 2 * 0.037 + 0.006
				lump(rr.uniform(0.016, 0.026), (r * math.cos(a), r * math.sin(a), z), seed=500 + i, name="ember")
		with tag(K.STONE, 0.07):
			for i in range(8):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0.1, 0.2)
				lump(rr.uniform(0.016, 0.024), (r * math.cos(a), r * math.sin(a), -0.168 - (r / 0.212) ** 2 * 0.037 + 0.008), seed=520 + i, name="coal")
		with tag(K.IRON, 0.1):
			for a in (math.radians(90), math.radians(210), math.radians(330)):
				c, s = math.cos(a), math.sin(a)
				tube([(0.17 * c, 0.17 * s, -0.255), (0.235 * c, 0.235 * s, -0.33), (0.264 * c, 0.264 * s, -0.43), (0.282 * c, 0.282 * s, F + 0.03),
					(0.3 * c, 0.3 * s, F + 0.012)], 0.0135, 0.012, seg=6, name="brazierleg")
				L.sphere(0.022, (0.302 * c, 0.302 * s, F + 0.007), None, scale=(1.2, 1, 0.38), sub=1, name="foot")
			for sx in (-1, 1):
				tube([(sx * (0.262 + 0.026 * math.cos(t)), 0, -0.158 + 0.026 * math.sin(t)) for t in [math.pi * k / 6 for k in range(13)]], 0.0055, seg=5, name="handlering")
		# the crane: an oak post in a footing stone, an iron arm, and the trammel hanging from it
		qx, qy = -0.3, 0.25
		with tag(K.STONE, 0.5, grain=(1, 0, 0)):
			stone((0.16, 0.15, 0.1), (qx, qy, F + 0.05), rot=(0, 0, 0.2), seed=52, chamfer=0.012, jit=0.006, name="footing")
		with tag(K.WOOD, 0.3, grain=(0, 0, 1)):
			stone((0.07, 0.07, 1.55), (qx, qy, 0.285), rot=(0, 0, 0.12), seed=53, chamfer=0.008, jit=0.002, name="post")
			lathe([(0, 0), (0.05, 0), (0.05, 0.012), (0.034, 0.03), (0, 0.042)], (qx, qy, 1.058), seg=4, rot=(0, 0, 0.12 + math.pi / 4), name="postcap")
		ty = 0.024                      # the trammel hangs just behind the code's pot-hook (at y 0)
		d = Vector((0 - qx, ty - qy, 0)).normalized()
		with tag(K.IRON, IRON):
			bar((qx, qy, 0.95), Vector((0, ty, 0.95)) + d * 0.03, 0.012, 0.032, name="arm")
			for z in (0.915, 0.985):
				stone((0.086, 0.086, 0.018), (qx, qy, z), rot=(0, 0, 0.12), seed=int(z * 100), chamfer=0.002, jit=0.0, name="strap")
			p0 = Vector((qx, qy, 0.6)) + d * 0.036
			p1 = Vector((qx, qy, 0.934)) + d * 0.24
			bar(p0, p1, 0.01, 0.018, up=Vector((-d.x, -d.y, 0)).cross(Vector((0, 0, 1))).cross(p1 - p0), name="brace")
			mid = (p0 + p1) / 2 + d * 0.02
			curl = [mid + Vector((0, 0, 0.03)) + (d * math.cos(t) + Vector((0, 0, 1)) * math.sin(t)) * (0.03 * (1 - k / 14)) for k, t in enumerate([math.pi * 1.5 + 0.45 * k for k in range(15)])]
			tube(curl, 0.0045, seg=4, name="scroll")
			# the eye at the arm's end and the notched trammel bar hanging from it, behind the code's pot-hook
			tube([(0.013 * math.cos(t) * d.x, ty + 0.013 * math.cos(t) * d.y, 0.934 - 0.012 + 0.013 * math.sin(t)) for t in [2 * math.pi * k / 10 for k in range(11)]],
				0.004, seg=4, name="eye")
			teeth = []
			z = 0.9
			teeth.append((0.04, 0.905))
			teeth.append((0.008, 0.905))
			while z > 0.57:
				teeth += [(0.008, z), (0.02, z - 0.012), (0.008, z - 0.036)]
				z -= 0.036
			teeth += [(0.008, 0.54), (0.04, 0.54)]
			o = prism(teeth, -0.003, 0.003, name="trammel")
			o.matrix_basis = Matrix(((0, 0, 1, 0), (1, 0, 0, 0.0), (0, 1, 0, 0), (0, 0, 0, 1)))
			tube([(0.0, ty + 0.009 * math.cos(t), 0.906 + 0.009 * math.sin(t)) for t in [2 * math.pi * k / 10 for k in range(11)]], 0.0032, seg=4, name="trammelring")
	anchor(G, "Hook", (0, 0, 0.95))
	anchor(G, "PotLow", (0, 0, -0.05))
	anchor(G, "PotHigh", (0, 0, 0.25))
	return dict(wob=(0.009, (0, 0, 0.95)),
		views=[("view", (0, 0, 0.1), 0.8, 0.62, 48), ("3q", (-0.08, 0.05, 0.25), 2.5, 0.75, 40)],
		floor=F)


# ------------------------------------------------------------------ 6. Sublimation
def sublimation():
	G = "Sublimation"
	B = -0.02
	with piece(G, G):
		# a shallow dish of coals on the bench, three prongs holding the sand bath over it
		with tag(K.IRON, 0.12, grain=(0, 0, 1)):
			lathe([(0, B), (0.11, B), (0.142, B + 0.03), (0.137, B + 0.034), (0.106, B + 0.008), (0, B + 0.008)], seg=20, name="coal_bowl")
		rr = random.Random(61)
		with tag(K.FLAME, 1.0, flame=True):
			for i in range(9):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0.02, 0.1)
				lump(rr.uniform(0.012, 0.018), (r * math.cos(a), r * math.sin(a), B + 0.017), seed=600 + i, name="ember")
		with tag(K.STONE, 0.06):
			for i in range(6):
				a = rr.uniform(0, 6.28)
				r = rr.uniform(0.04, 0.11)
				lump(rr.uniform(0.012, 0.018), (r * math.cos(a), r * math.sin(a), B + 0.018), seed=620 + i, name="coal")
		with tag(K.IRON, 0.1):
			for a in (math.radians(30), math.radians(150), math.radians(270)):
				c, s = math.cos(a), math.sin(a)
				tube([(0.138 * c, 0.138 * s, B + 0.03), (0.15 * c, 0.15 * s, 0.012), (0.128 * c, 0.128 * s, 0.034)], 0.0055, seg=5, name="prong")
		with grab() as g:
			with tag(K.IRON, 0.14, grain=(0, 0, 1)):
				lathe([(0, 0.032), (0.12, 0.032), (0.148, 0.05), (0.158, 0.082), (0.166, 0.088), (0.16, 0.093), (0.15, 0.086), (0.142, 0.062), (0, 0.062)],
					seg=24, name="sandbath_bowl")
				for sx in (-1, 1):
					tube([(sx * (0.16 + 0.018 * math.sin(t)), 0.018 * math.cos(t), 0.082) for t in [math.pi * k / 6 for k in range(7)]], 0.004, seg=4, name="lug")
			with tag(K.STONE, 0.8, grain=(1, 0.2, 0)):
				lathe([(0, 0.062), (0.146, 0.062), (0.146, 0.071), (0.115, 0.074), (0.091, 0.08), (0.08, 0.079), (0, 0.075)], seg=24, name="sand")
		true(g.objs)
		# the aludel's two upper pots (the foot and the lid are the game's)
		with grab() as g:
			with tag(K.GLASS, 0.9, glass=True):
				lathe([(0, 0.142), (0.071, 0.142), (0.079, 0.168), (0.078, 0.2), (0.066, 0.234), (0.051, 0.254), (0.049, 0.268), (0, 0.268)], seg=20, name="flask_aludel")
				lathe([(0, 0.256), (0.054, 0.256), (0.061, 0.27), (0.068, 0.298), (0.065, 0.328), (0.054, 0.35), (0.058, 0.354), (0.058, 0.36), (0, 0.36)], seg=20, name="flask_aludel")
			with tag(K.PLASTER, 0.66, grain=(0, 0, 1)):
				ring(0.07, 0.141, 0.013, 0.008, seg=20, name="lute_cyl")
				ring(0.053, 0.259, 0.012, 0.007, seg=20, name="lute_cyl")
		true(g.objs)
		# a basin of water for the cloth, and a feather to sweep the flowers off the lid
		with tag(K.WOOD, 0.44, grain=(0, 0, 1)):
			lathe([(0, B), (0.05, B), (0.075, B + 0.036), (0.071, B + 0.039), (0.047, B + 0.006), (0, B + 0.006)], (0.26, 0.13, 0), seg=16, name="basin_bowl")
		with tag(K.DEFAULT, 0.16, grain=(1, 0, 0)):
			lathe([(0, B + 0.024), (0.0645, B + 0.024), (0.0645, B + 0.027), (0, B + 0.027)], (0.26, 0.13, 0), seg=16, name="waterdisc")
		with tag(K.PAPERC, 0.9, grain=(1, 0, 0)):
			L.leaf(0.12, 0.016, (-0.06, -0.24, B + 0.003), (0, 0.04, 2.6), None, curl=0.05, name="vane")
		with tag(K.PAPERC, 0.82):
			tube([(-0.06, -0.24, B + 0.004), (-0.06 + 0.15 * math.cos(2.6), -0.24 + 0.15 * math.sin(2.6), B + 0.006)], 0.0018, 0.0008, seg=4, name="quill")
	# a hand bellows on the bench at the left, its nozzle at the coals: three pieces, hinged like the great pair
	base, top, lea, p = bellows(0.25, 0.13, 0.045, 0.016, math.radians(10), 0.09, 0.011, (0.07, 0.032), 0.032, seed=67)
	tip = Vector((-0.15, -0.035, B + 0.016 + 0.002))
	xdir = Vector((-0.86, -0.5, 0))
	M = frame(tip, xdir) @ Matrix.Translation(-p["nozzle"])
	# lying flat: the bottom board on the bench
	M = Matrix.Translation((0, 0, B - (M @ Vector((0, 0, 0))).z)) @ M
	for name in ("SubBellows", "SubBellowsTop", "SubBellowsLeather"):
		with piece(name, G):
			pass
	place(base + top + lea, M)
	for objs, name in ((base, "SubBellows"), (top, "SubBellowsTop"), (lea, "SubBellowsLeather")):
		for o in objs:
			o["piece"] = name
			o["group"] = G
	true(top + lea)
	h = M @ p["hinge"]
	for name in ("SubBellowsTop", "SubBellowsLeather"):
		anchor(name, "Hinge", h)
	anchor("SubBellows", "Nozzle", M @ p["nozzle"])
	anchor("SubBellows", "Hinge", h)
	PIECES["SubBellowsTop"]["axis"] = (M.to_3x3() @ p["axis"]).normalized()
	PIECES["SubBellowsTop"]["handle"] = M @ p["handle"]
	anchor(G, "Foot", (0, 0, 0.06))
	anchor(G, "Lid", (0, 0, 0.36))
	anchor(G, "Cloth", (0.18, -0.12, 0.02))
	return dict(wob=(0.006, (0, 0, 0.07)),
		views=[("view", (0, 0, 0.2), 0.9, 0.4, 48), ("3q", (-0.12, 0, 0.12), 1.3, 0.65, 40)],
		bench=B)


# ------------------------------------------------------------------ 7. the great bellows by the cauldron
CAULDRON = Vector((0.0, 0.6, 0.5 + 0.44 * 1.35))     # lab_room's "Cauldron" marker (the brew's surface)


def from_room(p):
	"""lab_room's Blender coordinates -> this group's frame (the Brew object's, turned like the stations)."""
	return Vector((-(p[0] - CAULDRON.x), -(p[1] - CAULDRON.y), p[2] - CAULDRON.z))


def cauldron_bellows():
	G = "Bellows"
	bed = 0.2 - CAULDRON.z          # the hearth bed's top
	out = Vector((-1, 1, 0)).normalized()    # from the cauldron toward the handles: the room's south-east, the player's front right
	t = 0.028
	hinge = out * 0.62 + Vector((0, 0, bed + 0.044 + t))
	base, top, lea, p = bellows(0.5, 0.26, 0.08, t, math.radians(9), 0.17, 0.024, (0.11, 0.05), 0.055, nails=0.042, boss=True, feet=0.044, seed=71)
	M = frame(hinge, out) @ Matrix.Translation(-p["hinge"])
	with piece("Bellows", G):
		pass
	with piece("BellowsTop", G):
		pass
	with piece("BellowsLeather", G):
		pass
	place(base + top + lea, M)
	for objs, name in ((base, "Bellows"), (top, "BellowsTop"), (lea, "BellowsLeather")):
		for o in objs:
			o["piece"] = name
			o["group"] = G
	true(top + lea)     # they move: keep them rigid and matching
	h = M @ p["hinge"]
	axis = (M.to_3x3() @ p["axis"]).normalized()
	for name in ("BellowsTop", "BellowsLeather"):
		anchor(name, "Hinge", h)
	anchor("Bellows", "Nozzle", M @ p["nozzle"])
	anchor("Bellows", "Hinge", h)
	PIECES["BellowsTop"]["axis"] = axis
	PIECES["BellowsTop"]["handle"] = M @ p["handle"]
	return dict(wob=(0.004, tuple(h)),
		views=[("view", tuple(out * 0.75 + Vector((0, 0, bed + 0.1))), 1.9, 1.3, 45, (0.0, 1.0)), ("3q", tuple(out * 0.85 + Vector((0, 0, bed + 0.05))), 0.95, 0.7, 45, (-0.5, 1.0))],
		floor=bed)


# ------------------------------------------------------------------ 8. the garden kit
def garden():
	G = "Garden"
	# a clay pot (base r 0.085, rim r 0.115, 0.14 high) and its soil, the top at 0.125
	with piece("Pot", G):
		with grab() as g:
			with tag(K.STONE, CLAY, grain=(0, 0, 1)):
				lathe([(0, 0), (0.078, 0), (0.086, 0.006), (0.084, 0.013), (0.101, 0.112), (0.104, 0.118), (0.113, 0.121), (0.116, 0.133), (0.111, 0.14),
					(0.1, 0.14), (0.097, 0.126), (0.096, 0.114), (0, 0.114)], seg=24, name="pot")
		true(g.objs)
	with piece("PotSaucer", G):
		with grab() as g:
			with tag(K.STONE, 0.5, grain=(0, 0, 1)):
				lathe([(0, -0.004), (0.128, -0.004), (0.131, 0.0), (0.14, 0.012), (0.134, 0.013), (0.125, 0.003), (0, 0.001)], seg=24, name="saucer_bowl")
		true(g.objs)
	with piece("PotSoil", G):
		with grab() as g:
			# class 5 (FLOOR: class 6 is SNOW, printed in the outdoor ink) and the dry tone, as Pot.cs paints it
			with tag(K.FLOOR, 0.4, grain=(1, 0, 0)):
				o = lathe([(0, 0.113), (0.0965, 0.113), (0.098, 0.122), (0.06, 0.1245), (0.03, 0.1255), (0, 0.1255)], seg=24, name="earth")
				rr = random.Random(81)
				for v in o.data.vertices:
					if v.co.z > 0.12 and 0.0 < (v.co.x ** 2 + v.co.y ** 2) ** 0.5 < 0.09:
						v.co.z += rr.uniform(-0.0015, 0.0015)
		true(g.objs)
	anchor("Pot", "Soil", (0, 0, 0.125))
	# a watering can, its rose forward (+z in Unity, as WateringCan.cs has it)
	with piece("Can", G) as can:
		with tag(K.IRON, 0.42, grain=(0, 0, 1)):
			lathe([(0, 0), (0.078, 0), (0.083, 0.006), (0.08, 0.15), (0.074, 0.165), (0.05, 0.178), (0.03, 0.181), (0.029, 0.19), (0.024, 0.192), (0, 0.192)],
				seg=20, name="can_lathe")
			ring(0.08, 0.14, 0.01, 0.004, seg=20)
			sp = [Vector((0.06, 0, 0.035)), Vector((0.15, 0, 0.1)), Vector((0.255, 0, 0.192))]
			tube(sp, 0.012, 0.0085, seg=8, name="spout")
			tube([(0.07, 0, 0.125), (0.155, 0, 0.106)], 0.0035, seg=4, name="stay")
			dv = (sp[2] - sp[1]).normalized()
			ang = math.atan2(dv.x, dv.z)
			lathe([(0, 0), (0.009, 0), (0.024, 0.026), (0.026, 0.031), (0.0, 0.034)], sp[2] - dv * 0.004, seg=12, rot=(0, ang, 0), name="rose")
			tube([(-0.017 + 0.066 * math.cos(a), 0, 0.165 + 0.09 * math.sin(a)) for a in [math.radians(196 - 212 * k / 12) for k in range(13)]], 0.0075, seg=6, name="handle")
	turn = Matrix.Rotation(math.pi / 2, 4, "Z")      # built along +x, turned to face forward
	place(can.objs, turn)
	anchor("Can", "Spout", turn @ (sp[2] - dv * 0.004 + dv * 0.034))
	# a wooden bucket of water, the bail laid back, a dipper in it
	with piece("Bucket", G):
		with tag(K.WOOD, 0.42, grain=(0, 0, 1)):
			lathe([(0, 0), (0.115, 0), (0.122, 0.01), (0.138, 0.23), (0.128, 0.232), (0.112, 0.02), (0, 0.02)], seg=16, name="tub_staves", sharp=10.0)
			for sx in (-1, 1):
				L.box((0.022, 0.03, 0.05), (sx * 0.141, 0, 0.21), None, name="ear")
		with tag(K.IRON, IRON):
			ring(0.124, 0.045, 0.018, 0.005, seg=16)
			ring(0.134, 0.19, 0.018, 0.005, seg=16)
			ph = math.radians(72)
			u = Vector((0, math.sin(ph), math.cos(ph)))
			tube([Vector((0.157 * math.cos(tt), 0, 0.215)) + u * (0.157 * math.sin(tt)) for tt in [math.pi * k / 12 for k in range(13)]], 0.0045, seg=5, name="bail")
		with tag(K.DEFAULT, 0.16, grain=(1, 0, 0)):
			lathe([(0, 0.19), (0.1255, 0.19), (0.1255, 0.194), (0, 0.194)], seg=16, name="waterdisc")
	with piece("BucketLadle", G):
		with grab() as g:
			with tag(K.WOOD, 0.5, grain=(0, 0, 1)):
				bc = Vector((0.025, -0.03, 0.172))
				lathe([(0, 0), (0.022, 0.001), (0.035, 0.012), (0.04, 0.028), (0.037, 0.03), (0.031, 0.015), (0.02, 0.008), (0, 0.007)], bc, seg=14, name="dipper_bowl")
			with tag(K.WOOD, 0.42):
				tube([bc + Vector((0.036, 0.004, 0.026)), Vector((0.135, -0.022, 0.262)), Vector((0.215, -0.012, 0.308))], 0.0085, 0.0072, seg=6, name="dipper_handle")
		true(g.objs)
		anchor("BucketLadle", "Grip", (0.215, -0.012, 0.308))
		anchor("BucketLadle", "Bowl", tuple(bc + Vector((0, 0, 0.02))))
	# a twist of paper with seed in it, lying on its side, a few seeds spilled
	with piece("SeedTwist", G):
		with tag(K.PAPERC, 0.92, grain=(0, 0, 1)):
			o = lathe([(0, 0), (0.006, 0.004), (0.024, 0.058), (0.023, 0.064), (0.009, 0.077), (0.006, 0.083), (0.012, 0.09), (0.013, 0.095), (0, 0.094)],
				seg=10, name="twist", sharp=25.0)
			rr = random.Random(91)
			for v in o.data.vertices:
				x, y, z = v.co
				if z > 0.06:
					a = (z - 0.06) * 70
					x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
				k = 1 + rr.uniform(-0.08, 0.08) if 0.01 < z < 0.062 else 1
				v.co = (x * k * 0.86, y * k, z)
			o.rotation_euler = (0.0, math.pi / 2, 0.35)
			o.location = (-0.046 * math.cos(0.35), -0.046 * math.sin(0.35), 0.0205)
		with tag(K.LIVING, 0.5, colour="5a4630"):
			for i in range(5):
				lump(0.0042, (0.06 + rr.uniform(-0.012, 0.03), rr.uniform(-0.01, 0.03), 0.002), seed=700 + i, squash=0.55, name="seed")
	return dict(wob=(0.003, (0, 0, 0)),
		views=[("3q", (0, 0, 0.1), 1.0, 0.6, 40), ("view", (0.08, -0.06, 0.07), 0.55, 0.35, 40)],
		bench=0.0)

# ------------------------------------------------------------------ 9. the cauldron's setting tools
# The Brew object's frame, as for the bellows (Unity world axes, +z toward the player). Positions below are
# written in Unity's Brew-local (x, y, z) and turned into this file's frame by UP(). The tools stand where
# CauldronGame's colliders are; nothing in the room is under them (the hearth bed is 0.75 to 0.9 m lower),
# so each hangs from the cauldron's rim on a small iron bracket, as the token tray does. The rim was measured
# in LabRoom.fbx after the room's crookify: inner radius 0.415..0.447, outer 0.483..0.513, top y 0.099..0.108.
RIM_IN, RIM_OUT, RIM_TOP = 0.413, 0.518, 0.13
BRASS_TINT = "d1a352"           # CauldronGame.Brass (0.82, 0.64, 0.32)


def UP(x, y, z):
	"""Unity's Brew-local (x, y, z) -> this file's frame (x, z, y)."""
	return Vector((x, z, y))


def rim_hook(ang, y_end=0.07):
	"""Points of a hook over the cauldron's rim at angle ang (radians, from Unity +x toward +z): its leg
	inside the pot, over the crown, down to the rim's outside face at height y_end."""
	c, s = math.cos(ang), math.sin(ang)
	prof = [(RIM_IN, 0.086), (RIM_IN + 0.006, 0.118), (0.45, RIM_TOP), (0.495, RIM_TOP - 0.002), (RIM_OUT, 0.112), (RIM_OUT + 0.002, y_end)]
	return [UP(r * c, y, r * s) for r, y in prof]


def rim_shelf(cx, cz, yb, board, facing=None):
	"""A little oak shelf hung on the rim, its top at height yb under (cx, cz): an iron strap hooked over
	the rim carries it, a strut presses against the pot's belly. board = ('round', r) or ('rect', w, d)
	turned to face `facing` (a Unity xz direction)."""
	rt = math.hypot(cx, cz)
	ang = math.atan2(cz, cx)
	c, s = math.cos(ang), math.sin(ang)
	u = Vector((c, s))
	th = 0.014
	with grab() as g:
		_rim_shelf(cx, cz, yb, board, facing, rt, ang, c, s, u, th)
	true(g.objs)        # kept as made: they meet the measured rim, and the wobble would only add triangles


def _rim_shelf(cx, cz, yb, board, facing, rt, ang, c, s, u, th):
	with tag(K.WOOD, 0.4, grain=(c, s, 0)):
		if board[0] == "round":
			r = board[1]
			lathe([(0, yb - th), (r - 0.004, yb - th), (r, yb - th + 0.004), (r, yb - 0.003), (r - 0.004, yb), (0, yb)], UP(cx, 0, cz), seg=12, name="shelf")
			half = r
		else:
			w, d = board[1], board[2]
			f = Vector(facing).normalized()
			q = Vector((-f.y, f.x))
			C = Vector((cx, cz))
			pts = [C + f * (sf * d / 2) + q * (sq * w / 2) for sf, sq in ((-1, -1), (-1, 1), (1, 1), (1, -1))]
			cen = sum(pts, Vector((0, 0))) / 4
			pts.sort(key=lambda P: math.atan2(P.y - cen.y, P.x - cen.x))
			prism([(P.x, P.y) for P in pts], yb - th, yb, name="shelf", chamfer=0.003)
			half = abs(f.dot(u)) * d / 2 + abs(q.dot(u)) * w / 2
	yu = yb - th - 0.005
	r_in = rt - half + 0.012
	with tag(K.IRON, 0.1):
		tube(rim_hook(ang) + [UP(r_in * c, yu + 0.004, r_in * s), UP((rt + half - 0.014) * c, yu, (rt + half - 0.014) * s)], 0.005, seg=4, name="strap")
		r0 = rt + 0.3 * half
		tube([UP(r0 * c, yu, r0 * s), UP(0.513 * c, -0.27, 0.513 * s)], 0.0045, seg=4, name="strut")


def cauldron_tools():
	G = "Cauldron"
	# 1. the water jug (Water): earthenware, its lip toward the pot, its handle away
	cx, cz, yb = 0.62, 0.18, -0.10
	rt = math.hypot(cx, cz)
	u = Vector((cx / rt, cz / rt))
	with piece("CauldronJug", G):
		with grab() as g:
			prof = [(0, -0.1), (0.042, -0.1), (0.047, -0.095), (0.046, -0.088), (0.056, -0.065), (0.063, -0.035), (0.062, -0.01), (0.054, 0.012),
				(0.042, 0.028), (0.035, 0.038), (0.034, 0.048), (0.039, 0.057), (0.042, 0.06), (0.038, 0.062), (0.031, 0.052), (0.0, 0.048)]
			with tag(K.STONE, 0.62, grain=(0, 0, 1)):
				o = lathe(prof, UP(cx, 0, cz), seg=14, name="jug_pot")
				inward = Vector((-u.x, -u.y))
				for v in o.data.vertices:
					if v.co.z > 0.036:
						d = Vector((v.co.x, v.co.y))
						if d.length > 1e-6:
							k = max(0.0, d.normalized().dot(inward)) ** 3 * min(1.0, (v.co.z - 0.036) / 0.024)
							v.co.x += inward.x * 0.016 * k
							v.co.y += inward.y * 0.016 * k
							v.co.z += 0.004 * k
			with tag(K.STONE, 0.26, grain=(0, 0, 1)):
				ring(prof_r(prof, -0.03) - 0.002, -0.03, 0.01, 0.003, loc=UP(cx, 0, cz), seg=14, name="band_cyl")
				tube([UP(cx + u.x * a, y, cz + u.y * a) for a, y in ((0.034, 0.044), (0.062, 0.05), (0.08, 0.03), (0.079, -0.008), (0.058, -0.04))],
					0.007, seg=6, name="handle")
		true(g.objs)
		rim_shelf(cx, cz, yb, ("round", 0.072))
	# 2. the whisk (Air): birch twigs bound to a short handle, hung in an iron ring off the rim
	wx, wz = -0.62, -0.05
	with piece("CauldronWhisk", G):
		with grab() as g:
			with tag(K.WOOD, 0.42, grain=(0, 0, 1)):
				lathe([(0, 0.15), (0.009, 0.149), (0.012, 0.144), (0.009, 0.138), (0.011, 0.1), (0.012, 0.04), (0.0, 0.03)], UP(wx, 0, wz), seg=8, name="haft_lathe")
			with tag(K.CLOTH, 0.32, grain=(0, 0, 1)):
				lathe([(0, -0.014), (0.017, -0.012), (0.019, 0.0), (0.019, 0.016), (0.023, 0.024), (0.016, 0.034), (0, 0.035)], UP(wx, 0, wz), seg=10, name="binding_cyl")
			rr = random.Random(97)
			with tag(K.WOOD, 0.22):
				for i in range(16):
					a = i * 2 * math.pi / 16 + rr.uniform(-0.2, 0.2)
					r0 = rr.uniform(0.004, 0.013)
					r1 = rr.uniform(0.03, 0.05)
					y1 = -rr.uniform(0.128, 0.152)
					bend = rr.uniform(-0.25, 0.25)
					pts = [UP(wx + r0 * math.cos(a), -0.008, wz + r0 * math.sin(a)),
						UP(wx + (r0 + r1) * 0.5 * math.cos(a + bend * 0.4), (y1 - 0.008) * 0.55, wz + (r0 + r1) * 0.5 * math.sin(a + bend * 0.4)),
						UP(wx + r1 * math.cos(a + bend), y1, wz + r1 * math.sin(a + bend))]
					tube(pts, 0.0024, 0.0012, seg=3, name="twig")
		with tag(K.IRON, 0.1):
			ang = math.radians(186)
			h = rim_hook(ang)
			Hp = h[-1]
			d = Vector((Hp.x - wx, Hp.y - wz))
			d.normalize()
			near = UP(wx + d.x * 0.024, 0.012, wz + d.y * 0.024)
			tube(h + [UP((Hp.x + near.x) / 2, 0.045, (Hp.y + near.y) / 2), near], 0.005, seg=4, name="strap")
			tube([UP(wx + 0.024 * math.cos(t), 0.012, wz + 0.024 * math.sin(t)) for t in [2 * math.pi * k / 12 for k in range(13)]], 0.004, seg=4, name="holder")
	# 3. the salt box (Earth): a wooden box with a sloped lid propped open, its salt heaped up
	sx, sz, sb = -0.58, 0.24, -0.115
	eye = Vector((-0.1, 1.05))
	fac = (eye - Vector((sx, sz))).normalized()          # its front to the brewer's eye
	with piece("CauldronSalt", G):
		w, dd, hf, hb, t = 0.12, 0.1, 0.055, 0.085, 0.01
		with grab() as gb:
			with tag(K.WOOD, 0.5, grain=(1, 0, 0)):
				stone((w, dd, t), (0, 0, t / 2), seed=1, chamfer=0.002, jit=0.0006, name="board")
				stone((w, t, hf), (0, -dd / 2 + t / 2, hf / 2), seed=2, chamfer=0.002, jit=0.0006, name="board")
				stone((w, t, hb), (0, dd / 2 - t / 2, hb / 2), seed=3, chamfer=0.002, jit=0.0006, name="board")
			with tag(K.WOOD, 0.46, grain=(0, 1, 0)):
				for sxx in (-1, 1):
					o = prism([(-dd / 2, 0), (dd / 2, 0), (dd / 2, hb), (-dd / 2, hf)], -t / 2, t / 2, name="side", chamfer=0.002)
					o.matrix_basis = Matrix(((0, 0, 1, sxx * (w / 2 - t / 2)), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))
			with tag(K.PLASTER, 0.95, grain=(1, 0, 0)):
				o = L.sphere(1.0, (0, 0.004, hf - 0.012), None, scale=(w * 0.42, dd * 0.4, 0.026), sub=2, name="salt")
				rs = random.Random(98)
				for v in o.data.vertices:
					v.co *= rs.uniform(0.9, 1.08)
			with grab() as gl:
				with tag(K.WOOD, 0.44, grain=(1, 0, 0)):
					stone((w + 0.006, dd + 0.008, t), (0, -(dd + 0.008) / 2, t / 2), seed=4, chamfer=0.002, jit=0.0006, name="board")
				with tag(K.CLOTH, 0.25):
					for sxx in (-1, 1):
						L.box((0.018, 0.016, 0.004), (sxx * 0.035, 0.002, 0.004), None, name="hinge")
			ph = math.atan2(hb - hf, dd) - math.radians(108)
			for o in gl.objs:
				o.matrix_basis = Matrix.Translation((0, dd / 2, hb)) @ Matrix.Rotation(ph, 4, "X") @ o.matrix_basis
		facM = Vector((fac.x, fac.y, 0))
		place(gb.objs, frame(UP(sx, sb, sz), Vector((-facM.y, facM.x, 0))))
		rim_shelf(sx, sz, sb, ("rect", w + 0.03, dd + 0.03), facing=(fac.x, fac.y))
	# 4. the token tray: a brass dish hooked over the rim. Its centre is moved out from the code's (-0.36, 0.42)
	# along the same bearing until the dish clears the rim (outer radius 0.50 here); the tokens' places are anchors.
	ut = Vector((-0.36, 0.42)).normalized()
	tc = ut * 0.6
	with piece("CauldronTray", G):
		with grab() as g:
			with tag(K.LIVING, 0.6, colour=BRASS_TINT):
				lathe([(0, 0.054), (0.07, 0.054), (0.088, 0.058), (0.097, 0.068), (0.101, 0.073), (0.098, 0.076), (0.093, 0.071), (0.086, 0.063), (0.0, 0.062)],
					UP(tc.x, 0, tc.y), seg=24, name="tray_bowl")
				ang = math.atan2(ut.y, ut.x)
				c, s_ = math.cos(ang), math.sin(ang)
				hook = [UP(0.535 * c, 0.051, 0.535 * s_), UP(0.507 * c, 0.068, 0.507 * s_), UP(0.505 * c, 0.077, 0.505 * s_)] + list(reversed(rim_hook(ang, y_end=0.09)))
				tube(hook, 0.0042, seg=5, name="hook")
				for rr_ in (0.522, 0.545):
					stud(0.004, UP(rr_ * c, 0.052, rr_ * s_), name="rivet")
		true(g.objs)
	anchor("CauldronTray", "Centre", UP(tc.x, 0.062, tc.y))
	for i in range(3):
		anchor("CauldronTray", "Token%d" % i, UP(tc.x + (i - 1) * 0.055, 0.062, tc.y + (-0.03 if i == 1 else 0.015)))
	# 5. the sand-glass: two bulbs in a turned frame on its own little shelf; the sand is the game's
	gx, gy, gz = 0.42, -0.06, 0.42
	with piece("CauldronGlass", G):
		with grab() as g:
			with tag(K.GLASS, 0.9, glass=True):
				lathe([(0, 0.014), (0.032, 0.014), (0.038, 0.024), (0.041, 0.04), (0.041, 0.062), (0.034, 0.081), (0.022, 0.091), (0.006, 0.099), (0.014, 0.103),
					(0.028, 0.108), (0.037, 0.116), (0.041, 0.132), (0.041, 0.152), (0.035, 0.17), (0.026, 0.181), (0.018, 0.186), (0, 0.186)],
					UP(gx, gy, gz), seg=10, name="flask_glass")
			with tag(K.WOOD, 0.3, grain=(1, 0, 0)):
				lathe([(0, 0), (0.054, 0), (0.058, 0.004), (0.056, 0.01), (0.05, 0.014), (0, 0.014)], UP(gx, gy, gz), seg=10, name="plate")
				lathe([(0, 0.186), (0.05, 0.186), (0.056, 0.19), (0.058, 0.196), (0.054, 0.2), (0, 0.2)], UP(gx, gy, gz), seg=10, name="plate")
			with tag(K.WOOD, 0.26, grain=(0, 0, 1)):
				for k in range(3):
					a = math.radians(90 + 120 * k)
					lathe([(0, 0.012), (0.0052, 0.014), (0.0036, 0.03), (0.006, 0.1), (0.0036, 0.17), (0.0052, 0.186), (0, 0.188)],
						UP(gx + 0.05 * math.cos(a), gy, gz + 0.05 * math.sin(a)), seg=5, name="pillar_lathe")
		true(g.objs)
		rim_shelf(gx, gz, gy, ("round", 0.066))
	anchor("CauldronGlass", "Base", UP(gx, gy, gz))
	return dict(wob=(0.003, (0, 0, 0)),
		views=[("view", tuple(UP(-0.1, -0.14, 0)), 1.05, 0.99, 56, (0.0, 1.0)),
			("room", tuple(UP(0, -0.1, 0)), 2.2, 0.6, 50, (0.0, 1.0)),
			("side", tuple(UP(-0.45, -0.02, 0.15)), 0.95, 0.35, 45, (-0.75, 0.6))],
		cauldron=True)


BUILDERS = dict(Calcination=calcination, Fermentation=fermentation, Distillation=distillation, Trituration=trituration,
	Decoction=decoction, Sublimation=sublimation, Bellows=cauldron_bellows, Garden=garden, Cauldron=cauldron_tools)
GARDEN_SPREAD = dict(Pot=(0.0, 0.0), PotSaucer=(0.0, 0.0), PotSoil=(0.0, 0.0), Can=(0.45, 0.05), Bucket=(-0.45, 0.1), BucketLadle=(-0.45, 0.1), SeedTwist=(0.22, -0.2))


# ------------------------------------------------------------------ the hand-made wobble
def wobble(objs, amp, anchor_pt, seed, sub=0.07):
	"""Nothing is quite straight: push every vertex through a smooth noise field,
	held still at the anchor point (where the code's moving parts meet the piece),
	plus a little hand wobble. Glass, flames, living things and `true` objects stay."""
	s = Vector((seed * 1.37, seed * 0.71, seed * 2.13))
	a = Vector(anchor_pt)
	def nv(q):
		# noise.noise_vector is seeded afresh on every Blender run (4.5); noise.noise is not, so build the
		# vector from three of those and the wobble comes out the same every time
		return Vector((noise.noise(q), noise.noise(q + Vector((31.7, 7.3, 13.1))), noise.noise(q + Vector((5.9, 41.3, 23.7)))))
	def f(p):
		return nv(p * 2.4 + s) * amp + nv(p * 8.0 + s * 1.9 + Vector((3.1, 1.7, 7.3))) * (amp * 0.5)
	d0 = f(a)
	for o in objs:
		if o.get("true") or o.get("flame") or o.get("glass") or o.get("colour"):
			continue
		if max(o.dimensions) > 0.15:
			U._subdivide(o, sub)
		mw = o.matrix_basis
		inv = mw.inverted()
		for v in o.data.vertices:
			p = mw @ v.co
			v.co = inv @ (p + f(p) - d0)


# ------------------------------------------------------------------ previews
def preview_colour(o):
	if o.get("ghost"):
		return (1.0, 0.42, 0.12, 1)
	if o.get("marker"):
		return (0.9, 0.05, 0.6, 1)
	if o.get("context"):
		v = 0.6
		return (v, v * 0.95, v * 0.88, 1)
	if o.get("colour"):
		return tuple(L.lin(o["colour"]))
	if o.get("flame"):
		return (1.0, 0.45, 0.08, 1)
	if o.get("glass"):
		return (0.6, 0.75, 0.78, 1)
	v = float(o.get("val", 0.7))
	return (v, v * 0.96, v * 0.9, 1)


def ghosts(group, info):
	"""The game's own parts (orange) and the surface each station stands on (grey), for the previews."""
	made = []
	with grab() as g:
		if group == "Calcination":
			L.cyl(0.045, 0.1, (0, 0, -0.07), None, seg=18, r2=0.065, name="g")
		elif group == "Fermentation":
			L.cyl(0.115, 0.025, (0, 0, 0.26), None, seg=20, name="g")
			L.cyl(0.02, 0.03, (0, 0, 0.285), None, seg=10, name="g")
		elif group == "Distillation":
			L.sphere(0.05, (0.36, 0, 0.05), None, sub=2, name="g")
			L.cyl(0.016, 0.05, (0.36, 0, 0.09), None, seg=10, name="g")
			L.sphere(0.009, (0.36, 0, 0.162), None, scale=(1, 1, 1.4), sub=1, name="g")
			L.sphere(0.04, (0.36, -0.22, 0.04), None, sub=2, name="g").scale = (0.6, 0.6, 0.6)
		elif group == "Trituration":
			L.cyl(0.1, 0.12, (0, 0, 0), None, seg=24, r2=0.13, name="g")
			L.tube([(0.05, 0, 0.1), (0.05, 0, 0.38)], 0.03, None, seg=10, name="g")
		elif group == "Decoction":
			L.cyl(0.12, 0.14, (0, 0, -0.04), None, seg=20, r2=0.13, name="g")
			L.tube([(0, 0, 0.11), (0, 0, 0.95)], 0.008, None, seg=4, name="g")
		elif group == "Sublimation":
			L.cyl(0.08, 0.08, (0, 0, 0.06), None, seg=16, r2=0.07, name="g")
			L.cyl(0.07, 0.025, (0, 0, 0.36), None, seg=16, name="g")
			L.box((0.14, 0.1, 0.02), (0.18, -0.12, 0.02), None, name="g")
		elif group == "Cauldron":
			# the brew, the tokens, the sand and the brass mirror: the game's
			L.cyl(0.43, 0.004, (0, 0, -0.004), None, seg=32, name="g")
			for pn, P in PIECES.items():
				for what, p in P["anchors"].items():
					if what.startswith("Token"):
						L.cyl(0.026, 0.008, p, None, seg=16, name="g")
			b = PIECES["CauldronGlass"]["anchors"]["Base"]
			L.cyl(0.028, 0.045, b + Vector((0, 0, 0.112)), None, seg=12, r2=0.008, name="g")
			L.cyl(0.03, 0.02, b + Vector((0, 0, 0.013)), None, seg=12, r2=0.026, name="g")
			m = L.cyl(0.165, 0.014, UP(-0.46, 0.3, -0.16), None, seg=32, name="g")
			m.rotation_euler = (math.radians(-62), 0, math.radians(-16))
		elif group == "Garden":
			for k in range(5):
				a = k * 1.26
				L.tube([(0, 0, 0.125), (0.06 * math.cos(a), 0.06 * math.sin(a), 0.3)], 0.004, None, seg=4, name="g")
	for o in g.objs:
		o["ghost"] = True
	made += g.objs
	with grab() as g:
		if "floor" in info:
			z = info["floor"]
			L.box((2.4, 2.4, 0.05), (0, 0, z - 0.025), None, name="ctx")
		if "bench" in info:
			z = info["bench"]
			L.box((1.8, 1.0, 0.06), (0.0, 0.05, z - 0.03), None, name="ctx")
		if group in ("Bellows", "Cauldron"):
			# the cauldron, its feet and the hearth's kerb, from lab_room
			s = 1.35
			prof = [(0, 0), (0.18, 0.01), (0.3, 0.08), (0.37, 0.2), (0.38, 0.31), (0.35, 0.42), (0.33, 0.46), (0.37, 0.48), (0.37, 0.51), (0.32, 0.51), (0.3, 0.46), (0.28, 0.4), (0, 0.4)]
			L.lathe([(r * s, z * s) for r, z in prof], from_room((0, 0.6, 0.5)), None, seg=32, name="ctx")
			for a in (0.3, 2.4, 4.4):
				L.tube([from_room((0.3 * s * math.cos(a), 0.6 + 0.3 * s * math.sin(a), 0.55)), from_room((0.42 * s * math.cos(a), 0.6 + 0.42 * s * math.sin(a), 0.2))], 0.02, None, seg=5, name="ctx")
			L.cyl(0.62, 0.03, from_room((0, 0.6, 0.2)), None, seg=24, name="ctx")
			for side in range(4):
				for k in range(6):
					u = -1.15 + (k + 0.5) * (2.3 / 6)
					if side < 2:
						c = (u, 0.6 + (1.15 if side == 0 else -1.15), 0.13)
						sz = (0.36, 0.3, 0.26)
					else:
						c = ((1.15 if side == 2 else -1.15), 0.6 + u, 0.13)
						sz = (0.3, 0.36, 0.26)
					L.box(sz, from_room(c), None, name="ctx")
	for o in g.objs:
		o["context"] = True
	made += g.objs
	return made


def setup_preview():
	s = bpy.context.scene
	s.render.engine = "BLENDER_WORKBENCH"
	sh = s.display.shading
	sh.light = "STUDIO"
	sh.color_type = "OBJECT"
	sh.show_shadows = True
	sh.shadow_intensity = 0.5
	sh.show_cavity = True
	sh.cavity_type = "BOTH"
	sh.show_object_outline = True
	sh.object_outline_color = (0.06, 0.04, 0.03)
	s.display.light_direction = (-0.45, -0.5, 0.74)
	s.render.resolution_x, s.render.resolution_y = 800, 600
	s.render.resolution_percentage = 100
	s.render.film_transparent = False
	s.render.image_settings.file_format = "PNG"
	s.render.image_settings.color_mode = "RGB"
	s.render.image_settings.compression = 100
	s.view_settings.view_transform = "Standard"
	w = bpy.data.worlds.new("paper")
	w.color = L.lin("efe7d6")[:3]
	s.world = w
	cam = bpy.data.objects.new("pcam", bpy.data.cameras.new("pcam"))
	s.collection.objects.link(cam)
	s.camera = cam
	cam.data.sensor_fit = "VERTICAL"
	cam.data.clip_start = 0.01
	return cam


def render_previews(infos):
	os.makedirs(PREVIEWS, exist_ok=True)
	cam = setup_preview()
	for group, info in infos.items():
		off = GROUPS[group]["offset"]
		extra = ghosts(group, info)
		place(extra, Matrix.Translation(off))
		with grab() as g:
			for pn in GROUPS[group]["pieces"]:
				for what, p in PIECES[pn]["anchors"].items():
					o = L.sphere(0.009, p + off + PIECES[pn].get("spread", Vector()), None, sub=1, name="mark")
					o["marker"] = True
		marks = g.objs
		for o in bpy.data.objects:
			if o.type == "MESH":
				mine = o.get("group") == group or o in extra or o in marks
				o.hide_render = not mine
				o.color = preview_colour(o)
		for v in info["views"]:
			name, look, dist, height, fov = v[:5]
			lk = Vector(look) + off
			if len(v) > 5:
				dx, dy = v[5]
				dirv = Vector((dx, dy, 0)).normalized()
			else:
				dirv = Vector((0, -1, 0))
			if name == "3q" and len(v) <= 5:
				dirv = Vector((-0.55, -1.0, 0)).normalized()
			cam.location = lk + dirv * dist + Vector((0, 0, height))
			L.look(cam, lk)
			cam.data.angle_y = math.radians(fov)
			bpy.context.scene.render.filepath = os.path.join(PREVIEWS, "%s_%s.png" % (group, name))
			bpy.ops.render.render(write_still=True)
			print("PREVIEW", bpy.context.scene.render.filepath)
		for o in extra + marks:
			bpy.data.objects.remove(o, do_unlink=True)
	for o in bpy.data.objects:
		if o.type == "MESH":
			o.hide_render = False
	bpy.data.objects.remove(cam, do_unlink=True)


# ------------------------------------------------------------------ joining and export
def triangulate(o):
	bm = bmesh.new()
	bm.from_mesh(o.data)
	bmesh.ops.triangulate(bm, faces=bm.faces[:], quad_method="BEAUTY", ngon_method="BEAUTY")
	bm.to_mesh(o.data)
	bm.free()


def to_unity(v):
	"""This file's station frame -> Unity's station frame."""
	return (round(v[0], 4), round(v[2], 4), round(v[1], 4))


def finish_pieces():
	stats = {}
	for pname, P in PIECES.items():
		off = GROUPS[P["group"]]["offset"]
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname]
		if not objs:
			continue
		kinds = {}
		for o in objs:
			kinds.setdefault(o.get("kind", "Ink"), []).append(o)
		root = bpy.data.objects.new(pname, None)
		bpy.context.scene.collection.objects.link(root)
		root.location = off
		root.empty_display_size = 0.1
		st = dict(group=P["group"], objects={}, anchors={})
		lo = Vector((1e9, 1e9, 1e9))
		hi = -lo
		for kind, lst in sorted(kinds.items()):
			if len(lst) > 1:
				with bpy.context.temp_override(active_object=lst[0], selected_editable_objects=lst, selected_objects=lst):
					bpy.ops.object.join()
			o = lst[0]
			o.name = "%s__%s" % (pname, kind)
			o.data.name = o.name
			o.data.transform(o.matrix_basis)
			o.matrix_basis = Matrix.Identity(4)
			o.data.transform(Matrix.Translation(-off))
			for v in o.data.vertices:
				for i in range(3):
					lo[i] = min(lo[i], v.co[i])
					hi[i] = max(hi[i], v.co[i])
			o.data.transform(EXPORT_ROT)
			triangulate(o)
			o.parent = root
			o.matrix_parent_inverse = Matrix.Identity(4)
			o.location = (0, 0, 0)
			for k in list(o.keys()):
				del o[k]
			st["objects"][o.name] = len(o.data.polygons)
		for what, p in P["anchors"].items():
			e = bpy.data.objects.new("%s__Anchor_%s" % (pname, what), None)
			bpy.context.scene.collection.objects.link(e)
			e.parent = root
			e.matrix_parent_inverse = Matrix.Identity(4)
			e.location = EXPORT_ROT @ Vector(p)
			e.empty_display_size = 0.03
			st["anchors"][e.name] = to_unity(p)
		st["tris"] = sum(st["objects"].values())
		ulo, uhi = to_unity(lo), to_unity(hi)
		st["bounds_unity"] = [ulo, uhi]
		st["size_unity"] = [round(uhi[i] - ulo[i], 3) for i in range(3)]
		if "axis" in P:
			a = P["axis"]
			au = Vector(to_unity(a))
			r = Vector(to_unity(P["handle"] - P["anchors"]["Hinge"]))
			# Unity rotates numerically like the right-hand formula: dv = angle * (axis x r)
			if au.cross(r).y < 0:
				au = -au
			st["hinge_axis_unity"] = tuple(round(c, 4) for c in au)
		stats[pname] = st
	return stats


def main():
	L.reset()
	for o in list(bpy.data.objects):
		bpy.data.objects.remove(o, do_unlink=True)
	infos = {}
	x = 0.0
	for i, (group, fn) in enumerate(BUILDERS.items()):
		if ONLY and group not in ONLY:
			continue
		info = fn()
		bpy.context.view_layer.update()
		K.finish_tags()
		U.apply_modifiers()
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("group") == group]
		amp, at = info["wob"]
		wobble(objs, amp, at, seed=i + 1)
		# bake now, in the station's own frame (only this group is visible to the bake)
		bpy.context.view_layer.update()
		hidden = [o for o in bpy.data.objects if o.type == "MESH" and o.get("group") != group and not o.hide_render]
		for o in hidden:
			o.hide_render = True
		U.bake()
		for o in hidden:
			o.hide_render = False
		if group == "Garden":
			for pn in GROUPS[group]["pieces"]:
				dx, dy = GARDEN_SPREAD[pn]
				mine = [o for o in objs if o.get("piece") == pn]
				place(mine, Matrix.Translation((dx, dy, 0)))
				PIECES[pn]["spread"] = Vector((dx, dy, 0))
		GROUPS[group]["offset"] = Vector((x, 0, 0))
		place(objs, Matrix.Translation((x, 0, 0)))
		infos[group] = info
		x += 2.5
	if PREVIEWS:
		render_previews(infos)
	# the garden's pieces each have their own origin: take the spread back out of them
	for pn, P in PIECES.items():
		if "spread" in P:
			mine = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pn]
			place(mine, Matrix.Translation(-P["spread"]))
	stats = finish_pieces()
	# lay the garden pieces out side by side in the file (their origins stay their own)
	for pn, P in PIECES.items():
		if "spread" in P and pn in bpy.data.objects:
			bpy.data.objects[pn].location += EXPORT_ROT.to_3x3() @ P["spread"]
	total = sum(s["tris"] for s in stats.values())
	print("PIECES", json.dumps({k: (v["tris"], v["size_unity"]) for k, v in stats.items()}))
	print("TOTAL TRIS", total)
	if STATS:
		os.makedirs(os.path.dirname(os.path.abspath(STATS)), exist_ok=True)
		json.dump(stats, open(STATS, "w"), indent=1)
	os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
	U.export(OUT)


main()
