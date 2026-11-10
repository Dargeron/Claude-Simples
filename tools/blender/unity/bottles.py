"""Eight hand-blown apothecary bottles for the dresser by the door, for the Unity
game to stand in place of the one round flask Bottle.cs builds in code.

	xvfb-run -a blender -b --factory-startup --python tools/blender/unity/bottles.py -- <out.fbx>

	BOTTLES_PREVIEWS=<dir>   also renders preview PNGs (a contact sheet with the
	                         contents tinted, a shelf of twelve at the game's spacing)
	BOTTLES_STATS=<file>     writes the names, triangle counts, heights and radii as JSON

The bottles (N, then what it is):
	0  a squat round flask, a plain cork, a label pasted on its belly
	1  a tall narrow phial, its cork dabbed with sealing wax, a label pasted on
	2  a square case bottle, a parchment cover tied over its mouth, a label on its face
	3  a gourd, corked, a tag tied round its waist and lying on its lower bulb
	4  a flattened pilgrim flask with two lugs and a cord through them, a label on its face
	5  a bulbous flask with a long crooked neck, a tag tied round the neck
	6  a small stoneware jar, half glazed, a stoneware stopper, a tag tied at its neck;
	   no glass: the potion shows as a run down from its lip (and fills it, unseen)
	7  an onion bottle with a string rim, its cork and lip dipped in wax, a label pasted on

Each bottle is an empty Bottle<N> whose origin is the centre of its base, standing
on the shelf, with one mesh per material kind under it:
	Bottle<N>__Glass      the glass, one closed shell (Bottle6 has none)
	Bottle<N>__Ink        stopper, label, string, tag (and Bottle6's stoneware)
	Bottle<N>__Contents   the potion (Living kind, neutral b0b0b0: the game recolours it)

Coordinates. Each bottle is modelled with its base at the origin, Blender +Z up and
its label toward Blender -Y. Just before export every bottle is turned half round
about Z, about its own origin, as apparatus.py turns its pieces: in the FBX the labels
face Blender +Y, and in Unity a point modelled at (x, y, z) here lands at (x, z, y)
in the bottle's own frame. So the label faces Unity local -z: with no rotation on the
dresser (on the south wall, at Unity z 3.56, the wall at z 4) it faces the room.

Nothing here is quite true: each bottle leans a little, its belly is lumpy, its neck
crooked, its label askew. All of it is seeded, so every build is the same.
"""
import bpy, bmesh, json, math, os, random, sys
import numpy as np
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
OUT = ARGS[0] if ARGS else os.path.join(REPO, "art", "staging", "bottles", "Bottles.fbx")
PREVIEWS = os.environ.get("BOTTLES_PREVIEWS")
STATS = os.environ.get("BOTTLES_STATS")

EXPORT_ROT = Matrix.Rotation(math.pi, 4, "Z")   # the half turn: label from Blender -Y to +Y
NEUTRAL = "b0b0b0"                              # the contents' tint; the game recolours it
FRONT = -math.pi / 2                            # the label's side: Blender -Y
SPACING = 0.2                                   # how far apart the bottles stand in the file (means nothing)
BUDGET = 600

# tones (0 black .. 1 paper)
GLASSV, CORK, PAPER, TAGV, STRING, WAX, STONEP, GLAZE, STOPPER, PARCH = 0.9, 0.52, 0.93, 0.9, 0.3, 0.16, 0.64, 0.24, 0.5, 0.8


# ------------------------------------------------------------------ bookkeeping (as apparatus.py)
PIECES = {}     # Bottle<N> -> dict(body, info)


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
	"""Everything made inside belongs to the bottle `name`."""

	def __init__(self, name):
		self.name = name
		PIECES.setdefault(name, {})

	def __exit__(self, *a):
		super().__exit__(*a)
		for o in self.objs:
			o["piece"] = self.name
		return False


def smoothstep(a, b, x):
	t = min(1.0, max(0.0, (x - a) / (b - a)))
	return t * t * (3 - 2 * t)


def keyed(keys, z):
	"""Linear interpolation in [(z, value), ...]."""
	if z <= keys[0][0]:
		return keys[0][1]
	for (z0, v0), (z1, v1) in zip(keys, keys[1:]):
		if z <= z1:
			return v0 + (v1 - v0) * (z - z0) / (z1 - z0)
	return keys[-1][1]


