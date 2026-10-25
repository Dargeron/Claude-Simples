"""Shared kit for the linocut house interiors (11_lab, 12_store, 13_greenhouse).

A scene builds geometry with lib.py inside `with tag(...)` blocks, which mark
each new object with what the print needs to know about it:

	cls      surface kind (WOOD, PLASTER, STONE ...): picks the gouge pattern
	val      how dark the thing is in itself (0 black iron .. 1 white linen)
	grain    the direction the gouge follows (default: the object's long axis)
	colour   hex colour: a living thing (plant, herb, potion) printed in colour
	glow     the living colour glows (a brew)
	glass    glassware: drawn only by the line pass, contents show through
	flame    emissive: fire, embers, candle flames (lights the warm pass)
	bright   flat paper white whatever the light (glints, frost, pages)

Then render_passes() renders, in one Blender run, the five passes the shared
post script house_print_post.py turns into the print:

	pass_shade.png   all lights, white light, grey albedo  -> indigo tone
	                 (glass is a flat pale silhouette here)
	pass_warm.png    warm lights only                      -> amber plate
	pass_across.png  16-bit: world coordinate across the gouge lines (wobbled),
	                 wrapped every WRAP metres; the lines run along
	                 each object's grain, on planes through its grain and the
	                 view direction (set_across)
	pass_along.png   16-bit: the same along the grain (for the dashes)
	pass_cls.png     surface class (cls + 0.5) / 16
	pass_colour.png  living things in flat colour, the rest held out (alpha)
	pass_lines.png   Freestyle key lines on transparent
	meta.json        moon (u, v, radius) or null for auto, tone/warm thresholds
"""
import bpy, bmesh, math, random, json, os, time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
import lib as L

DEFAULT, WOOD, PLASTER, STONE, IRON, FLOOR, SNOW, PINE, GLASS, FLAME, CLOTH, FROST, LIVING, BRASS, PAPERC, SKY = range(16)
R = random.Random(11)


# ------------------------------------------------------------------ tagging
class tag:
	"""Context manager: every object created inside gets these print tags."""

	def __init__(self, cls=DEFAULT, val=0.7, colour=None, grain=None, glass=False, flame=False, bright=False, glow=False, contents=False, lines=True):
		self.p = dict(cls=cls, val=val, colour=colour or "", grain=grain, glass=glass, flame=flame, bright=bright, glow=glow, contents=contents, lines=lines)

	def __enter__(self):
		self.before = set(o.name for o in bpy.data.objects)
		return self

	def __exit__(self, *a):
		for o in bpy.data.objects:
			if o.name in self.before or o.name.startswith("cutter") or o.type not in ("MESH",):
				continue
			if "cls" in o:
				continue
			for k, v in self.p.items():
				if k == "grain":
					continue
				o[k] = v
			if self.p["grain"] is not None:
				o["grain"] = tuple(Vector(self.p["grain"]).normalized())
		return False


def retag(objs, **kw):
	for o in objs:
		for k, v in kw.items():
			o[k] = tuple(v) if k == "grain" else v


def long_axis(o):
	"""World-space principal axis of an object's vertices (for its grain)."""
	me = o.data
	if len(me.vertices) < 3:
		return Vector((1, 0, 0))
	mw = o.matrix_world
	pts = [mw @ v.co for v in me.vertices]
	n = len(pts)
	c = sum(pts, Vector()) / n
	cov = [[0.0] * 3 for _ in range(3)]
	for p in pts:
		d = p - c
		for i in range(3):
			for j in range(3):
				cov[i][j] += d[i] * d[j]
	v = Vector((1.0, 0.31, 0.17))
	for _ in range(30):
		v = Vector([sum(cov[i][j] * v[j] for j in range(3)) for i in range(3)])
		if v.length < 1e-9:
			return Vector((1, 0, 0))
		v.normalize()
	return v


# ------------------------------------------------------------------ handy props
def jar(loc, r, h, contents_col, fill=0.6, lid="cork", neck=0.72, grain=None):
	"""A glass jar or bottle: glass shell (lines only), coloured contents, a lid."""
	x, y, z = loc
	with tag(GLASS, 0.9, glass=True):
		L.lathe([(0, 0), (r * 0.92, 0), (r, 0.04 * h + 0.01), (r, h * 0.8), (r * neck, h * 0.9), (r * neck, h), (0, h)], loc, None, seg=28, name="jar")
	if contents_col:
		with tag(LIVING, 0.6, colour=contents_col, contents=True):
			L.lathe([(0, 0), (r * 0.86, 0), (r * 0.9, h * fill * 0.15), (r * 0.9, h * fill), (0, h * fill)], (x, y, z + 0.008), None, seg=24, name="fill")
	if lid == "cork":
		with tag(WOOD, 0.55):
			L.cyl(r * neck * 0.88, h * 0.12, (x, y, z + h * 0.97), None, seg=16, r2=r * neck * 0.98, name="cork")
	elif lid == "cloth":
		with tag(CLOTH, 0.8):
			L.lathe([(0, 0), (r * neck * 1.25, 0), (r * neck * 1.1, h * 0.09), (0, h * 0.12)], (x, y, z + h * 0.96), None, seg=16, name="clothlid")
		with tag(CLOTH, 0.4):
			L.tube([(x + r * neck * math.cos(a), y + r * neck * math.sin(a), z + h * 0.95) for a in [i * 0.4 for i in range(17)]], 0.006, None, seg=4)


def flask(loc, s, contents_col, kind="round"):
	"""Potion bottles: round flask, tall bottle or squat phial."""
	x, y, z = loc
	if kind == "round":
		prof = [(0, 0), (0.07, 0), (0.11, 0.04), (0.12, 0.09), (0.1, 0.15), (0.035, 0.2), (0.03, 0.3), (0.036, 0.31), (0, 0.31)]
		fill = [(0, 0), (0.08, 0.0), (0.11, 0.05), (0.11, 0.1), (0, 0.1)]
	elif kind == "tall":
		prof = [(0, 0), (0.06, 0), (0.065, 0.02), (0.065, 0.2), (0.03, 0.25), (0.022, 0.33), (0.028, 0.34), (0, 0.34)]
		fill = [(0, 0), (0.058, 0), (0.06, 0.16), (0, 0.16)]
	else:
		prof = [(0, 0), (0.05, 0), (0.06, 0.03), (0.055, 0.08), (0.02, 0.11), (0.02, 0.15), (0, 0.15)]
		fill = [(0, 0), (0.048, 0), (0.056, 0.03), (0.05, 0.07), (0, 0.07)]
	with tag(GLASS, 0.9, glass=True):
		L.lathe([(a * s, b * s) for a, b in prof], loc, None, seg=24, name="flask")
	with tag(LIVING, 0.6, colour=contents_col, contents=True):
		L.lathe([(a * s * 0.97, b * s) for a, b in fill], (x, y, z + 0.006 * s), None, seg=20, name="potion")
	with tag(WOOD, 0.5):
		top = prof[-1][1] * s
		L.cyl(prof[-2][0] * s * 0.9, 0.04 * s, (x, y, z + top - 0.01 * s), None, seg=10, name="cork")


def candle(loc, h=0.2, r=0.03, lit=True):
	x, y, z = loc
	with tag(PAPERC, 0.92):
		o = L.lathe([(0, 0), (r, 0), (r * 1.02, h * 0.7), (r * 0.9, h), (0, h * 0.97)], loc, None, seg=14, name="candle")
		# wax runs
		for k in range(3):
			a = R.uniform(0, 6.28)
			L.tube([(x + r * math.cos(a), y + r * math.sin(a), z + h * 0.98), (x + r * 1.08 * math.cos(a), y + r * 1.08 * math.sin(a), z + h * R.uniform(0.4, 0.8))], r * 0.22, None, r_end=r * 0.3, seg=5)
	if lit:
		with tag(FLAME, 1.0, flame=True):
			L.lathe([(0, 0), (0.013, 0.012), (0.014, 0.03), (0.007, 0.055), (0, 0.075)], (x, y, z + h + 0.008), None, seg=10, name="cflame")
	return (x, y, z + h + 0.04)


def herb_bunch(top, length, colour, seed, tie_col_val=0.6, n=9, flower=None):
	"""A bunch of herbs hung head-down from a string: stems up, leaves and
	flower heads hanging. Coloured: these are plants."""
	rr = random.Random(seed)
	x, y, z = top
	with tag(CLOTH, 0.3):
		L.tube([(x, y, z), (x, y, z - 0.18)], 0.006, None, seg=4)
	tz = z - 0.18
	with tag(LIVING, 0.5, colour=colour):
		for i in range(n):
			a = rr.uniform(0, 6.28)
			sp = rr.uniform(0.03, 0.09)
			end = (x + sp * math.cos(a) * 1.6, y + sp * math.sin(a) * 1.6, tz - length * rr.uniform(0.75, 1.0))
			L.tube([(x, y, tz), (x + sp * 0.4 * math.cos(a), y + sp * 0.4 * math.sin(a), tz - length * 0.4), end], 0.005, None, seg=4, name="hstem")
			for j in range(4):
				t = 0.3 + 0.18 * j
				p = (x + (end[0] - x) * t, y + (end[1] - y) * t, tz + (end[2] - tz) * t)
				L.leaf(length * 0.22, length * 0.06, p, (0, rr.uniform(1.2, 1.9), a + rr.uniform(-0.6, 0.6)), None, name="hleaf")
	if flower:
		with tag(LIVING, 0.6, colour=flower):
			for i in range(n):
				a = rr.uniform(0, 6.28)
				sp = rr.uniform(0.03, 0.08)
				L.sphere(0.018, (x + sp * math.cos(a) * 1.5, y + sp * math.sin(a) * 1.5, tz - length * rr.uniform(0.75, 1.0)), None, sub=1, scale=(1, 1, 1.6), name="hflower")
	with tag(CLOTH, tie_col_val):
		L.cyl(0.025, 0.04, (x, y, tz - 0.03), None, seg=8, name="tie")


def flowering(base, leaf_col, flower_col, height, stems, leaf_len, seed, spread=0.25, flower="spike"):
	"""lib.plant in colour, with flower heads placed on its own stem tips
	(the same random sequence lib.plant uses)."""
	with tag(LIVING, 0.5, colour=leaf_col):
		L.plant(base, None, None, None, height=height, stems=stems, leaf_len=leaf_len, seed=seed, spread=spread)
	if not flower_col:
		return
	rr = random.Random(seed)
	b = Vector(base)
	with tag(LIVING, 0.6, colour=flower_col):
		for si in range(stems):
			lean = rr.uniform(-spread, spread)
			lean2 = rr.uniform(-spread, spread) * 0.5
			h = height * rr.uniform(0.65, 1.0)
			rr.uniform(0, 6.28)
			top = b + Vector((lean, lean2, h))
			if flower == "spike":
				for f in range(7):
					L.sphere(0.032 * height - f * 0.002 * height, top + Vector((0, 0, 0.035 * height * f)), None, sub=2, name="flower")
			else:
				L.sphere(0.06 * height, top + Vector((0, 0, 0.03 * height)), None, sub=2, scale=(1, 1, 0.7), name="flower")