# ------------------------------------------------------------------ a bottle's body
class Body:
	"""A bottle's outer surface: a profile [(r, z), ...] turned round the axis, its
	sections shaped (round, squared or flattened), then pushed about by the hand:
	a lean, a crooked neck, a lumpy belly. Everything coaxial with the bottle (the
	glass, the potion, a cork, a string round the neck) is made through point(), so
	it all leans and bulges together and the potion stays inside the glass."""

	def __init__(self, prof, seg=12, seed=0, square=None, aspect=None, lean=0.02, bend=0.0, zneck=1.0, harm=0.025):
		self.prof, self.seg = prof, seg
		self.square = square          # (n, z full square below, z round above)
		self.aspect = aspect          # [(z, y/x), ...] for a flattened body
		self.zneck = zneck
		rr = random.Random(seed)
		a = rr.uniform(0, 2 * math.pi)
		self.lean = Vector((math.cos(a), math.sin(a))) * lean
		a = rr.uniform(0, 2 * math.pi)
		self.bend = Vector((math.cos(a), math.sin(a))) * bend
		self.h = [(harm * rr.uniform(0.6, 1.0), rr.uniform(0, 6.28)), (harm * rr.uniform(0.3, 0.7), rr.uniform(0, 6.28))]
		self.zph = rr.uniform(0, 6.28)
		self.nseed = Vector((rr.uniform(0, 50), rr.uniform(0, 50), rr.uniform(0, 50)))
		self.harm = harm
		self.top = max(z for r, z in prof)

	# the shape of a section, before the hand
	def n_at(self, z):
		if not self.square:
			return 2.0
		n, z0, z1 = self.square
		return 2.0 + (n - 2.0) * (1.0 - smoothstep(z0, z1, z))

	def asp(self, z):
		return keyed(self.aspect, z) if self.aspect else 1.0

	def shape(self, th, z):
		c, s = math.cos(th), math.sin(th)
		e = 2.0 / self.n_at(z)
		return math.copysign(abs(c) ** e, c), math.copysign(abs(s) ** e, s) * self.asp(z)

	# the hand
	def scale(self, th, z):
		env = (1.0 + 0.5 * math.sin(z * 55 + self.zph)) * (1.0 - 0.75 * smoothstep(self.zneck - 0.012, self.zneck + 0.008, z))
		k = 1.0
		for i, (a, ph) in enumerate(self.h):
			k += a * env * math.cos((i + 2) * th + ph)
		k += self.harm * 0.4 * env * noise.noise(Vector((math.cos(th) * 1.3, math.sin(th) * 1.3, z * 30)) + self.nseed)
		return k

	def offset(self, z):
		d = self.lean * z
		if z > self.zneck:
			d = d + self.bend * ((z - self.zneck) / 0.05) ** 2
		return d

	def point(self, r, th, z):
		sx, sy = self.shape(th, z)
		k = self.scale(th, z)
		d = self.offset(z)
		return Vector((r * sx * k + d.x, r * sy * k + d.y, z))

	def axis(self, z):
		d = self.offset(z)
		return Vector((d.x, d.y, z))

	def R(self, z):
		"""The outer radius at height z (the first crossing, going up the outside)."""
		for (r0, z0), (r1, z1) in zip(self.prof, self.prof[1:]):
			if z0 <= z <= z1 and z1 > z0:
				return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
		return self.prof[-2][0] if z > self.top else self.prof[1][0]

	def surf(self, th, z):
		return self.point(self.R(z), th, z)

	def normal(self, th, z):
		e = 1e-4
		a = self.surf(th + e, z) - self.surf(th - e, z)
		b = self.surf(th, z + e) - self.surf(th, z - e)
		n = a.cross(b)
		p = self.surf(th, z) - self.axis(z)
		if n.dot(p) < 0:
			n = -n
		return n.normalized()

	def walk(self, th, z, s):
		"""The angle reached by walking s metres round the surface from th at height z
		(the superellipse's parameter runs unevenly, so measure, don't divide)."""
		step = 0.002 if s >= 0 else -0.002
		p = self.surf(th, z)
		gone = 0.0
		for _ in range(4000):
			q = self.surf(th + step, z)
			d = (q - p).length
			if gone + d >= abs(s):
				return th + step * (abs(s) - gone) / d
			gone += d
			th += step
			p = q
		return th

	def clearance(self, p):
		"""Roughly how far p is outside the surface (metres, < 0 inside)."""
		z = p.z
		if z < 0 or z > self.top:
			return 1.0
		d = self.offset(z)
		x, y = p.x - d.x, p.y - d.y
		a = self.asp(z)
		n = self.n_at(z)
		y /= a
		# the section's own angle (the superellipse's parameter)
		th = math.atan2(math.copysign(abs(y) ** (n / 2), y), math.copysign(abs(x) ** (n / 2), x))
		k = self.scale(th, z)
		x, y = x / k, y / k
		R = self.R(z)
		f = (abs(x) / R) ** n + (abs(y) / R) ** n
		return (f ** (1.0 / n) - 1.0) * R * k * min(1.0, a * 1.5)


# ------------------------------------------------------------------ geometry
def turn(body, prof, name, seg=None, phase=0.0, jit=None, smooth=50.0):
	"""Turn a coaxial profile [(r, z), ...] round the bottle's axis, through body.point.
	`jit(i, k, v)` may nudge vertex k of ring i (a lip, a drip, a fold)."""
	seg = seg or body.seg
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rings = []
	for i, (r, z) in enumerate(prof):
		if r < 1e-6:
			rings.append([bm.verts.new(body.axis(z))])
		else:
			ring = []
			for k in range(seg):
				th = phase + 2 * math.pi * k / seg
				v = body.point(r, th, z)
				if jit:
					v = jit(i, k, v, th)
				ring.append(bm.verts.new(v))
			rings.append(ring)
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
	return L._obj(name, me, None, smooth=True, sharp=smooth)