def potted(loc, pr, ph, leaf_col, stem_col=None, flower_col=None, height=0.4, stems=4, leaf_len=0.12, seed=1, flower="spike", pot_val=0.62):
	"""Clay pot (printed in ink) with a living plant (in colour)."""
	x, y, z = loc
	with tag(STONE, pot_val):
		top = L.pot(loc, None, r=pr, h=ph)
	with tag(STONE, 0.25):
		L.cyl(pr * 0.88, 0.012, (x, y, z + ph * 0.86), None, seg=16, name="soil")
	flowering(top, leaf_col, flower_col, height, stems, leaf_len, seed, spread=0.25, flower=flower)


def lantern(loc, s=1.0, lit=True, hang=None):
	"""An iron lantern with horn panes and a candle; hang = z of the hook."""
	x, y, z = loc
	with tag(IRON, 0.1):
		for a in range(4):
			ang = math.pi / 4 + a * math.pi / 2
			px, py = x + 0.09 * s * math.cos(ang), y + 0.09 * s * math.sin(ang)
			L.tube([(px, py, z), (px, py, z + 0.26 * s)], 0.008 * s, None, seg=4, name="lanpost")
		L.cyl(0.11 * s, 0.025 * s, (x, y, z - 0.02 * s), None, seg=4, name="lanbase").rotation_euler.z = math.pi / 4
		L.cyl(0.12 * s, 0.1 * s, (x, y, z + 0.26 * s), None, seg=4, r2=0.02 * s, name="lanroof").rotation_euler.z = math.pi / 4
		L.tube([(x, y, z + 0.36 * s)] + [(x + 0.05 * s * math.cos(t), y, z + 0.4 * s + 0.05 * s * math.sin(t)) for t in [math.pi * k / 8 for k in range(9)]], 0.006 * s, None, seg=4, name="lanring")
		if hang:
			L.tube([(x, y, z + 0.45 * s), (x, y, hang)], 0.005, None, seg=4, name="lanchain")
	if lit:
		# horn panes glowing with the candle: they print as a block of amber with a paper heart
		with tag(FLAME, 1.0, flame=True):
			L.cyl(0.085 * s, 0.24 * s, (x, y, z + 0.01 * s), None, seg=4, name="lanpane").rotation_euler.z = math.pi / 4
		return (x, y, z + 0.16 * s)
	with tag(GLASS, 0.9, glass=True):
		L.cyl(0.085 * s, 0.24 * s, (x, y, z + 0.01 * s), None, seg=4, name="lanpane").rotation_euler.z = math.pi / 4
	return candle((x, y, z + 0.005), h=0.12 * s, r=0.025 * s, lit=lit)


# ------------------------------------------------------------------ the outside
def ground_z(x, y, base=-0.15):
	z = 0.25 * math.sin(0.21 * x + 0.6) * math.cos(0.16 * y - 0.3) + 0.18 * math.sin(0.37 * x - 0.13 * y)
	z += 0.35 * math.sin(0.09 * x + 0.05 * y)
	return base + z


def terrain(x0, x1, y0, y1, nx, ny, zf=ground_z):
	me = bpy.data.meshes.new("snow")
	bm = bmesh.new()
	vs = []
	for j in range(ny + 1):
		row = []
		for i in range(nx + 1):
			x = x0 + (x1 - x0) * i / nx
			y = y0 + (y1 - y0) * j / ny
			row.append(bm.verts.new((x, y, zf(x, y))))
		vs.append(row)
	for j in range(ny):
		for i in range(nx):
			bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
	bm.to_mesh(me)
	bm.free()
	with tag(SNOW, 1.0, grain=(1, 0, 0)):
		o = L._obj("snow", me, None, smooth=True)
	return o


def pine(x, y, h, z0=None, tiers=8, seed=0, width=0.25, snow=True, far=False):
	rr = random.Random(seed)
	z0 = ground_z(x, y) - 0.2 if z0 is None else z0
	with tag(PINE, 0.05, grain=(0, 0, 1)):
		L.cyl(0.08 * h ** 0.6, h * 0.3, (x, y, z0), None, seg=8, name="trunk")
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
		with tag(PINE, 0.05, grain=(0, 0, 1), lines=not far):
			L._obj("tier", me, None, (x, y, bot))
		if snow and t < tiers - 1:
			me = bpy.data.meshes.new("tsnow")
			bm = bmesh.new()
			ap = bm.verts.new((0, 0, (top - bot) * 0.62 + 0.05))
			rg = []
			for i in range(n):
				a = 2 * math.pi * i / n + rr.uniform(-0.1, 0.1)
				rad = r * rr.uniform(0.55, 0.8)
				rg.append(bm.verts.new((rad * math.cos(a), rad * math.sin(a), (top - bot) * 0.62 * (1 - rad / r) + 0.04 - 0.1 * r)))
			for i in range(n):
				bm.faces.new((rg[i], rg[(i + 1) % n], ap))
			bm.to_mesh(me)
			bm.free()
			with tag(SNOW, 1.0, grain=(1, 0, 0), lines=not far):
				L._obj("tsnow", me, None, (x, y, bot), smooth=True)


def forest(cx, cy, dirx, diry, depth0, depth1, width, n, seed, hmin=7, hmax=15, clear=None):
	"""Scatter pines in a band in front of a window: from depth0 to depth1
	along (dirx, diry), width across. clear: list of (x, y, r) to keep open."""
	rr = random.Random(seed)
	d = Vector((dirx, diry, 0)).normalized()
	side = Vector((-d.y, d.x, 0))
	for i in range(n):
		t = rr.uniform(depth0, depth1)
		s = rr.uniform(-width / 2, width / 2)
		p = Vector((cx, cy, 0)) + d * t + side * s
		if clear and any((p.x - a) ** 2 + (p.y - b) ** 2 < r * r for a, b, r in clear):
			continue
		far = t > depth0 + (depth1 - depth0) * 0.6
		pine(p.x, p.y, rr.uniform(hmin, hmax) * (1.25 if far else 1.0), seed=seed * 100 + i, width=rr.uniform(0.2, 0.28), far=far, tiers=8 if not far else 6)


def night_view(y0, x_range=(-60, 60), band=(48, 75), n=60, hmin=5, hmax=8, framing=(), seed=1, drop=0.04, base=0.3, y1=160):
	"""The view out of a back wall at y0 (looking +y), cut as in the snow-hut
	print: a calm snowfield falling gently away, a band of small pines on the
	horizon, and a few big framing pines nearer. Returns the ground function."""
	rr = random.Random(seed)
	def gz(x, y):
		return ground_z(x, y, base=base) * 0.6 - drop * max(0.0, y - y0 - 3)
	terrain(x_range[0] - 40, x_range[1] + 40, y0, y1, 60, 60, zf=gz)
	for (x, y, h) in framing:
		pine(x, y, h, z0=gz(x, y) - 0.2, seed=rr.randrange(1000), width=0.26)
	for i in range(n):
		x = rr.uniform(*x_range)
		y = rr.uniform(*band)
		pine(x, y, rr.uniform(hmin, hmax), z0=gz(x, y) - 0.2, seed=rr.randrange(1000), tiers=6, width=rr.uniform(0.22, 0.3), far=y > band[0] + 8)
	return gz


# ------------------------------------------------------------------ room shell
def wall_box(size, loc, cls=PLASTER, val=0.86, grain=None, openings=()):
	"""A wall slab with box openings cut through: openings are (size, loc)."""
	with tag(cls, val, grain=grain):
		w = L.box(size, loc, None, name="wall")
	for s, l in openings:
		L.cut(w, s, l)
	return w


def beam(p0, p1, w, h, val=0.3, seed=0, sag=0.0):
	"""A crooked hand-hewn beam from p0 to p1 (a box, a little twisted)."""
	rr = random.Random(seed)
	p0, p1 = Vector(p0), Vector(p1)
	d = p1 - p0
	ln = d.length
	mid = (p0 + p1) / 2 + Vector((0, 0, -sag))
	o = None
	with tag(WOOD, val, grain=tuple(d.normalized())):
		o = L.box((ln, w * rr.uniform(0.9, 1.1), h * rr.uniform(0.9, 1.1)), mid, None, name="beam")
	yaw = math.atan2(d.y, d.x)
	pitch = -math.atan2(d.z, math.hypot(d.x, d.y))
	o.rotation_euler = (rr.uniform(-0.04, 0.04), pitch + rr.uniform(-0.02, 0.02), yaw + rr.uniform(-0.025, 0.025))
	return o


def boards(x0, x1, y0, y1, z, along="y", width=0.22, val=0.55, seed=3):
	rr = random.Random(seed)
	objs = []
	with tag(FLOOR, 0.08, grain=(0, 1, 0) if along == "y" else (1, 0, 0)):
		L.box((x1 - x0, y1 - y0, 0.05), ((x0 + x1) / 2, (y0 + y1) / 2, z - 0.09), None, name="underfloor")
	if along == "y":
		x = x0
		while x < x1 - 0.01:
			w = min(width * rr.uniform(0.75, 1.25), x1 - x)
			with tag(FLOOR, val * rr.uniform(0.95, 1.05), grain=(0, 1, 0)):
				o = L.box((w - 0.012, y1 - y0, 0.06), (x + w / 2, (y0 + y1) / 2, z - 0.03 + rr.uniform(-0.006, 0.006)), None, name="board")
				o.rotation_euler = (rr.uniform(-0.003, 0.003), rr.uniform(-0.004, 0.004), 0)
			objs.append(o)
			x += w
	else:
		y = y0
		while y < y1 - 0.01:
			w = min(width * rr.uniform(0.75, 1.25), y1 - y)
			with tag(FLOOR, val * rr.uniform(0.85, 1.1), grain=(1, 0, 0)):
				o = L.box((x1 - x0, w - 0.012, 0.06), ((x0 + x1) / 2, y + w / 2, z - 0.03), None, name="board")
			objs.append(o)
			y += w
	return objs