def loop(pts, r, seg=3, name="string"):
	"""A closed cord through the points (no caps)."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	pts = [Vector(p) for p in pts]
	n = len(pts)
	rings = []
	for k, p in enumerate(pts):
		t = (pts[(k + 1) % n] - pts[k - 1]).normalized()
		side = t.cross(Vector((0, 0, 1)))
		if side.length < 1e-4:
			side = t.cross(Vector((1, 0, 0)))
		side.normalize()
		up = side.cross(t).normalized()
		rings.append([bm.verts.new(p + (side * math.cos(2 * math.pi * i / seg) + up * math.sin(2 * math.pi * i / seg)) * r) for i in range(seg)])
	for k in range(n):
		a, b = rings[k], rings[(k + 1) % n]
		for i in range(seg):
			j = (i + 1) % seg
			bm.faces.new((a[i], a[j], b[j], b[i]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, smooth=True)


def stud(r, loc, name="knot"):
	"""A knot: an octahedron, too small to need more."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	vs = [bm.verts.new(v) for v in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r * 0.8), (0, 0, -r * 0.8))]
	for a, b in ((0, 2), (2, 1), (1, 3), (3, 0)):
		bm.faces.new((vs[a], vs[b], vs[4]))
		bm.faces.new((vs[b], vs[a], vs[5]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, loc)


def slab(front, back, nu, nv, name):
	"""A thin closed sheet from two (nu+1) x (nv+1) grids of points (row-major)."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	F = [bm.verts.new(p) for p in front]
	B = [bm.verts.new(p) for p in back]
	idx = lambda i, j: j * (nu + 1) + i
	for j in range(nv):
		for i in range(nu):
			a, b, c, d = idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)
			# triangles, split the same way front and back, so the back never shows through
			for t in ((a, b, c), (a, c, d)):
				bm.faces.new([F[k] for k in t])
				bm.faces.new([B[k] for k in reversed(t)])
	edge = [idx(i, 0) for i in range(nu)] + [idx(nu, j) for j in range(nv)] + [idx(i, nv) for i in range(nu, 0, -1)] + [idx(0, j) for j in range(nv, 0, -1)]
	for a, b in zip(edge, edge[1:] + edge[:1]):
		bm.faces.new((F[a], F[b], B[b], B[a]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None)


def prism(outline, frame_pt, u, v, nrm, thick, name):
	"""A flat card: outline [(s, t), ...] counter-clockwise in the plane (u, v) at frame_pt."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	F = [bm.verts.new(frame_pt + u * s + v * t + nrm * (thick / 2)) for s, t in outline]
	B = [bm.verts.new(frame_pt + u * s + v * t - nrm * (thick / 2)) for s, t in outline]
	bm.faces.new(F)
	bm.faces.new(list(reversed(B)))
	n = len(outline)
	for i in range(n):
		j = (i + 1) % n
		bm.faces.new((F[j], F[i], B[i], B[j]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None)


# ------------------------------------------------------------------ the parts every bottle is made of
def glass(body, name="flask_glass", lip_from=None, seed=0):
	"""The glass: one closed shell, its lip a little uneven."""
	rr = random.Random(seed)
	jit = None
	if lip_from is not None:
		def jit(i, k, v, th):
			if v.z >= lip_from:
				c = body.axis(v.z)
				d = Vector((v.x - c.x, v.y - c.y, 0))
				return v + d * rr.uniform(-0.025, 0.025) + Vector((0, 0, rr.uniform(-0.0004, 0.0004)))
			return v
	with tag(K.GLASS, GLASSV, glass=True):
		return turn(body, body.prof, name, jit=jit)


def contents(body, zb, zf, inset, seg=None, levels=None, name="fill_potion"):
	"""The potion: from zb (above the thick glass base) up to its surface at zf, `inset`
	inside the glass. Its rings sit at the glass's own heights (where the glass turns
	inward, a waist, it must), so it follows the glass and stays inside it."""
	zs = levels if levels is not None else [z for r, z in body.prof if zb < z < zf and r > 0]
	zs = [zb] + sorted(zs) + [zf]
	prof = [(0, zb)] + [(body.R(z) - inset, z) for z in zs] + [(0, zf)]
	with tag(K.LIVING, 0.6, colour=NEUTRAL, contents=True):
		o = turn(body, prof, name, seg=seg)
	PIECES[cur]["fill"] = (zb, zf)
	return o


def cork(body, zlip, r_in, r_top, below=0.012, above=0.012, seed=0, tilt=0.07, seg=8, bevel=True, name="cork"):
	"""A cork pushed into the neck, its top above the lip a little crooked."""
	rr = random.Random(seed)
	z0, z1 = zlip - below, zlip + above
	prof = [(0, z0), (r_in, z0), (r_top, z1 - (0.0018 if bevel else 0))]
	if bevel:
		prof.append((r_top * 0.86, z1))
	prof.append((0, z1 + 0.0004))
	def jit(i, k, v, th):
		if i >= 2:
			return v + Vector((rr.uniform(-1, 1) * 0.0005, rr.uniform(-1, 1) * 0.0005, rr.uniform(-1, 1) * 0.0006))
		return v
	with tag(K.WOOD, CORK, grain=(0, 0, 1)):
		o = turn(body, prof, name, seg=seg, phase=rr.uniform(0, 1), jit=jit, smooth=35)
	a = rr.uniform(0, 2 * math.pi)
	pivot = body.axis(zlip)
	M = Matrix.Translation(pivot) @ Matrix.Rotation(tilt, 4, Vector((math.cos(a), math.sin(a), 0))) @ Matrix.Translation(-pivot)
	o.data.transform(M)
	return o, z1


def pasted(body, zc, w, h, nu, nv, tilt=0.0, out=0.0013, thick=0.0008, seed=0, th=FRONT, name="label"):
	"""A paper label pasted on the glass, following it, a little askew, its edges torn."""
	rr = random.Random(seed)
	grid = []
	ct, st = math.cos(tilt), math.sin(tilt)
	for j in range(nv + 1):
		for i in range(nu + 1):
			s = (i / nu - 0.5) * w
			t = (j / nv - 0.5) * h
			s, t = s * ct - t * st, s * st + t * ct
			if i in (0, nu) or j in (0, nv):
				s += rr.uniform(-1, 1) * 0.0009
				t += rr.uniform(-1, 1) * 0.0009
			z = zc + t
			a = body.walk(th, z, s)
			grid.append((body.surf(a, z), body.normal(a, z)))
	idx = lambda i, j: j * (nu + 1) + i
	for _ in range(4):
		back = [p + n * (out - thick) for p, n in grid]
		# where the paper's flat triangles could dip into a bulging glass: their edges and middles
		probe = list(back)
		for j in range(nv):
			for i in range(nu):
				a, b, c, d = (back[k] for k in (idx(i, j), idx(i + 1, j), idx(i + 1, j + 1), idx(i, j + 1)))
				probe += [(a + b) / 2, (a + c) / 2, (a + d) / 2, (b + c) / 2, (c + d) / 2, (a + b + c) / 3, (a + c + d) / 3]
		worst = min(body.clearance(q) for q in probe)
		if worst >= 0.0003:
			break
		out += 0.0003 - worst
	front = [p + n * out for p, n in grid]
	with tag(K.PAPERC, PAPER, grain=(1, 0, 0)):
		o = slab(front, back, nu, nv, name)
	return o


def neck_string(body, z, r_str=0.0011, n=8, th=FRONT, at=None, dip=0.0018, name="string"):
	"""A cord tied round the neck (or the waist), dipping a little to its knot at the front.
	Returns the cord and the knot's place."""
	pts = []
	sag = 1.0 / math.cos(math.pi / n) - 1.0      # how far a straight run between two points dips toward the axis
	for k in range(n):
		a = th + 2 * math.pi * k / n
		f = max(0.0, math.cos(a - th)) ** 3
		zz = z - dip * f
		if at is None:
			q = body.surf(a, zz)
			p = q + body.normal(a, zz) * (r_str * 0.9 + (q - body.axis(zz)).length * sag)
		else:
			r = at(zz)
			p = body.point((r + r_str * 0.9) * (1 + sag), a, zz)
		pts.append(p)
	with tag(K.CLOTH, STRING):
		o = loop(pts, r_str, seg=3, name=name)
	return o, pts[0]


def hanging_tag(body, knot, w, h, seed=0, th=FRONT, r_str=0.0009, drop=0.007, thick=0.0011, name="tag"):
	"""A paper tag on a short string from the knot: it hangs straight down if it can,
	else it leans out until it lies on the bottle's shoulder or belly."""
	rr = random.Random(seed)
	up = Vector((0, 0, 1))
	nk = body.normal(th, knot.z)
	radial = Vector((nk.x, nk.y, 0)).normalized()
	tw = rr.uniform(-0.14, 0.14)
	H0 = knot + radial * 0.0006
	chosen = None
	for deg in range(0, 88, 2):
		a = math.radians(deg)
		d = (-up * math.cos(a) + radial * math.sin(a)).normalized()
		tang = up.cross(radial).normalized()
		tang = Matrix.Rotation(tw, 3, d) @ tang
		nrm = tang.cross(d).normalized()
		if nrm.dot(radial) < 0:
			nrm = -nrm
		H = H0 + d * drop
		ok = True
		for f in (0.3, 0.6, 1.0):
			if body.clearance(knot + (H - knot) * f) < r_str + 0.0004:
				ok = False
		for t in (0.0, 0.2, 0.4, 0.6, 0.8, 1.0):
			for s in (-0.5, -0.25, 0.0, 0.25, 0.5):
				p = H + d * (0.0015 + t * h) + tang * (s * w) - nrm * (thick / 2)
				if body.clearance(p) < 0.0012:
					ok = False
		if ok:
			chosen = (d, tang, nrm, H)
			break
	if chosen is None:
		raise RuntimeError("no way for the tag to hang")
	d, tang, nrm, H = chosen
	objs = []
	with tag(K.CLOTH, STRING):
		objs.append(stud(r_str * 2.4, knot + radial * r_str, name="knot"))
		objs.append(L.tube([knot, H + d * 0.003], r_str, None, seg=3, name="string"))
	outline = [(-w * 0.26, 0.0), (-w * 0.5, h * 0.2), (-w * 0.5, h), (w * 0.5, h), (w * 0.5, h * 0.2), (w * 0.26, 0.0)]
	outline = [(s + rr.uniform(-1, 1) * 0.0004, t + rr.uniform(-1, 1) * 0.0004) for s, t in outline]
	with tag(K.PAPERC, TAGV, grain=(1, 0, 0)):
		objs.append(prism(outline, H + d * 0.0015, tang, d, nrm, thick, name))
	return objs


def run(body, th, rows, wiggle=0.05, widen=1.0, seed=0, name="fill_run"):
	"""A run of potion down the outside, lying on the surface: rows of (z, width, bulge)
	from the top down; three points across each, the middle one raised."""
	rr = random.Random(seed)
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	lines = []
	for z, w, bulge in rows:
		a = th + rr.uniform(-1, 1) * wiggle
		row = []
		for s, up in ((-0.5, 0.00015), (0.0, bulge), (0.5, 0.00015)):
			b = body.walk(a, z, s * w * widen)
			row.append(bm.verts.new(body.surf(b, z) + body.normal(b, z) * up))
		lines.append(row)
	for r0, r1 in zip(lines, lines[1:]):
		bm.faces.new((r0[0], r1[0], r1[1], r0[1]))
		bm.faces.new((r0[1], r1[1], r1[2], r0[2]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, smooth=True)      # one-sided: it lies on stoneware (and Living draws both sides)


def wax(body, prof, seed, drips=0.35, run=(0.003, 0.009), seg=10, name="cork_wax"):
	"""Sealing wax over a stopper: the last ring of the profile runs down in drips."""
	rr = random.Random(seed)
	last = len(prof) - 2
	def jit(i, k, v, th):
		if i == last and rr.random() < drips:
			return v - Vector((0, 0, rr.uniform(*run)))
		return v + Vector((rr.uniform(-1, 1) * 0.0004, rr.uniform(-1, 1) * 0.0004, 0))
	with tag(K.DEFAULT, WAX, grain=(0, 0, 1)):
		return turn(body, prof, name, seg=seg, phase=rr.uniform(0, 1), jit=jit, smooth=60)


# ------------------------------------------------------------------ the eight
cur = None


def begin(n):
	global cur
	cur = "Bottle%d" % n
	return piece(cur)


def b0_round():
	"""A squat round flask, a plain cork, a label pasted on its belly."""
	prof = [(0, 0), (0.028, 0), (0.041, 0.008), (0.05, 0.024), (0.0525, 0.042), (0.049, 0.061), (0.038, 0.079), (0.021, 0.092),
		(0.0135, 0.1), (0.0128, 0.116), (0.0168, 0.119), (0.0162, 0.1245), (0, 0.1245)]
	b = Body(prof, seg=14, seed=10, lean=0.025, bend=0.0012, zneck=0.1)
	with begin(0):
		glass(b, lip_from=0.117, seed=1)
		contents(b, 0.005, 0.058, 0.0022, levels=[0.024, 0.042])
		cork(b, 0.1245, 0.0098, 0.0122, below=0.013, above=0.013, seed=2)
		pasted(b, 0.04, 0.043, 0.026, 3, 2, tilt=-0.07, seed=3)
	return b, "squat round flask"


def b1_phial():
	"""A tall narrow phial, its cork dabbed with sealing wax, a label pasted on."""
	prof = [(0, 0), (0.0175, 0), (0.0205, 0.004), (0.0215, 0.03), (0.021, 0.122), (0.0195, 0.138), (0.0135, 0.15), (0.0102, 0.156),
		(0.0098, 0.172), (0.0132, 0.1745), (0.0128, 0.179), (0, 0.179)]
	b = Body(prof, seg=12, seed=11, lean=0.022, bend=0.0008, zneck=0.155, harm=0.03)
	with begin(1):
		glass(b, lip_from=0.173, seed=4)
		contents(b, 0.006, 0.098, 0.0018)
		c, top = cork(b, 0.179, 0.0078, 0.0096, below=0.012, above=0.01, seed=5, tilt=0.05, bevel=False)
		wax(b, [(0, top + 0.0042), (0.0072, top + 0.0034), (0.0109, top + 0.0002), (0.0107, top - 0.0034), (0, top - 0.002)], seed=6,
			drips=0.4, run=(0.002, 0.006), seg=8)
		pasted(b, 0.07, 0.027, 0.042, 3, 2, tilt=0.05, seed=7)
	return b, "tall narrow phial"


def b2_case():
	"""A square case bottle, a parchment cover tied over its mouth, a label on its face."""
	prof = [(0, 0), (0.027, 0), (0.0298, 0.004), (0.0322, 0.108), (0.0305, 0.118), (0.0195, 0.129), (0.012, 0.135), (0.0113, 0.149),
		(0.0148, 0.152), (0.0143, 0.157), (0, 0.157)]
	b = Body(prof, seg=16, seed=12, square=(5.0, 0.11, 0.13), lean=0.018, bend=0.0006, zneck=0.134, harm=0.018)
	rr = random.Random(8)
	with begin(2):
		glass(b, lip_from=0.15, seed=9)
		contents(b, 0.006, 0.075, 0.002)
		# the parchment over the mouth, pinched by the cord, its hem in folds
		zs, rn = 0.1435, 0.0115
		folds = [rr.uniform(-1, 1) for _ in range(9)]
		def jit(i, k, v, th):
			if i in (3, 4):
				c = b.axis(v.z)
				d = Vector((v.x - c.x, v.y - c.y, 0)).normalized()
				f = folds[k] * (0.0016 if k % 2 else 0.0024)
				return v + d * f + Vector((0, 0, folds[(k + 3) % 9] * 0.0018))
			return v
		with tag(K.CLOTH, PARCH, grain=(0, 0, 1)):
			turn(b, [(0, 0.1605), (0.0128, 0.16), (0.0166, 0.1565), (rn + 0.0026, zs), (rn + 0.0068, zs - 0.0095), (rn + 0.0042, zs - 0.009), (0, 0.153)],
				"cover_cyl", seg=9, phase=0.3, jit=jit, smooth=70)
		neck_string(b, zs + 0.0006, r_str=0.0012, n=9, at=lambda z: rn + 0.0026)
		pasted(b, 0.058, 0.045, 0.05, 2, 2, tilt=0.035, seed=10)
	return b, "square case bottle"


def b3_gourd():
	"""A gourd, corked, a tag tied round its waist and lying on its lower bulb."""
	prof = [(0, 0), (0.026, 0), (0.0405, 0.012), (0.0455, 0.036), (0.039, 0.065), (0.0235, 0.09), (0.029, 0.107), (0.0305, 0.123),
		(0.022, 0.143), (0.0118, 0.155), (0.0108, 0.168), (0.0142, 0.1705), (0.0137, 0.1755), (0, 0.1755)]
	b = Body(prof, seg=12, seed=13, lean=0.03, bend=0.0015, zneck=0.15)
	with begin(3):
		glass(b, lip_from=0.169, seed=11)
		contents(b, 0.005, 0.1, 0.002, levels=[0.036, 0.065, 0.09])
		cork(b, 0.1755, 0.0084, 0.0104, seed=12, tilt=0.09)
		s, knot = neck_string(b, 0.091, r_str=0.0012, n=9, dip=0.0009)
		hanging_tag(b, knot, 0.026, 0.035, seed=13)
	return b, "gourd"


def b4_pilgrim():
	"""A flattened pilgrim flask with two lugs at its shoulders, a cord through them,
	a label on its face."""
	prof = [(0, 0), (0.028, 0), (0.0305, 0.011), (0.047, 0.026), (0.0545, 0.05), (0.0525, 0.078), (0.04, 0.101), (0.021, 0.117),
		(0.0128, 0.124), (0.0122, 0.137), (0.0155, 0.14), (0.015, 0.1455), (0, 0.1455)]
	asp = [(0.0, 0.74), (0.011, 0.74), (0.028, 0.52), (0.1, 0.52), (0.121, 1.0)]
	b = Body(prof, seg=12, seed=14, aspect=asp, lean=0.015, bend=0.0007, zneck=0.124, harm=0.02)
	with begin(4):
		glass(b, lip_from=0.138, seed=14)
		contents(b, 0.014, 0.078, 0.003)
		cork(b, 0.1455, 0.0094, 0.0118, seed=15, tilt=0.06, bevel=False)
		# the lugs: little glass loops from the shoulder up to the neck, either side
		with tag(K.GLASS, GLASSV, glass=True):
			for th in (0.0, math.pi):
				pts = [b.point(r, th, z) for r, z in ((0.0255, 0.1095), (0.0335, 0.1165), (0.031, 0.1275), (0.0205, 0.1335), (0.0102, 0.1335))]
				L.tube(pts, 0.003, None, seg=4, name="flask_lug")
		# a cord through both lugs and round the neck
		pts = [b.point(r, th, z) for r, th, z in ((0.0245, 0.0, 0.1215), (0.0185, math.pi / 4, 0.1265), (0.0162, math.pi / 2, 0.1285),
			(0.0185, 3 * math.pi / 4, 0.1265), (0.0245, math.pi, 0.1215), (0.0195, -3 * math.pi / 4, 0.1245), (0.0172, -math.pi / 2, 0.1238),
			(0.0195, -math.pi / 4, 0.1245))]
		with tag(K.CLOTH, STRING):
			loop(pts, 0.0012, seg=3, name="cord")
		pasted(b, 0.06, 0.04, 0.03, 2, 2, tilt=-0.05, seed=16, out=0.0016)
	return b, "pilgrim flask"


def b5_longneck():
	"""A bulbous flask with a long crooked neck, a tag tied round the neck."""
	prof = [(0, 0), (0.026, 0), (0.0385, 0.007), (0.0475, 0.022), (0.0495, 0.042), (0.0455, 0.062), (0.0345, 0.08), (0.0185, 0.093),
		(0.0118, 0.103), (0.0108, 0.14), (0.0102, 0.178), (0.0138, 0.181), (0.0133, 0.1865), (0, 0.1865)]
	b = Body(prof, seg=12, seed=15, lean=0.02, bend=0.0024, zneck=0.1)
	with begin(5):
		glass(b, lip_from=0.179, seed=17)
		contents(b, 0.0045, 0.06, 0.0022, levels=[0.022, 0.042])
		cork(b, 0.1865, 0.0082, 0.0102, seed=18, tilt=0.06)
		s, knot = neck_string(b, 0.152, r_str=0.0011, n=8)
		hanging_tag(b, knot, 0.025, 0.034, seed=19)
	return b, "long-necked flask"


def b6_jar():
	"""A small stoneware jar, pale below and glazed dark above, a stoneware stopper,
	a tag tied at its neck. No glass: the potion shows as a run down from the lip."""
	prof = [(0, 0), (0.035, 0), (0.0395, 0.005), (0.0445, 0.028), (0.0452, 0.046), (0.0425, 0.064), (0.034, 0.078), (0.0225, 0.087),
		(0.0198, 0.091), (0.0202, 0.098), (0.0245, 0.1005), (0.024, 0.1055), (0, 0.1055)]
	b = Body(prof, seg=12, seed=16, lean=0.012, harm=0.02, zneck=0.09)
	rr = random.Random(20)
	edge = [rr.uniform(-0.004, 0.004) for _ in range(12)]
	def glaze_edge(i, k, v, th, ring=None):
		return v + Vector((0, 0, edge[k])) if i == ring else v
	with begin(6):
		with tag(K.STONE, STONEP, grain=(0, 0, 1)):
			turn(b, prof[:5] + [(0, 0.046)], "jar_body", jit=lambda i, k, v, th: glaze_edge(i, k, v, th, 4))
		with tag(K.STONE, GLAZE, grain=(0, 0, 1)):
			turn(b, [(0, 0.046)] + prof[4:], "jar_glaze", jit=lambda i, k, v, th: glaze_edge(i, k, v, th, 1))
		with tag(K.STONE, STOPPER, grain=(0, 0, 1)):
			turn(b, [(0, 0.097), (0.0165, 0.097), (0.0256, 0.1068), (0.0236, 0.1118), (0.0088, 0.1138), (0.0108, 0.1205), (0, 0.1222)],
				"jar_stopper", seg=10, phase=0.2, smooth=40)
		contents(b, 0.007, 0.064, 0.003, seg=8, levels=[])
		# runs of potion down from under the lip: a long one to a drop on the belly, a short one
		with tag(K.LIVING, 0.6, colour=NEUTRAL, contents=True):
			run(b, FRONT + 0.58, [(0.1008, 0.0074, 0.0006), (0.0975, 0.0062, 0.0009), (0.092, 0.0054, 0.0009), (0.0855, 0.0052, 0.001),
				(0.078, 0.0054, 0.001), (0.0705, 0.006, 0.0011), (0.0655, 0.0082, 0.0016), (0.0615, 0.0088, 0.0018), (0.0588, 0.0058, 0.0012),
				(0.0576, 0.001, 0.0004)], wiggle=0.05, widen=1.2, seed=25)
			run(b, FRONT - 0.62, [(0.1008, 0.0068, 0.0006), (0.0972, 0.0056, 0.0009), (0.092, 0.0052, 0.0009), (0.0866, 0.0066, 0.0013),
				(0.0834, 0.0064, 0.0013), (0.0817, 0.0012, 0.0004)], wiggle=0.06, widen=1.2, seed=26)
		s, knot = neck_string(b, 0.0945, r_str=0.0012, n=9)
		hanging_tag(b, knot, 0.027, 0.032, seed=21, drop=0.005)
	return b, "stoneware jar"


def b7_onion():
	"""An onion bottle with a string rim, its cork and lip dipped in wax, a label pasted on."""
	prof = [(0, 0), (0.04, 0), (0.0515, 0.008), (0.057, 0.024), (0.0545, 0.045), (0.043, 0.066), (0.027, 0.084), (0.017, 0.1),
		(0.0128, 0.12), (0.016, 0.1235), (0.0126, 0.127), (0.0122, 0.139), (0.015, 0.1415), (0.0145, 0.1465), (0, 0.1465)]
	b = Body(prof, seg=12, seed=17, lean=0.03, bend=0.0022, zneck=0.095)
	with begin(7):
		glass(b, lip_from=0.1235, seed=22)
		contents(b, 0.0055, 0.062, 0.0022, levels=[0.024, 0.045])
		zt = 0.1465
		wax(b, [(0, zt + 0.0058), (0.0092, zt + 0.0052), (0.0168, zt + 0.0008), (0.0172, 0.1385), (0.0141, 0.1345), (0, zt - 0.003)], seed=23)
		pasted(b, 0.036, 0.044, 0.025, 3, 2, tilt=0.06, seed=24)
	return b, "onion bottle"


BUILDERS = [b0_round, b1_phial, b2_case, b3_gourd, b4_pilgrim, b5_longneck, b6_jar, b7_onion]


# ------------------------------------------------------------------ checks
def check(pname, body):
	"""The potion inside the glass, the paper and string outside it, the base on the shelf."""
	objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname]
	problems = []
	zmin = min((o.matrix_basis @ v.co).z for o in objs for v in o.data.vertices)
	if abs(zmin) > 1e-6:
		problems.append("lowest point at z %.4f, not on the shelf" % zmin)
	for o in objs:
		me, M = o.data, o.matrix_basis
		pts = [M @ v.co for v in me.vertices] + [(M @ me.vertices[e.vertices[0]].co + M @ me.vertices[e.vertices[1]].co) / 2 for e in me.edges]
		if o.get("contents") and not o.name.startswith("fill_run"):
			worst = max(body.clearance(p) for p in pts)
			if worst > -0.0006:
				problems.append("%s comes within %.4f of the glass" % (o.name, -worst))
		elif o.name.startswith(("label", "tag", "string", "knot", "cord")):
			worst = min(body.clearance(p) for p in pts)
			allow = -0.0006 if o.name.startswith(("string", "knot", "cord")) else 0.0002   # a cord tied tight presses in a little
			if worst < allow:
				problems.append("%s comes %.4f from the glass (allowed %.4f)" % (o.name, worst, allow))
	for p in problems:
		print("CHECK", pname, p)
	return problems


# ------------------------------------------------------------------ previews
TINTS = [
	["e66b40", "4d80d9", "73a659", "c9a0d0", "dcd1b8", "c03a4a", "4ab0a0", "e0b040"],     # the game's branches, the room's potions
	["8a5ad2", "5aa040", "d06a90", "3a6ac0", "a07a30", "e66b40", "6a3a8a", "4d80d9"],
]


def preview_colour(o, tint):
	if o.get("contents"):
		return tuple(L.lin(tint)[:3]) + (1.0,)
	if o.get("glass"):
		return (0.8, 0.88, 0.9, 0.18)
	v = float(o.get("val", 0.7))
	return (v, v * 0.93, v * 0.82, 1.0)


def setup_preview():
	s = bpy.context.scene
	s.render.engine = "BLENDER_WORKBENCH"
	sh = s.display.shading
	sh.light = "STUDIO"
	sh.color_type = "OBJECT"
	sh.show_shadows = True
	sh.shadow_intensity = 0.35
	sh.show_cavity = True
	sh.cavity_type = "BOTH"
	sh.show_object_outline = True
	sh.object_outline_color = (0.06, 0.04, 0.03)
	sh.show_specular_highlight = True
	s.display.light_direction = (-0.45, -0.6, 0.66)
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
	cam.data.sensor_fit = "HORIZONTAL"
	cam.data.clip_start = 0.01
	return cam


def shot(cam, path, w, h, loc, look, lens=None, ortho=None):
	s = bpy.context.scene
	s.render.resolution_x, s.render.resolution_y = w, h
	cam.location = loc
	L.look(cam, Vector(look))
	if ortho:
		cam.data.type = "ORTHO"
		cam.data.ortho_scale = ortho
	else:
		cam.data.type = "PERSP"
		cam.data.lens = lens or 50
	s.render.filepath = path
	bpy.ops.render.render(write_still=True)
	print("PREVIEW", path)


def stack(paths, out):
	"""Paste renders of the same width one under another, then delete them."""
	arrs = []
	for p in paths:
		im = bpy.data.images.load(p)
		arrs.append(np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4))
		bpy.data.images.remove(im)
	full = np.concatenate(arrs[::-1], axis=0)     # Blender's pixels start at the bottom row
	im = bpy.data.images.new("sheet", full.shape[1], full.shape[0], alpha=False)
	im.pixels = full.ravel()
	im.filepath_raw = out
	im.file_format = "PNG"
	im.save()
	bpy.data.images.remove(im)
	for p in paths:
		os.remove(p)
	print("PREVIEW", out)


def render_previews():
	os.makedirs(PREVIEWS, exist_ok=True)
	cam = setup_preview()
	meshes = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece")]
	n = len(BUILDERS)
	mid = (n - 1) * SPACING / 2
	with grab() as g:
		with tag(K.WOOD, 0.42):
			L.box((n * SPACING + 0.3, 0.5, 0.03), (mid, 0.05, -0.015), None, name="shelf")
	shelf = g.objs
	for o in shelf:
		o.color = (0.66, 0.6, 0.52, 1)
	# the contact sheet: the eight, as the player sees them across the room, in two sets of colours
	rows = []
	for k, tints in enumerate(TINTS):
		for o in meshes:
			i = int(o["piece"][6:])
			o.color = preview_colour(o, tints[i % len(tints)])
		p = os.path.join(PREVIEWS, "_row%d.png" % k)
		shot(cam, p, 1500, 384, (mid, -2.6, 0.62), (mid, 0, 0.09), lens=50)
		rows.append(p)
	stack(rows, os.path.join(PREVIEWS, "sheet_front.png"))
	# from the back and from above: the labels' backs, the footprints
	shot(cam, os.path.join(PREVIEWS, "sheet_back.png"), 1500, 384, (mid, 2.6, 0.62), (mid, 0, 0.09), lens=50)
	shot(cam, os.path.join(PREVIEWS, "sheet_top.png"), 1500, 250, (mid, 0, 1.0), (mid, 0.0001, 0), ortho=n * SPACING + 0.05)
	# close, a quarter round: four at a time
	for half in (0, 1):
		x0 = half * 4 * SPACING
		c = x0 + 1.5 * SPACING
		shot(cam, os.path.join(PREVIEWS, "close_%d.png" % half), 1200, 530, (c - 0.3, -1.05, 0.42), (c, 0, 0.09), lens=50)
	# twelve on the dresser at the game's spacing (Bottles.cs: 0.13 apart, ten to a row, then a row 0.12 nearer the room)
	dupes = []
	for i in range(12):
		src = (i * 5 + 3) % n
		at = Vector((-0.13 * (i % 10), -0.12 * (i // 10), 0))
		for o in meshes:
			if int(o["piece"][6:]) != src:
				continue
			d = o.copy()
			bpy.context.scene.collection.objects.link(d)
			d.matrix_basis = Matrix.Translation(at - Vector((src * SPACING, 0, 0))) @ o.matrix_basis
			d.color = preview_colour(o, TINTS[i % 2][(i * 3) % 8])
			dupes.append(d)
	for o in meshes + shelf:
		o.hide_render = True
	with grab() as g:
		L.box((1.4, 0.5, 0.03), (-0.585, 0.12, -0.015), None, name="dresser")
	for o in g.objs:
		o.color = (0.5, 0.43, 0.36, 1)
	dupes += g.objs
	shot(cam, os.path.join(PREVIEWS, "dresser_twelve.png"), 1200, 600, (-0.585, -1.1, 0.42), (-0.585, 0, 0.06), lens=28)
	for o in dupes + shelf:
		bpy.data.objects.remove(o, do_unlink=True)
	for o in meshes:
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
	"""This file's modelling frame -> the bottle's frame in Unity (after the half turn)."""
	return (round(v[0], 4), round(v[2], 4), round(v[1], 4))


def finish():
	stats = {}
	for n in range(len(BUILDERS)):
		pname = "Bottle%d" % n
		P = PIECES[pname]
		off = P["offset"]
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname]
		kinds = {}
		for o in objs:
			kinds.setdefault(o.get("kind", "Ink"), []).append(o)
		root = bpy.data.objects.new(pname, None)
		bpy.context.scene.collection.objects.link(root)
		root.location = off
		root.empty_display_size = 0.05
		st = dict(what=P["what"], objects={})
		lo = Vector((1e9, 1e9, 1e9))
		hi = -lo
		rad = 0.0
		for kind, lst in sorted(kinds.items()):
			if len(lst) > 1:
				with bpy.context.temp_override(active_object=lst[0], selected_editable_objects=lst, selected_objects=lst):
					bpy.ops.object.join()
			o = lst[0]
			o.name = "%s__%s" % (pname, "Contents" if kind == "Living" else kind)
			o.data.name = o.name
			o.data.transform(o.matrix_basis)
			o.matrix_basis = Matrix.Identity(4)
			o.data.transform(Matrix.Translation(-off))
			for v in o.data.vertices:
				for i in range(3):
					lo[i] = min(lo[i], v.co[i])
					hi[i] = max(hi[i], v.co[i])
				rad = max(rad, math.hypot(v.co.x, v.co.y))
			o.data.transform(EXPORT_ROT)
			triangulate(o)
			o.parent = root
			o.matrix_parent_inverse = Matrix.Identity(4)
			o.location = (0, 0, 0)
			for k in list(o.keys()):
				del o[k]
			st["objects"][o.name] = len(o.data.polygons)
		st["tris"] = sum(st["objects"].values())
		st["height"] = round(hi.z, 4)
		st["footprint_radius"] = round(rad, 4)
		ulo, uhi = to_unity(lo), to_unity(hi)
		st["bounds_unity"] = [ulo, uhi]
		zb, zf = P["fill"]
		st["contents_unity_y"] = [round(zb, 4), round(zf, 4)]
		st["label_unity"] = to_unity(P["label"]) if P.get("label") else None
		stats[pname] = st
	return stats


def main():
	L.reset()
	for o in list(bpy.data.objects):
		bpy.data.objects.remove(o, do_unlink=True)
	problems = 0
	for n, fn in enumerate(BUILDERS):
		body, what = fn()
		pname = "Bottle%d" % n
		bpy.context.view_layer.update()
		K.finish_tags()
		U.apply_modifiers()
		problems += len(check(pname, body))
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname]
		lab = [o for o in objs if o.name.startswith(("label", "tag"))]
		if lab:
			pts = [o.matrix_basis @ v.co for o in lab for v in o.data.vertices]
			PIECES[pname]["label"] = sum(pts, Vector()) / len(pts)
		# bake now, in the bottle's own frame (only this bottle is visible to the bake)
		hidden = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") != pname and not o.hide_render]
		for o in hidden:
			o.hide_render = True
		U.bake()
		for o in hidden:
			o.hide_render = False
		off = Vector((n * SPACING, 0, 0))
		for o in objs:
			o.matrix_basis = Matrix.Translation(off) @ o.matrix_basis
		PIECES[pname].update(body=body, what=what, offset=off)
	if PREVIEWS:
		render_previews()
	stats = finish()
	for k, v in stats.items():
		flag = "" if v["tris"] < BUDGET else "   OVER BUDGET"
		print("BOTTLE %s %-20s tris %4d  height %.3f  radius %.3f  %s%s" % (k, v["what"], v["tris"], v["height"], v["footprint_radius"],
			" ".join("%s=%d" % (a.split("__")[1], b) for a, b in v["objects"].items()), flag))
	print("TOTAL TRIS", sum(v["tris"] for v in stats.values()), "PROBLEMS", problems)
	if STATS:
		os.makedirs(os.path.dirname(os.path.abspath(STATS)), exist_ok=True)
		json.dump(stats, open(STATS, "w"), indent=1)
	os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
	U.export(OUT)


main()