def flagstones(x0, x1, y0, y1, z, val=0.62, seed=5, size=0.45):
	rr = random.Random(seed)
	y = y0
	while y < y1 - 0.02:
		hrow = size * rr.uniform(0.7, 1.2)
		x = x0 - rr.uniform(0, size * 0.5)
		while x < x1 - 0.02:
			w = size * rr.uniform(0.8, 1.6)
			xa, xb = max(x, x0), min(x + w, x1)
			ya, yb = y, min(y + hrow, y1)
			if xb - xa > 0.05 and yb - ya > 0.05:
				g = 0.018
				pts = [(xa + g + rr.uniform(0, 0.02), ya + g + rr.uniform(0, 0.02)), (xb - g - rr.uniform(0, 0.02), ya + g + rr.uniform(0, 0.02)),
					(xb - g - rr.uniform(0, 0.02), yb - g - rr.uniform(0, 0.02)), (xa + g + rr.uniform(0, 0.02), yb - g - rr.uniform(0, 0.02))]
				with tag(STONE, val * rr.uniform(0.8, 1.1), grain=(1, rr.uniform(-0.2, 0.2), 0)):
					o = L.poly_prism(pts, z - 0.05, z + rr.uniform(-0.008, 0.008), None, name="flag")
			x += w
		y += hrow
	with tag(STONE, 0.12):
		L.box((x1 - x0, y1 - y0, 0.04), ((x0 + x1) / 2, (y0 + y1) / 2, z - 0.06), None, name="grout")


def window(cx, cy, z0, z1, w, axis="y", depth=0.4, panes=(3, 4), val=0.3, sill=True, seed=0, glints=False, frame=0.06, muntin=0.01):
	"""Window frame and muntins in a wall opening. axis: the wall normal
	direction ('y' for a wall facing along y, 'x' for one along x)."""
	objs = []
	nx, nz = panes
	def P(u, v, dd=0.0):
		return (cx + u, cy + dd, v) if axis == "y" else (cx + dd, cy + u, v)
	with tag(WOOD, val):
		t = frame
		for u in (-w / 2, w / 2):
			L.tube([P(u, z0), P(u, z1)], t, None, seg=6, name="frame")
		for v in (z0, z1):
			L.tube([P(-w / 2, v), P(w / 2, v)], t, None, seg=6, name="frame")
		for i in range(1, nx):
			u = -w / 2 + w * i / nx
			L.tube([P(u, z0), P(u, z1)], muntin, None, seg=4, name="muntin")
		for j in range(1, nz):
			v = z0 + (z1 - z0) * j / nz
			L.tube([P(-w / 2, v), P(w / 2, v)], muntin, None, seg=4, name="muntin")
	# a couple of glints on the glass
	with tag(FROST, 1.0, bright=True, lines=False):
		rr = random.Random(seed)
		for k in range(3 if glints else 0):
			i, j = rr.randrange(nx), rr.randrange(nz)
			u0 = -w / 2 + w * (i + 0.25) / nx
			v0 = z0 + (z1 - z0) * (j + 0.2) / nz
			L.tube([P(u0, v0, -0.01), P(u0 + w / nx * 0.35, v0 + (z1 - z0) / nz * 0.45, -0.01)], 0.006, None, seg=4, name="glint")
	if sill:
		with tag(WOOD, 0.45):
			if axis == "y":
				L.box((w + 0.3, depth + 0.1, 0.07), (cx, cy - (depth / 2) * 0, z0 - 0.04), None, name="sill")
			else:
				L.box((depth + 0.1, w + 0.3, 0.07), (cx, cy, z0 - 0.04), None, name="sill")


def winter_glass(cx, cy, z0, z1, w, axis="y", panes=(3, 4), out=0.25, seed=0, frost=0.5):
	"""Frost feathers creeping in from the pane corners (paper white), snow
	heaped on the outer sill, icicles hanging outside the head."""
	rr = random.Random(seed)
	nx, nz = panes
	def P(u, v, dd=0.0):
		return (cx + u, cy + dd, v) if axis == "y" else (cx + dd, cy + u, v)
	with tag(FROST, 1.0, bright=True, lines=False):
		for i in range(nx):
			for j in range(nz):
				if rr.random() > frost * (1.6 - j / max(1, nz - 1)):
					continue
				u0 = -w / 2 + w * i / nx
				u1 = u0 + w / nx
				v0 = z0 + (z1 - z0) * j / nz
				for corner in (0, 1):
					cu = u0 + 0.015 if corner == 0 else u1 - 0.015
					sg = 1 if corner == 0 else -1
					for f in range(rr.randrange(2, 5)):
						ln = rr.uniform(0.04, 0.12) * (w / nx / 0.3)
						ang = rr.uniform(0.2, 1.35)
						base = (cu, v0 + 0.012 + rr.uniform(0, 0.02))
						tip = (cu + sg * ln * math.cos(ang), base[1] + ln * math.sin(ang))
						L.tube([P(base[0], base[1], 0.02), P(tip[0], tip[1], 0.02)], 0.009, None, r_end=0.002, seg=4, name="frost")
						for b_ in range(2):
							t = (b_ + 1) / 3
							q = (base[0] + (tip[0] - base[0]) * t, base[1] + (tip[1] - base[1]) * t)
							L.tube([P(q[0], q[1], 0.02), P(q[0] + sg * 0.025, q[1] + 0.03, 0.02)], 0.004, None, r_end=0.001, seg=4, name="frost")
		# a fringe of rime along the bottom of each pane, ragged on top
		for i in range(nx):
			u0 = -w / 2 + w * i / nx + 0.012
			u1 = u0 + w / nx - 0.024
			for j in range(nz):
				if rr.random() > frost * (1.5 - j / max(1, nz - 1)):
					continue
				v0 = z0 + (z1 - z0) * j / nz + 0.012
				hmax = (z1 - z0) / nz * rr.uniform(0.12, 0.3)
				n = 10
				top = [(u0 + (u1 - u0) * k / n, v0 + hmax * (0.35 + 0.65 * abs(math.sin(k * 1.7 + i + j))) * rr.uniform(0.5, 1.0)) for k in range(n + 1)]
				me = bpy.data.meshes.new("rime")
				bm = bmesh.new()
				vs = [bm.verts.new(P(u, v, 0.021)) for (u, v) in [(u1, v0), (u0, v0)] + top]
				bm.faces.new(vs)
				bm.to_mesh(me)
				bm.free()
				L._obj("rime", me, None)
	with tag(SNOW, 1.0, grain=(1, 0, 0) if axis == "y" else (0, 1, 0)):
		pts = [P(-w / 2 - 0.05 + (w + 0.1) * k / 12, z0 + 0.03 + 0.03 * math.sin(k * 1.3) ** 2, out) for k in range(13)]
		L.tube(pts, 0.06, None, seg=8, name="sillsnow")
	with tag(FROST, 1.0, bright=True):
		for k in range(9):
			u = -w / 2 + w * (k + rr.uniform(0.1, 0.9)) / 9
			ln = rr.uniform(0.06, 0.25)
			L.cyl(0.018, ln, P(u, z1 + 0.02, out), None, seg=6, r2=0.0, rot=(math.pi, 0, 0), name="icicle")


# ------------------------------------------------------------------ passes
def _nodes(name):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	return m, nt, nt.nodes.new("ShaderNodeOutputMaterial")


def _attr(nt, name):
	a = nt.nodes.new("ShaderNodeAttribute")
	a.attribute_type = "OBJECT"
	a.attribute_name = name
	return a


def mat_shade():
	m, nt, out = _nodes("shade")
	a = _attr(nt, "val")
	d = nt.nodes.new("ShaderNodeBsdfDiffuse")
	nt.links.new(a.outputs["Fac"], d.inputs["Color"])
	nt.links.new(d.outputs[0], out.inputs["Surface"])
	return m


def mat_flat(v, name):
	return L.emit((v, v, v), 1.0, name=name)


# world-space wobble of the gouge lines per class: (amplitude m, freq along /m, freq across /m)
WOB = {WOOD: (0.02, 1.0, 7.0), FLOOR: (0.012, 0.8, 6.0), PLASTER: (0.016, 1.3, 2.2), STONE: (0.004, 6.0, 6.0),
	SNOW: (0.06, 0.15, 0.6), PINE: (0.02, 1.0, 2.0), CLOTH: (0.002, 10.0, 10.0), LIVING: (0.002, 8.0, 8.0)}


def _math(nt, op, a, b=None):
	n = nt.nodes.new("ShaderNodeMath")
	n.operation = op
	for i, x in enumerate((a, b)):
		if x is None:
			continue
		if isinstance(x, (int, float)):
			n.inputs[i].default_value = float(x)
		else:
			nt.links.new(x, n.inputs[i])
	return n.outputs[0]


WRAP = 0.512     # metres: coordinate passes wrap here (EEVEE buffers are half floats)


def mat_coord(which):
	"""Emission grey = a world coordinate in 0.25 mm units, wrapped every
	WRAP metres into 0..1, for a 16-bit pass. which: 'across' (the gouge lines
	run along the grain; this counts across them, wobbled) or 'along'."""
	m, nt, out = _nodes("coord_" + which)
	geo = nt.nodes.new("ShaderNodeNewGeometry")
	ac = _attr(nt, "across")
	gr = _attr(nt, "grain")
	dot_a = nt.nodes.new("ShaderNodeVectorMath")
	dot_a.operation = "DOT_PRODUCT"
	nt.links.new(geo.outputs["Position"], dot_a.inputs[0])
	nt.links.new(ac.outputs["Vector"], dot_a.inputs[1])
	dot_g = nt.nodes.new("ShaderNodeVectorMath")
	dot_g.operation = "DOT_PRODUCT"
	nt.links.new(geo.outputs["Position"], dot_g.inputs[0])
	nt.links.new(gr.outputs["Vector"], dot_g.inputs[1])
	A, G = dot_a.outputs["Value"], dot_g.outputs["Value"]
	if which == "across":
		fa, fc, amp = _attr(nt, "wob_fa"), _attr(nt, "wob_fc"), _attr(nt, "wob_amp")
		comb = nt.nodes.new("ShaderNodeCombineXYZ")
		nt.links.new(_math(nt, "MULTIPLY", G, fa.outputs["Fac"]), comb.inputs[0])
		nt.links.new(_math(nt, "MULTIPLY", A, fc.outputs["Fac"]), comb.inputs[1])
		nz = nt.nodes.new("ShaderNodeTexNoise")
		nz.inputs["Scale"].default_value = 1.0
		nz.inputs["Detail"].default_value = 3.0
		nt.links.new(comb.outputs[0], nz.inputs["Vector"])
		w = _math(nt, "MULTIPLY", _math(nt, "SUBTRACT", nz.outputs["Fac"], 0.5), amp.outputs["Fac"])
		v = _math(nt, "ADD", A, _math(nt, "MULTIPLY", w, 2.0))
	else:
		v = G
	v = _math(nt, "FRACT", _math(nt, "MULTIPLY", v, 1.0 / WRAP))
	e = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(v, e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def mat_cls():
	m, nt, out = _nodes("cls")
	cl = _attr(nt, "cls")
	e = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(_math(nt, "DIVIDE", _math(nt, "ADD", cl.outputs["Fac"], 0.5), 16.0), e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def set_across(cam_pos):
	"""Each object's gouge lines are planes containing its grain and the view
	direction to it: they print as lines along the grain on every face."""
	cam_pos = Vector(cam_pos)
	for o in bpy.data.objects:
		if o.type != "MESH" or o.name.startswith("cutter"):
			continue
		g = Vector(o["grain"]).normalized()
		me = o.data
		if len(me.vertices):
			c = o.matrix_world @ (sum((v.co for v in me.vertices), Vector()) / len(me.vertices))
		else:
			c = o.matrix_world.translation
		a = g.cross(c - cam_pos)
		if a.length < 1e-4:
			a = g.cross(Vector((0, 0, 1)))
			if a.length < 1e-4:
				a = g.cross(Vector((1, 0, 0)))
		o["across"] = tuple(a.normalized())
		amp, fa, fc = WOB.get(o["cls"], (0.004, 3.0, 3.0))
		o["wob_amp"], o["wob_fa"], o["wob_fc"] = amp, fa, fc


def mat_holdout():
	m, nt, out = _nodes("holdout")
	h = nt.nodes.new("ShaderNodeHoldout")
	nt.links.new(h.outputs[0], out.inputs["Surface"])
	return m


_colour_cache = {}


def mat_colour(hexs, glow=False):
	k = (hexs, glow)
	if k not in _colour_cache:
		if glow:
			_colour_cache[k] = L.emit(hexs, 1.0, name="glow_" + hexs)
		else:
			_colour_cache[k] = L.toon(hexs, stops=[(0.0, (0.72, 0.7, 0.8)), (0.18, (1.0, 1.0, 1.0))], interp="CONSTANT", name="col_" + hexs)
	return _colour_cache[k]


def light(kind, *a, warm=False, reach=None, **kw):
	"""Make a light with lib and remember whether it is warm. reach: a
	cut-off distance in metres, so a candle makes a small pool and the fire
	a bigger one, rather than all of them washing the whole room."""
	f = dict(point=L.point, spot=L.spot, area=L.area, sun=L.sun)[kind]
	o = f(*a, **kw)
	if reach:
		o.data.use_custom_distance = True
		o.data.cutoff_distance = reach
	o["warm"] = warm
	o["e"] = o.data.energy
	o.data.color = (1, 1, 1)
	return o


def moon_from_screen(u, v, dist=150.0):
	"""World point behind the image point (u, v) (0..1, v from the top)."""
	s = bpy.context.scene
	cam = s.camera
	fr = cam.data.view_frame(scene=s)
	# view_frame corners: top-right, bottom-right, bottom-left, top-left (camera space)
	tr, br, bl, tl = fr
	p = tl + (tr - tl) * u + (bl - tl) * v
	d = (cam.matrix_world.to_3x3() @ p).normalized()
	return cam.matrix_world.translation + d * dist


def finish_tags():
	for o in bpy.data.objects:
		if o.type != "MESH":
			continue
		if o.name.startswith("cutter"):
			continue
		if "cls" not in o:
			o["cls"] = DEFAULT
			o["val"] = 0.7
			o["colour"] = ""
			for k in ("glass", "flame", "bright", "glow", "contents"):
				o[k] = False
			o["lines"] = True
		if "grain" not in o:
			o["grain"] = tuple(long_axis(o))
		o["cls"] = int(o["cls"])
		o["val"] = float(o["val"])


def _set_mats(fn):
	for o in bpy.data.objects:
		if o.type != "MESH" or o.name.startswith("cutter"):
			continue
		m = fn(o)
		o.data.materials.clear()
		o.data.materials.append(m)


def _glass_visible(vis):
	for o in bpy.data.objects:
		if o.type == "MESH" and o.get("glass"):
			o.hide_render = not vis


def _lights(mode):
	for o in bpy.data.objects:
		if o.type != "LIGHT" or "e" not in o:
			continue
		if mode == "all":
			o.data.energy = o["e"]
		elif mode == "warm":
			o.data.energy = o["e"] if o["warm"] else 0.0
		else:
			o.data.energy = 0.0


def render_passes(outdir, width, moon=None, ambient=0.05, samples=24, passes=None, line_thick=1.5, meta=None):
	"""Render every pass into outdir. moon = (u, v, radius as a fraction of
	the image width), placed by the scene where a window shows sky."""
	os.makedirs(outdir, exist_ok=True)
	finish_tags()
	# the outside receives the moon but casts no shadow into the house
	for o in bpy.data.objects:
		if o.type == "MESH" and (o.get("cls") in (SNOW, PINE) or o.get("flame")):
			o.visible_shadow = False
	s = bpy.context.scene
	s.render.resolution_x = width
	s.render.resolution_y = int(round(width / 1.6))
	s.render.image_settings.file_format = "PNG"
	s.render.image_settings.color_mode = "RGBA"
	s.render.film_transparent = True
	s.render.engine = "BLENDER_EEVEE_NEXT"
	s.eevee.taa_render_samples = samples
	s.eevee.shadow_ray_count = 2
	s.eevee.shadow_step_count = 8
	s.view_settings.view_transform = "Standard"
	s.view_settings.look = "None"
	w = bpy.data.worlds.new("w")
	s.world = w
	w.use_nodes = True
	bg = w.node_tree.nodes["Background"]
	bg.inputs["Color"].default_value = (1, 1, 1, 1)
	md = {"moon": moon, "width": width, "wrap": WRAP}
	md.update(meta or {})
	json.dump(md, open(os.path.join(outdir, "meta.json"), "w"))
	# collections for the line sets
	cont = [o for o in bpy.data.objects if o.type == "MESH" and o.get("contents")]
	excl = [o for o in bpy.data.objects if o.type == "MESH" and (o.get("contents") or not o.get("lines", True))]
	for name, objs in (("contents", cont), ("excl", excl)):
		if objs:
			c = bpy.data.collections.new(name)
			s.collection.children.link(c)
			for o in objs:
				c.objects.link(o)

	set_across(s.camera.location)
	shade, hold = mat_shade(), mat_holdout()
	m_across, m_along, m_cls = mat_coord("across"), mat_coord("along"), mat_cls()
	fl1, fl0, white = mat_flat(1.0, "flat1"), mat_flat(0.0, "flat0"), mat_flat(1.0, "white")
	glassm = mat_flat(0.3, "glassflat")
	warmd = L.emit((1, 1, 1), 1.0, name="dummy")
	m_wd, nt_wd, out_wd = _nodes("warmdiff")
	d_ = nt_wd.nodes.new("ShaderNodeBsdfDiffuse")
	d_.inputs["Color"].default_value = (0.8, 0.8, 0.8, 1)
	nt_wd.links.new(d_.outputs[0], out_wd.inputs["Surface"])
	todo = passes or (os.environ["HOUSE_PASSES"].split(",") if os.environ.get("HOUSE_PASSES") else ["shade", "warm", "across", "along", "cls", "colour", "lines"])
	times = {}
	for p in todo:
		t0 = time.time()
		s.render.use_freestyle = False
		s.eevee.taa_render_samples = samples
		s.render.filter_size = 1.5
		s.view_settings.view_transform = "Standard"
		s.render.image_settings.color_mode = "RGBA"
		s.render.image_settings.color_depth = "8"
		if p == "shade":
			# glass prints as a pale, uncut silhouette; the tint of its contents goes over it
			_glass_visible(True)
			_lights("all")
			bg.inputs["Strength"].default_value = ambient
			_set_mats(lambda o: fl1 if (o.get("flame") or o.get("bright")) else (glassm if o.get("glass") else shade))
		elif p == "warm":
			_glass_visible(False)
			_lights("warm")
			bg.inputs["Strength"].default_value = 0.0
			_set_mats(lambda o: fl1 if o.get("flame") else (fl0 if o["cls"] in (SNOW, PINE) else m_wd))
		elif p in ("across", "along", "cls"):
			_glass_visible(True)
			s.eevee.taa_render_samples = 1
			s.render.filter_size = 0.0
			s.view_settings.view_transform = "Raw"
			s.render.image_settings.color_mode = "BW"
			s.render.image_settings.color_depth = "16" if p != "cls" else "8"
			mm = dict(across=m_across, along=m_along, cls=m_cls)[p]
			_set_mats(lambda o: mm)
		elif p == "colour":
			_glass_visible(False)
			_lights("all")
			bg.inputs["Strength"].default_value = ambient
			_set_mats(lambda o: mat_colour(o["colour"], o.get("glow")) if o.get("colour") else hold)
		elif p == "lines":
			_glass_visible(True)
			_set_mats(lambda o: white)
			s.render.film_transparent = True
			s.render.use_freestyle = True
			s.render.line_thickness_mode = "RELATIVE"
			s.render.line_thickness = line_thick
			fs = bpy.context.view_layer.freestyle_settings
			fs.crease_angle = math.radians(130)
			fs.use_culling = False
			ls = fs.linesets[0]
			ls.select_by_visibility = True
			ls.visibility = "VISIBLE"
			ls.select_silhouette = ls.select_border = ls.select_crease = True
			ls.select_external_contour = True
			if bpy.data.collections.get("excl"):
				ls.select_by_collection = True
				ls.collection = bpy.data.collections["excl"]
				ls.collection_negation = "EXCLUSIVE"
			ls.linestyle.color = (0, 0, 0)
			ls.linestyle.thickness = 1.0
			if bpy.data.collections.get("contents"):
				if len(fs.linesets) < 2:
					l2 = fs.linesets.new("contents")
				l2 = fs.linesets[1]
				l2.select_by_visibility = True
				l2.visibility = "RANGE"
				l2.qi_start, l2.qi_end = 0, 2
				l2.select_silhouette = l2.select_border = True
				l2.select_crease = False
				l2.select_by_collection = True
				l2.collection = bpy.data.collections["contents"]
				l2.collection_negation = "INCLUSIVE"
				l2.linestyle = ls.linestyle
		s.render.filepath = os.path.join(outdir, "pass_%s.png" % p)
		bpy.ops.render.render(write_still=True)
		times[p] = time.time() - t0
		print("PASS", p, "%.1fs" % times[p])
	print("PASSES DONE", {k: round(v, 1) for k, v in times.items()}, "total %.1fs" % sum(times.values()))
