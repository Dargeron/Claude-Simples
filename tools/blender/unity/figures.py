"""The night callers' figures: a kit of bodies, a head, head coverings, carried
things and a reaching forearm, for the Unity game to assemble per caller from
the caller's `look` in place of the cloaked shape CallerFigure.cs builds from
primitives. All of it stands out in the snow, so all of it prints in the night's
navy (made inside unity_export.outdoors, so the bake writes UV1.x = 1).

	xvfb-run -a blender -b --factory-startup --python tools/blender/unity/figures.py -- <out.fbx>

	FIGURES_PREVIEWS=<dir>   also renders preview PNGs into <dir> (assembled callers, the hatch's view, the kit)
	FIGURES_STATS=<file>     writes the names, triangle counts, bounds and anchors as JSON
	FIGURES_VERIFY=1         reads the written FBX back and prints what Unity will see (axes, anchors, the reach)

Pieces (each an empty <Piece> holding <Piece>__Ink, the lantern also <Piece>__Flame,
and anchors <Piece>__Anchor_<What>):
	BodyCloak  BodyRobe  BodyDress  BodyCoat  BodySmall     anchors Neck, HandR, ElbowL
	Head                                                    anchors Neck, Crown
	CoverHood  CoverCowl  CoverCap  CoverHat  CoverVeil  CoverBare   anchor Neck
	CarryLantern (anchor Grip, Flame)  CarryStaff  CarryCrook  CarryBasket  CarryBundle   anchor Grip
	ArmReach                                                anchors Elbow, Palm

Every piece's origin is the figure's own origin: the centre between the feet, on
the snow. Head, covers, carried things and the arm are modelled where they sit on
a body of height 1.0 (an adult body's Neck, HandR and ElbowL are the same for all
four adult bodies), so on those they need no offset; on another body, or a scaled
one, move them by (body's anchor - piece's own anchor). The bodies leave out the
left forearm: ArmReach is that forearm, at rest when not turned, and lifts about
its Elbow to take a bottle.

Coordinates. Everything is modelled with Blender +Z up and the figure facing
Blender -Y (its right hand at -X). Just before export each piece is turned half
round about Z, about its own origin, as apparatus.py turns its pieces: the export
maps Blender (x, y, z) to Unity (-x, z, -y), so a point modelled at (x, y, z) here
lands at Unity (x, z, y) in the figure's frame. The face looks toward Unity local
-z (as CallerFigure.cs's figure, which Door.cs turns to face the door), the right
hand is at Unity -x, y is up.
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
OUT = ARGS[0] if ARGS else os.path.join(REPO, "art", "staging", "figures", "Figures.fbx")
PREVIEWS = os.environ.get("FIGURES_PREVIEWS")
STATS = os.environ.get("FIGURES_STATS")
VERIFY = os.environ.get("FIGURES_VERIFY")
ONLY = [s for s in os.environ.get("FIGURES_ONLY", "").split(",") if s]

EXPORT_ROT = Matrix.Rotation(math.pi, 4, "Z")   # the half turn: the face from Blender -Y to +Y
TAU = 2 * math.pi
BUDGET = dict(body=2500, head=800, cover=800, carry=600, arm=400)

# tones (0 black .. 1 paper): dark wool and felt, iron, wood; pale skin and linen
SKIN, BROW, EYE, LIP = 0.86, 0.22, 0.1, 0.42
CLOAK, ROBE, KIRTLE, SHAWL, COAT, HOSE, SMOCK = 0.22, 0.18, 0.2, 0.3, 0.24, 0.15, 0.3
BOOT, BELT, ROPE, HAIR = 0.1, 0.12, 0.34, 0.24
HOOD, COWL, CAP, HAT, VEIL, WIMPLE = 0.2, 0.17, 0.26, 0.15, 0.14, 0.86
IRONV, HORN, WOODV, WICKER, LINEN, BUNDLE = 0.1, 0.82, 0.3, 0.45, 0.8, 0.6

# ------------------------------------------------------------------ the figure's skeleton (height 1.0, Blender frame)
NECK = Vector((0.0, 0.0, 1.40))          # the base of the neck: where Head's neck meets the body's collar
HEAD_C = Vector((0.0, -0.004, 1.585))    # the middle of the skull
SH_R, SH_L = Vector((-0.182, 0.012, 1.31)), Vector((0.182, 0.012, 1.31))
ELBOW_R, ELBOW_L = Vector((-0.205, 0.005, 1.06)), Vector((0.205, 0.005, 1.06))
HAND_R = Vector((-0.17, -0.28, 0.975))   # the right fist's middle: what's carried is held here
HAND_L_REST = Vector((0.158, -0.262, 0.955))
# the child (BodySmall): its own skeleton; the code puts the head, arm and carried things at its anchors
S_NECK = Vector((0.0, 0.0, 1.01))
S_SH_R, S_SH_L = Vector((-0.135, 0.01, 0.94)), Vector((0.135, 0.01, 0.94))
S_ELBOW_R, S_ELBOW_L = Vector((-0.155, 0.005, 0.765)), Vector((0.155, 0.005, 0.765))
S_HAND_R = Vector((-0.125, -0.205, 0.705))


# ------------------------------------------------------------------ bookkeeping (as apparatus.py)
PIECES = {}     # piece -> dict(kind, what, anchors {what: Vector in the figure frame})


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
	"""Everything made inside belongs to the piece `name`, and is outdoors."""

	def __init__(self, name, kind, what):
		self.name = name
		PIECES.setdefault(name, dict(kind=kind, what=what, anchors={}))

	def __enter__(self):
		super().__enter__()
		self.out = U.outdoors()
		self.out.__enter__()
		return self

	def __exit__(self, *a):
		self.out.__exit__(*a)
		super().__exit__(*a)
		for o in self.objs:
			o["piece"] = self.name
		return False


def anchor(pname, what, loc):
	PIECES[pname]["anchors"][what] = Vector(loc)


def vlines(objs):
	"""Cut these with vertical lines, the way the folds fall (see split_vertical)."""
	for o in (objs if isinstance(objs, (list, tuple)) else [objs]):
		o["vlines"] = True
	return objs


# ------------------------------------------------------------------ small maths
def smoothstep(a, b, x):
	t = min(1.0, max(0.0, (x - a) / (b - a)))
	return t * t * (3 - 2 * t)


def lerp(a, b, t):
	return a + (b - a) * t


def wrap(a):
	return (a + math.pi) % TAU - math.pi


def keyed(keys, x):
	"""Linear interpolation in [(x, value or tuple), ...] (sorted by x)."""
	if x <= keys[0][0]:
		return keys[0][1]
	for (x0, v0), (x1, v1) in zip(keys, keys[1:]):
		if x <= x1:
			t = (x - x0) / (x1 - x0)
			if isinstance(v0, tuple):
				return tuple(a + (b - a) * t for a, b in zip(v0, v1))
			return v0 + (v1 - v0) * t
	return keys[-1][1]


def nz(*p):
	"""Stable noise (noise.noise is the same on every run; noise_vector is not, in 4.5)."""
	return noise.noise(Vector(p))


def frame(origin, xdir, zdir=(0, 0, 1)):
	x = Vector(xdir).normalized()
	z = Vector(zdir)
	z = (z - x * z.dot(x)).normalized()
	y = z.cross(x)
	o = Vector(origin)
	return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0, 0, 0, 1)))


# ------------------------------------------------------------------ meshes
def mesh(verts, faces, name, smooth=True, sharp=None, weld=True):
	me = bpy.data.meshes.new(name)
	me.from_pydata([tuple(v) for v in verts], [], [tuple(f) for f in faces])
	me.validate()
	me.update()
	o = L._obj(name, me, None, smooth=smooth, sharp=sharp)
	if weld:
		bm = bmesh.new()
		bm.from_mesh(me)
		bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
		bm.to_mesh(me)
		bm.free()
		if smooth:
			for p in me.polygons:
				p.use_smooth = True
	return o


def grid(rows, name, closed=True, cap0=None, cap1=None, smooth=True, sharp=None):
	"""Faces between consecutive rows of points (each row the same length). With
	`closed` each row wraps round. cap0/cap1: a point the first/last row is fanned to.
	Rows going up with points going round from the front toward +X face outward."""
	verts, faces, idx = [], [], []
	for r in rows:
		idx.append(list(range(len(verts), len(verts) + len(r))))
		verts.extend(r)
	n = len(rows[0])
	m = n if closed else n - 1
	for a, b in zip(idx, idx[1:]):
		for i in range(m):
			j = (i + 1) % n
			faces.append((a[i], a[j], b[j], b[i]))
	if cap0 is not None:
		c = len(verts)
		verts.append(cap0)
		a = idx[0]
		for i in range(m):
			faces.append((c, a[(i + 1) % n], a[i]))
	if cap1 is not None:
		c = len(verts)
		verts.append(cap1)
		a = idx[-1]
		for i in range(m):
			faces.append((c, a[i], a[(i + 1) % n]))
	return mesh(verts, faces, name, smooth=smooth, sharp=sharp)


def flip_outward(o, centre):
	"""Make the faces face away from `centre` (on the whole)."""
	me = o.data
	s = sum((p.normal.dot(p.center - Vector(centre)) for p in me.polygons), 0.0)
	if s < 0:
		bm = bmesh.new()
		bm.from_mesh(me)
		bmesh.ops.reverse_faces(bm, faces=bm.faces)
		bm.to_mesh(me)
		bm.free()
	return o


def flip(o):
	bm = bmesh.new()
	bm.from_mesh(o.data)
	bmesh.ops.reverse_faces(bm, faces=bm.faces)
	bm.to_mesh(o.data)
	bm.free()
	return o


def sweep(pts, radii, seg=8, name="sweep", cap0=True, cap1=True, closed=False, aspect=1.0, up=(0, 0, 1), rim=None):
	"""A tube along pts, radius radii[i] (or one radius), round or flattened by `aspect`
	(the second axis, nearest `up`). closed: the path loops. rim=(inset, depth): the far
	end is an opening, its lip turned in by `inset` and its bottom `depth` back inside."""
	pts = [Vector(p) for p in pts]
	n = len(pts)
	if not isinstance(radii, (list, tuple)):
		radii = [radii] * n
	ts = []
	for k in range(n):
		if closed:
			t = pts[(k + 1) % n] - pts[k - 1]
		else:
			t = pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]
		ts.append(t.normalized())
	u = Vector(up)
	n1 = u - ts[0] * u.dot(ts[0])
	if n1.length < 1e-4:
		n1 = Vector((1, 0, 0)) - ts[0] * ts[0].x
	n1.normalize()
	rows = []
	for k in range(n):
		t = ts[k]
		if k > 0:      # parallel transport
			n1 = n1 - t * n1.dot(t)
			n1.normalize()
		n2 = t.cross(n1)
		r = radii[k]
		rows.append([pts[k] + (n1 * math.cos(TAU * i / seg) * r * aspect + n2 * math.sin(TAU * i / seg) * r) for i in range(seg)])
	if rim:
		inset, depth = rim
		t = ts[-1]
		rows.append([pts[-1] + (p - pts[-1]) * (1 - inset / radii[-1]) for p in rows[-1]])
		c1 = pts[-1] - t * depth
	else:
		c1 = pts[-1] if cap1 else None
	if closed:
		rows.append(rows[0])
	# the rows go along t; with n2 = t x n1 the faces (a_i, a_j, b_j, b_i) face outward
	verts, faces, idx = [], [], []
	for r_ in rows:
		idx.append(list(range(len(verts), len(verts) + len(r_))))
		verts.extend(r_)
	for a, b in zip(idx, idx[1:]):
		for i in range(seg):
			j = (i + 1) % seg
			faces.append((a[i], b[i], b[j], a[j]))
	if cap0 and not closed:
		c = len(verts)
		verts.append(pts[0])
		for i in range(seg):
			faces.append((c, idx[0][i], idx[0][(i + 1) % seg]))
	if c1 is not None and not closed:
		c = len(verts)
		verts.append(c1)
		for i in range(seg):
			faces.append((c, idx[-1][(i + 1) % seg], idx[-1][i]))
	o = mesh(verts, faces, name)
	if not closed:
		mid = sum(pts, Vector()) / n
	return o


def chamfer_box(size, M, name, chamfer=0.006):
	"""A box (size x, y, z) placed by matrix M, its edges chamfered once."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
	if chamfer:
		bmesh.ops.bevel(bm, geom=list(bm.edges), offset=chamfer, offset_type="OFFSET", segments=1, profile=0.5, affect="EDGES")
	bm.transform(M)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None, smooth=True, sharp=50)


def blob(r, loc, scale=(1, 1, 1), sub=1, name="blob", seed=None, jit=0.0):
	o = L.sphere(r, loc, None, scale=scale, sub=sub, name=name)
	if seed is not None and jit:
		for v in o.data.vertices:
			p = v.co
			v.co = p * (1 + jit * nz(p.x * 40 + seed, p.y * 40, p.z * 40))
	return o


def diamond(c, size, M=None, name="mark"):
	"""A flattened octahedron: an eye, a knot, a stud."""
	sx, sy, sz = size
	vs = [(sx, 0, 0), (-sx, 0, 0), (0, sy, 0), (0, -sy, 0), (0, 0, sz), (0, 0, -sz)]
	fs = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
	R = M.to_3x3() if M is not None else Matrix.Identity(3)
	vs = [Vector(c) + R @ Vector(v) for v in vs]
	o = mesh(vs, fs, name, smooth=False)
	return flip_outward(o, c)


# ------------------------------------------------------------------ garments
class Garment:
	"""Cloth hanging from the shoulders: horizontal sections (z, rx, ry front, ry back,
	cy, folds 0..1, squareness) lofted from the hem up, and its folds: ridges that
	deepen and widen toward the hem, starting where the cloth is gathered."""

	def __init__(self, levels, ridges, fold=0.03, seed=0.0, n=40):
		self.levels = sorted(levels)
		self.ridges = ridges          # (theta deg, width deg, amp, z where it starts, drift deg per m)
		self.fold = fold
		self.seed = seed
		self.n = n
		self._mean = {}

	def lv(self, z):
		return keyed([(l[0], tuple(l[1:])) for l in self.levels], z)

	def _raw(self, th, z):
		tot = 0.0
		for t0, w, a, zf, drift in self.ridges:
			if z >= zf:
				continue
			grow = smoothstep(zf, zf - 0.3, z)
			tc = math.radians(t0 + drift * (zf - z))
			ww = math.radians(w) * (1.0 + 0.5 * (zf - z))
			dt = wrap(th - tc)
			tot += a * grow * math.exp(-(dt / ww) ** 2)
		tot += 0.3 * nz(math.cos(th) * 1.7 + self.seed, math.sin(th) * 1.7, z * 2.3)
		return tot

	def F(self, th, z):
		key = round(z, 4)
		if key not in self._mean:
			self._mean[key] = sum(self._raw(TAU * i / 64, z) for i in range(64)) / 64
		return self._raw(th, z) - self._mean[key]

	def base(self, th, z):
		rx, ryf, ryb, cy, fa, sq = self.lv(z)
		s, c = math.sin(th), math.cos(th)
		e = 2.0 / sq
		xs = math.copysign(abs(s) ** e, s)
		ys = math.copysign(abs(c) ** e, c)
		ry = ryf if c > 0 else ryb
		return Vector((rx * xs, cy - ry * ys, z)), cy, fa

	def point(self, th, z, off=0.0, fold=True, zoff=0.0):
		p, cy, fa = self.base(th, z)
		d = Vector((p.x, p.y - cy, 0.0))
		d.normalize()
		a = off + (fa * self.fold * self.F(th, z) if fold else 0.0)
		return Vector((p.x + d.x * a, p.y + d.y * a, z + zoff))

	def rows(self, zs, hem_drop=0.0):
		out = []
		for k, z in enumerate(zs):
			row = []
			for i in range(self.n):
				th = TAU * i / self.n
				dz = -hem_drop * self.fold * self.lv(z)[4] * self.F(th, z) if k == 0 else 0.0
				row.append(self.point(th, z, zoff=dz))
			out.append(row)
		return out

	def build(self, zs, name, hem_drop=0.0, cap_bottom=True, cap_top=True, lip=0.0):
		rows = self.rows(zs, hem_drop)
		if lip:
			# the hem turned under: a row inward and a little up, so the edge shows a thickness
			rows.insert(0, [Vector((p.x * (1 - lip / max(0.05, math.hypot(p.x, p.y))), p.y * (1 - lip / max(0.05, math.hypot(p.x, p.y))), p.z + 0.006)) for p in rows[0]])
		c0 = Vector((0, self.lv(zs[0])[3], zs[0] + 0.02)) if cap_bottom else None
		c1 = Vector((0, self.lv(zs[-1])[3], zs[-1] + 0.004)) if cap_top else None
		return grid(rows, name, closed=True, cap0=c0, cap1=c1)


def ridges_even(n, start_deg, amp, zf, w=11.0, seed=1, jitter=9.0, drift=6.0, skip_front=0.0):
	rr = random.Random(seed)
	out = []
	for k in range(n):
		t = start_deg + 360.0 * k / n + rr.uniform(-jitter, jitter)
		if skip_front and abs(wrap(math.radians(t))) < math.radians(skip_front):
			continue
		out.append((t, w * rr.uniform(0.8, 1.3), amp * rr.uniform(0.65, 1.1), zf + rr.uniform(-0.04, 0.03), rr.uniform(-drift, drift)))
	return out


# ------------------------------------------------------------------ shells with an opening at the front (hood, cowl, veil, shawl)
def gap_row(fn, z, gap, n):
	"""n + 1 points round a section from theta = gap to 2 pi - gap (gap 0: closed, the
	ends meet and are welded). fn(theta, z) -> point."""
	return [fn(gap + (TAU - 2 * gap) * i / n, z) for i in range(n + 1)]


def oval_gap(z, zc, half_h, half_w, rx):
	"""The half-angle at which a section of half-width rx meets an oval opening."""
	t = (z - zc) / half_h
	if abs(t) >= 1:
		return 0.0
	w = half_w * math.sqrt(1 - t * t)
	return math.asin(min(0.98, w / rx))


def section_fn(levels, fold=None):
	"""A section function from (z, rx, ry front, ry back, cy) levels, with optional
	folds fold(theta, z) -> metres outward."""
	keys = [(l[0], tuple(l[1:])) for l in sorted(levels)]

	def fn(th, z):
		rx, ryf, ryb, cy = keyed(keys, z)[:4]
		s, c = math.sin(th), math.cos(th)
		ry = ryf if c > 0 else ryb
		p = Vector((rx * s, cy - ry * c, z))
		if fold:
			d = Vector((p.x, p.y - cy, 0)).normalized()
			a = fold(th, z)
			p = p + d * a
		return p
	return fn


# ------------------------------------------------------------------ arms and hands
def fist(c, fwd, scale=1.0, name="fist", thumb_side=1):
	"""A fist round a vertical grip at c: knuckles forward along `fwd`, the thumb on top.
	thumb_side: +1 thumb toward +X (a right hand held in front), -1 for a left."""
	f = Vector(fwd)
	f.z = 0
	f.normalize()
	M = frame(c, f, (0, 0, 1))
	s = scale
	objs = [chamfer_box((0.085 * s, 0.056 * s, 0.088 * s), M, name, chamfer=0.012 * s)]
	# the thumb, curled over the top of the fingers
	a = c + Vector((0, 0, 0.04 * s)) - f * 0.01 * s
	b = a + f * 0.035 * s + Vector((thumb_side * 0.012 * s, 0, 0.004 * s))
	objs.append(sweep([a, b], [0.014 * s, 0.012 * s], seg=6, name=name + "_thumb"))
	return objs


def sleeve(pts, radii, seg=8, name="sleeve", cuff=None, rim=None):
	o = sweep(pts, radii, seg=seg, name=name, rim=rim)
	out = [o]
	if cuff:
		# a turned-back cuff: a short wider band at the wrist end
		a, b = Vector(pts[-2]), Vector(pts[-1])
		d = (b - a).normalized()
		r = radii[-1] if isinstance(radii, (list, tuple)) else radii
		out.append(sweep([b - d * cuff, b], [r * 1.18, r * 1.22], seg=seg, name=name + "_cuff", rim=(r * 0.3, 0.01)))
	return out


def forearm_r(elbow, hand, r0=0.046, r1=0.04, seg=8, scale=1.0, wide=None):
	"""The right forearm and fist, held forward (part of every body). Returns (cloth, skin)."""
	d = (hand - elbow).normalized()
	wrist = hand - d * 0.06 * scale
	cloth, skin = [], []
	if wide:
		# a wide hanging sleeve over a narrow one
		ro, length = wide
		mid = elbow + (wrist - elbow) * length
		cloth += [sweep([elbow - d * 0.02, elbow + (mid - elbow) * 0.4, mid], [r0 * 1.25, ro * 0.8, ro], seg=10, name="sleeve_wide", rim=(0.03, 0.05), up=(0, 0, 1), cap0=True)]
		for o in cloth:
			droop(o, elbow, d, 0.035)
	cloth += sleeve([elbow - d * 0.02, wrist], [r0, r1], seg=seg, name="forearm", cuff=0.035 * scale)
	skin += fist(hand, d, scale=scale, name="hand", thumb_side=1)
	return cloth, skin


def droop(o, start, d, amount):
	"""A hanging sleeve: the cloth sags more the further it is from `start` along d."""
	for v in o.data.vertices:
		t = max(0.0, (v.co - start).dot(d))
		below = max(0.0, -(v.co - (start + d * t)).z)
		v.co.z -= amount * min(1.0, t / 0.2) * (0.4 + 6.0 * below)


def upper_arm(sh, elbow, r0, r1, seg=8, name="upper_arm"):
	"""The upper arm in its sleeve, rounded into the shoulder (it starts a little inside
	the body and below the shoulder's top, so it never stands up like an epaulette)."""
	d = (elbow - sh).normalized()
	a = sh + Vector((-0.012 if sh.x > 0 else 0.012, 0, -0.012))
	return sweep([a - d * 0.012, a + d * 0.02, a + d * 0.07, elbow + d * 0.03], [r0 * 0.45, r0 * 0.85, r0, r1], seg=seg, name=name)


def boots_low(xs=0.095, y_toe=-0.29, h=0.075, scale=1.0, name="boot"):
	"""Two boot toes peeping from under a long hem."""
	out = []
	for sx in (-1, 1):
		c = Vector((sx * xs * scale, (y_toe + 0.12) * scale, h * 0.5 * scale))
		M = frame(c, (0, -1, 0), (0, 0, 1)) @ Matrix.Rotation(sx * 0.12, 4, "Z")
		out.append(chamfer_box((0.24 * scale, 0.09 * scale, h * scale), M, name, chamfer=0.022 * scale))
	return out


def legs_and_boots(x=0.095, top=0.62, knee=0.44, boot_top=0.32, scale=1.0, r=(0.066, 0.05, 0.054), splay=0.03):
	"""Hose from under a coat to the boots, and the boots with their turned-down tops."""
	hose, boots = [], []
	s = scale
	for sx in (-1, 1):
		xx = sx * x * s
		a = Vector((xx * 0.9, 0.005, top * s))
		k = Vector((xx, -0.012 * s, knee * s))
		b = Vector((xx + sx * splay * s * 0.5, 0.0, (boot_top + 0.02) * s))
		hose.append(sweep([a, k, b], [r[0] * s, r[1] * s, r[2] * s], seg=8, name="hose"))
		# the boot: a shaft, a turned-down top, the foot
		bt = Vector((b.x, 0.0, boot_top * s))
		ank = Vector((b.x + sx * 0.004 * s, 0.01 * s, 0.09 * s))
		boots.append(sweep([bt + Vector((0, 0, 0.03 * s)), bt, ank], [0.068 * s, 0.066 * s, 0.05 * s], seg=8, name="boot"))
		boots.append(sweep([bt + Vector((0, 0, 0.035 * s)), bt - Vector((0, 0, 0.012 * s))], [0.076 * s, 0.078 * s], seg=8, name="boot_top"))
		c = Vector((b.x + sx * 0.008 * s, -0.045 * s, 0.042 * s))
		M = frame(c, (sx * 0.12, -1, 0), (0, 0, 1))
		boots.append(chamfer_box((0.23 * s, 0.092 * s, 0.084 * s), M, "boot_foot", chamfer=0.026 * s))
	return hose, boots


def belt(G, z, off=0.012, r=0.012, seg=5, n=28, name="belt"):
	"""A belt or cord round a garment at height z (following its section, folds and all)."""
	pts = [G.point(TAU * i / n, z, off=off + r, fold=True) for i in range(n)]
	return sweep(pts, r, seg=seg, name=name, closed=True, aspect=1.6, up=(0, 0, 1))


# ------------------------------------------------------------------ bodies
def body_anchors(pname, small=False):
	if small:
		anchor(pname, "Neck", S_NECK)
		anchor(pname, "HandR", S_HAND_R)
		anchor(pname, "ElbowL", S_ELBOW_L)
	else:
		anchor(pname, "Neck", NECK)
		anchor(pname, "HandR", HAND_R)
		anchor(pname, "ElbowL", ELBOW_L)


def body_cloak():
	P = "BodyCloak"
	with piece(P, "body", "a long hooded traveller's cloak, closed at the front, falling in heavy folds"):
		lv = [
			# z      rx     ryf    ryb    cy     folds  square
			(0.06, 0.345, 0.255, 0.27, 0.0, 1.0, 2.0),
			(0.2, 0.338, 0.25, 0.262, 0.0, 0.95, 2.0),
			(0.4, 0.326, 0.24, 0.252, 0.0, 0.85, 2.0),
			(0.6, 0.313, 0.23, 0.243, 0.0, 0.72, 2.05),
			(0.78, 0.302, 0.222, 0.235, 0.0, 0.6, 2.1),
			(0.94, 0.293, 0.212, 0.225, 0.0, 0.48, 2.15),
			(1.07, 0.285, 0.2, 0.215, 0.0, 0.38, 2.2),
			(1.18, 0.274, 0.186, 0.202, 0.004, 0.27, 2.3),
			(1.265, 0.255, 0.172, 0.188, 0.008, 0.16, 2.4),
			(1.322, 0.225, 0.152, 0.165, 0.01, 0.07, 2.4),
			(1.362, 0.172, 0.124, 0.135, 0.01, 0.0, 2.2),
			(1.392, 0.112, 0.097, 0.104, 0.01, 0.0, 2.0),
			(1.418, 0.076, 0.077, 0.082, 0.012, 0.0, 2.0),
		]
		rd = [(7.0, 6.0, 1.5, 1.39, 0.0), (-6.0, 4.0, -0.5, 1.39, 0.0)]     # where it closes: one edge over the other
		rd += [(t, w, a, 1.33, dr) for t, w, a, dr in (
			(32, 10, 1.0, -4), (-30, 11, 0.9, 5), (58, 12, 1.1, 3), (-60, 10, 1.0, -3), (88, 13, 1.2, 0), (-87, 12, 1.15, 2),
			(118, 12, 0.9, -5), (-121, 13, 0.95, 4), (150, 14, 0.8, 3), (-148, 12, 0.85, -2), (180, 15, 0.9, 0))]
		G = Garment(lv, rd, fold=0.034, seed=3.1, n=44)
		with tag(K.CLOTH, CLOAK):
			cloak = G.build([l[0] for l in lv], "cloak", hem_drop=0.6, lip=0.016)
			vlines(cloak)
		with tag(K.IRON, 0.16, grain=(1, 0, 0)):
			# the clasp at the throat
			L.lathe([(0, 0), (0.016, 0.0), (0.014, 0.008), (0, 0.011)], (0, -0.086, 1.384), None, seg=8, rot=(math.pi / 2, 0, 0), name="clasp")
		# the forearms come out through the front of the cloak; the upper arms are under it
		cloth, skin = forearm_r(ELBOW_R, HAND_R)
		for o in cloth:
			o["cls"], o["val"], o["grain"] = K.CLOTH, 0.18, tuple((HAND_R - ELBOW_R).normalized())
		for o in skin:
			o["cls"], o["val"] = K.DEFAULT, SKIN
		with tag(K.DEFAULT, BOOT, grain=(0, 1, 0)):
			boots_low(y_toe=-0.3)
		body_anchors(P)


def body_robe():
	P = "BodyRobe"
	with piece(P, "body", "a friar's or priest's habit: wide sleeves, a rope girdle with knotted ends, a scapular down the front"):
		lv = [
			(0.02, 0.29, 0.235, 0.25, 0.0, 1.0, 2.0),
			(0.22, 0.278, 0.226, 0.24, 0.0, 0.95, 2.0),
			(0.45, 0.26, 0.212, 0.226, 0.0, 0.85, 2.0),
			(0.68, 0.237, 0.196, 0.21, 0.0, 0.7, 2.05),
			(0.86, 0.21, 0.177, 0.19, 0.0, 0.5, 2.1),
			(0.97, 0.192, 0.162, 0.174, 0.0, 0.3, 2.2),
			(1.045, 0.18, 0.152, 0.164, 0.0, 0.12, 2.25),     # the girdle
			(1.09, 0.194, 0.161, 0.171, 0.0, 0.25, 2.3),      # bloused over it
			(1.16, 0.198, 0.157, 0.167, 0.003, 0.18, 2.35),
			(1.22, 0.2, 0.152, 0.163, 0.006, 0.1, 2.4),
			(1.29, 0.2, 0.145, 0.156, 0.008, 0.04, 2.4),
			(1.33, 0.184, 0.132, 0.144, 0.01, 0.0, 2.3),
			(1.365, 0.152, 0.114, 0.124, 0.01, 0.0, 2.1),
			(1.395, 0.112, 0.094, 0.1, 0.012, 0.0, 2.0),
			(1.418, 0.084, 0.08, 0.086, 0.012, 0.0, 2.0),
			(1.438, 0.07, 0.072, 0.077, 0.012, 0.0, 2.0),
		]
		rd = ridges_even(14, 6, 1.0, 1.04, w=9.0, seed=7, jitter=7, drift=5, skip_front=16)
		rd += [(t, 10, 0.5, 1.2, 0) for t in (-70, 70, 110, -110, 180)]
		G = Garment(lv, rd, fold=0.03, seed=5.7, n=40)
		zs = [l[0] for l in lv]
		with tag(K.CLOTH, ROBE):
			robe = G.build(zs, "robe", hem_drop=0.5, lip=0.014)
			vlines(robe)
		# the scapular: a straight panel hanging in front, over the folds
		with tag(K.CLOTH, ROBE * 1.15):
			rows = []
			for z in (0.12, 0.3, 0.5, 0.7, 0.86, 0.97, 1.045, 1.09, 1.16, 1.24, 1.3, 1.36):
				ths = [math.radians(a) for a in range(-26, 27, 4)]
				front = min(G.point(t, z).y for t in ths)
				row = []
				for k in range(5):
					x = -0.1 + 0.05 * k
					# follow the robe's roundness above the girdle, hang straight below
					th = math.asin(max(-0.95, min(0.95, x / G.lv(z)[0])))
					y = min(front, G.point(th, z).y) - 0.008 - 0.25 * x * x * (1 if z < 1.04 else 0)
					row.append(Vector((x * (1 + 0.15 * max(0, 0.9 - z)), y, z)))
				rows.append(row)
			# give it a thickness: a back row a little behind, joined round the edge
			front_rows = rows
			back_rows = [[p + Vector((0, 0.007, 0)) for p in r] for r in rows]
			verts, faces = [], []
			nr, nc = len(rows), 5
			for r in front_rows + back_rows:
				verts.extend(r)
			B = nr * nc
			for j in range(nr - 1):
				for i in range(nc - 1):
					a, b, c, d = j * nc + i, j * nc + i + 1, (j + 1) * nc + i + 1, (j + 1) * nc + i
					faces.append((a, b, c, d))
					faces.append((B + a, B + d, B + c, B + b))
			for j in range(nr - 1):
				for i in (0, nc - 1):
					a, d = j * nc + i, (j + 1) * nc + i
					faces.append((a, d, B + d, B + a) if i == 0 else (a, B + a, B + d, d))
			for i in range(nc - 1):
				faces.append((i, B + i, B + i + 1, i + 1))
			scap = mesh(verts, faces, "scapular")
			flip_outward(scap, (0, 0.2, 0.7))
			vlines(scap)
		# the rope girdle, its knot at the right hip and the knotted ends hanging
		with tag(K.CLOTH, ROPE, grain=(1, 0, 0)):
			belt(G, 1.045, off=0.013, r=0.011, seg=4, n=24, name="rope")
			kt = G.point(math.radians(-28), 1.045, off=0.03, fold=False)
			diamond(kt, (0.022, 0.018, 0.024), name="knot")
			for k, (dx, ln) in enumerate(((-0.012, 0.46), (0.018, 0.36))):
				pts = []
				for j in range(6):
					z = kt.z - ln * j / 5
					th = math.radians(-28) + dx * 3
					p = G.point(th, z, off=0.03 + 0.01 * j, fold=True)
					pts.append(Vector((p.x + dx, min(p.y, kt.y + 0.01) - 0.004 * j, z)))
				sweep(pts, 0.009, seg=5, name="cord", cap0=False)
				for j in (2, 4, 5):
					diamond(pts[j], (0.016, 0.016, 0.014), name="cord_knot")
		# the sleeves: wide over the forearm on the right, open at the elbow on the left (ArmReach comes out)
		with tag(K.CLOTH, ROBE):
			vlines(upper_arm(SH_R, ELBOW_R, 0.058, 0.066, seg=8, name="upper_sleeve"))
			vlines(upper_arm(SH_L, ELBOW_L, 0.058, 0.066, seg=8, name="upper_sleeve"))
			d = Vector((0.0, -0.75, -0.66)).normalized()
			o = sweep([ELBOW_L - Vector((0, 0, 0.03)), ELBOW_L + d * 0.07], [0.072, 0.092], seg=10, name="sleeve_open", rim=(0.03, 0.05))
			droop(o, ELBOW_L, d, 0.03)
		cloth, skin = forearm_r(ELBOW_R, HAND_R, wide=(0.1, 0.55))
		for o in cloth:
			o["cls"], o["val"], o["grain"] = K.CLOTH, ROBE, tuple((HAND_R - ELBOW_R).normalized())
		for o in skin:
			o["cls"], o["val"] = K.DEFAULT, SKIN
		with tag(K.DEFAULT, BOOT, grain=(0, 1, 0)):
			boots_low(y_toe=-0.272, h=0.068)
		body_anchors(P)


def body_dress():
	P = "BodyDress"
	with piece(P, "body", "a woman's long kirtle, full-skirted, a shawl over the shoulders crossed at the breast"):
		lv = [
			(0.012, 0.338, 0.285, 0.3, 0.0, 1.0, 2.0),
			(0.17, 0.33, 0.278, 0.292, 0.0, 0.95, 2.0),
			(0.38, 0.31, 0.262, 0.276, 0.0, 0.85, 2.0),
			(0.6, 0.272, 0.235, 0.25, 0.0, 0.7, 2.0),
			(0.79, 0.226, 0.196, 0.21, 0.0, 0.52, 2.05),
			(0.92, 0.182, 0.156, 0.168, 0.0, 0.3, 2.1),
			(1.0, 0.15, 0.124, 0.135, 0.0, 0.08, 2.2),
			(1.06, 0.145, 0.116, 0.126, 0.0, 0.0, 2.3),
			(1.16, 0.162, 0.13, 0.124, 0.0, 0.0, 2.3),
			(1.25, 0.168, 0.123, 0.12, 0.003, 0.0, 2.4),
			(1.3, 0.172, 0.118, 0.12, 0.006, 0.0, 2.4),
			(1.34, 0.155, 0.108, 0.114, 0.008, 0.0, 2.2),
			(1.372, 0.124, 0.094, 0.1, 0.009, 0.0, 2.1),
			(1.4, 0.09, 0.08, 0.086, 0.01, 0.0, 2.0),
			(1.425, 0.066, 0.068, 0.072, 0.012, 0.0, 2.0),
		]
		rd = ridges_even(15, 0, 1.0, 1.0, w=9.0, seed=11, jitter=6, drift=4)
		G = Garment(lv, rd, fold=0.036, seed=8.3, n=44)
		with tag(K.CLOTH, KIRTLE):
			dress = G.build([l[0] for l in lv], "kirtle", hem_drop=0.4, lip=0.014)
			vlines(dress)
			vlines(upper_arm(SH_R, ELBOW_R, 0.047, 0.044, seg=8, name="upper_sleeve"))
			vlines(upper_arm(SH_L, ELBOW_L, 0.047, 0.044, seg=8, name="upper_sleeve"))
		# the shawl: over the shoulders and upper arms, its ends crossed at the breast, a point down the back
		def shawl_hem(th):
			c = math.cos(th)
			front = math.exp(-(wrap(th) / 0.45) ** 2)
			back = math.exp(-(wrap(th - math.pi) / 0.6) ** 2)
			return 1.13 - 0.12 * front - 0.13 * back + 0.008 * math.sin(7 * th)

		skeys = [(1.0, (0.2, 0.17, 0.2)), (1.1, (0.268, 0.188, 0.205)), (1.2, (0.275, 0.182, 0.198)), (1.28, (0.255, 0.168, 0.185)),
			(1.34, (0.21, 0.145, 0.158)), (1.385, (0.142, 0.112, 0.12)), (1.43, (0.09, 0.087, 0.093))]

		def sfn(th, t):
			# t 0 at the hem .. 1 at the neck; z follows the hem round
			z = lerp(shawl_hem(th), 1.43, t ** 0.85)
			rx, ryf, ryb = keyed(skeys, z)
			s, c = math.sin(th), math.cos(th)
			ry = ryf if c > 0 else ryb
			a = 0.012 * (1 - t) * math.sin(9 * th + 1.0) + 0.006 * nz(s * 3, c * 3, z * 5)
			return Vector(((rx + a) * s, 0.01 - (ry + a) * c, z))

		def sgap(t):
			# the V at the front: wide at the neck, closed where the ends cross
			return math.radians(lerp(0.0, 48.0, smoothstep(0.35, 1.0, t)))

		n = 30
		ts = [0.0, 0.18, 0.36, 0.52, 0.66, 0.78, 0.88, 0.95, 1.0]
		rows = [gap_row(lambda th, z: sfn(th, t), None, sgap(t), n) for t in ts]
		# a turned edge all round (the hem): a row a little in and up
		hem = [p + (Vector((-p.x, 0.01 - p.y, 0)).normalized() * 0.012) + Vector((0, 0, 0.008)) for p in rows[0]]
		rows.insert(0, hem)
		with tag(K.CLOTH, SHAWL):
			sh = grid(rows, "shawl", closed=False)
			flip_outward(sh, (0, 0.01, 1.2))
			vlines(sh)
			# the crossed ends: the right end lies over the left at the breast, and hangs a little lower
			pts = [sfn(math.radians(-14), 0.55) + Vector((0.0, -0.012, 0)), sfn(math.radians(4), 0.25) + Vector((0, -0.02, 0)), sfn(math.radians(10), 0.0) + Vector((0, -0.024, -0.06))]
			o = sweep(pts, [0.03, 0.038, 0.034], seg=6, name="shawl_end", aspect=0.45, up=(0, 1, 0))
			vlines(o)
		cloth, skin = forearm_r(ELBOW_R, HAND_R, r0=0.043, r1=0.036)
		for o in cloth:
			o["cls"], o["val"], o["grain"] = K.CLOTH, KIRTLE, tuple((HAND_R - ELBOW_R).normalized())
		for o in skin:
			o["cls"], o["val"] = K.DEFAULT, SKIN
		with tag(K.DEFAULT, BOOT, grain=(0, 1, 0)):
			boots_low(xs=0.085, y_toe=-0.31, h=0.06)
		body_anchors(P)


def body_coat():
	P = "BodyCoat"
	with piece(P, "body", "a man's knee-length coat, belted, with a purse at the belt; hose and boots"):
		lv = [
			(0.47, 0.258, 0.198, 0.212, 0.0, 1.0, 2.0),
			(0.6, 0.243, 0.186, 0.202, 0.0, 0.85, 2.0),
			(0.75, 0.224, 0.17, 0.188, 0.0, 0.65, 2.1),
			(0.88, 0.203, 0.155, 0.17, 0.0, 0.42, 2.2),
			(0.965, 0.186, 0.141, 0.156, 0.0, 0.2, 2.3),
			(1.0, 0.18, 0.137, 0.15, 0.0, 0.05, 2.35),     # the belt
			(1.04, 0.185, 0.14, 0.152, 0.0, 0.08, 2.4),
			(1.14, 0.19, 0.143, 0.15, 0.002, 0.04, 2.5),
			(1.23, 0.194, 0.14, 0.146, 0.005, 0.0, 2.5),
			(1.29, 0.196, 0.134, 0.142, 0.008, 0.0, 2.4),
			(1.33, 0.18, 0.124, 0.134, 0.01, 0.0, 2.2),
			(1.365, 0.15, 0.108, 0.118, 0.01, 0.0, 2.1),
			(1.392, 0.112, 0.092, 0.1, 0.012, 0.0, 2.0),
			(1.415, 0.084, 0.08, 0.086, 0.012, 0.0, 2.0),
			(1.44, 0.074, 0.074, 0.08, 0.012, 0.0, 2.0),
		]
		rd = [(t, 7, 1.6, 0.74, 0.0) for t in (-6, 6)]        # the split at the front, between the legs
		rd += ridges_even(10, 20, 0.95, 0.99, w=10.0, seed=13, jitter=8, drift=4, skip_front=22)
		G = Garment(lv, rd, fold=0.026, seed=2.2, n=40)
		with tag(K.CLOTH, COAT):
			coat = G.build([l[0] for l in lv], "coat", hem_drop=0.5, lip=0.014, cap_bottom=True)
			vlines(coat)
			vlines(upper_arm(SH_R, ELBOW_R, 0.053, 0.048, seg=8, name="upper_sleeve"))
			vlines(upper_arm(SH_L, ELBOW_L, 0.053, 0.048, seg=8, name="upper_sleeve"))
			# a standing collar
			L.lathe([(0.0, 0.0), (0.082, 0.0), (0.084, 0.03), (0.0, 0.03)], (0, 0.012, 1.405), None, seg=12, name="collar")
		with tag(K.DEFAULT, BELT, grain=(1, 0, 0)):
			belt(G, 1.0, off=0.006, r=0.016, seg=4, n=28, name="belt")
			bk = G.point(0.0, 1.0, off=0.03, fold=False)
			chamfer_box((0.05, 0.016, 0.045), frame(bk, (1, 0, 0)), "buckle", chamfer=0.004)
			# the purse at the right hip, and a knife at the left
			pp = G.point(math.radians(-38), 0.93, off=0.035, fold=False)
			chamfer_box((0.11, 0.05, 0.12), frame(pp, (math.cos(math.radians(-38)), math.sin(math.radians(-38)), 0)), "purse", chamfer=0.018)
			kp = G.point(math.radians(52), 0.93, off=0.03, fold=False)
			sweep([kp + Vector((0, 0, 0.07)), kp + Vector((0.03, -0.02, -0.15))], [0.016, 0.011], seg=5, name="sheath", aspect=0.5, up=(0, 1, 0))
		cloth, skin = forearm_r(ELBOW_R, HAND_R, r0=0.047, r1=0.04)
		for o in cloth:
			o["cls"], o["val"], o["grain"] = K.CLOTH, COAT, tuple((HAND_R - ELBOW_R).normalized())
		for o in skin:
			o["cls"], o["val"] = K.DEFAULT, SKIN
		hose, boots = legs_and_boots()
		for o in hose:
			o["cls"], o["val"] = K.CLOTH, HOSE
			vlines(o)
		for o in boots:
			o["cls"], o["val"], o["grain"] = K.DEFAULT, BOOT, (0, 0.47, 0.88)
		body_anchors(P)


def body_small():
	P = "BodySmall"
	with piece(P, "body", "a child's smock to the knee, hose and little boots (about 1.0 m to the neck; not to be shrunk)"):
		lv = [
			(0.42, 0.2, 0.152, 0.16, 0.0, 1.0, 2.0),
			(0.55, 0.19, 0.145, 0.155, 0.0, 0.85, 2.0),
			(0.68, 0.177, 0.136, 0.147, 0.0, 0.65, 2.05),
			(0.8, 0.166, 0.127, 0.138, 0.0, 0.42, 2.1),
			(0.88, 0.158, 0.12, 0.13, 0.003, 0.15, 2.2),
			(0.93, 0.152, 0.113, 0.122, 0.006, 0.0, 2.35),
			(0.965, 0.125, 0.097, 0.105, 0.008, 0.0, 2.2),
			(0.99, 0.085, 0.075, 0.08, 0.01, 0.0, 2.0),
			(1.015, 0.055, 0.058, 0.062, 0.01, 0.0, 2.0),
		]
		rd = ridges_even(11, 10, 1.0, 0.92, w=11.0, seed=17, jitter=8, drift=5)
		G = Garment(lv, rd, fold=0.022, seed=4.4, n=36)
		with tag(K.CLOTH, SMOCK):
			sm = G.build([l[0] for l in lv], "smock", hem_drop=0.5, lip=0.012)
			vlines(sm)
			vlines(upper_arm(S_SH_R, S_ELBOW_R, 0.042, 0.038, seg=8, name="upper_sleeve"))
			vlines(upper_arm(S_SH_L, S_ELBOW_L, 0.042, 0.038, seg=8, name="upper_sleeve"))
		cloth, skin = forearm_r(S_ELBOW_R, S_HAND_R, r0=0.036, r1=0.031, scale=0.78)
		for o in cloth:
			o["cls"], o["val"], o["grain"] = K.CLOTH, SMOCK, tuple((S_HAND_R - S_ELBOW_R).normalized())
		for o in skin:
			o["cls"], o["val"] = K.DEFAULT, SKIN
		hose, boots = legs_and_boots(x=0.075, top=0.62, knee=0.44, boot_top=0.3, scale=0.72, r=(0.06, 0.05, 0.052))
		for o in hose:
			o["cls"], o["val"] = K.CLOTH, HOSE
			vlines(o)
		for o in boots:
			o["cls"], o["val"], o["grain"] = K.DEFAULT, BOOT, (0, 0.47, 0.88)
		body_anchors(P, small=True)


# ------------------------------------------------------------------ the head
def head_point(u, v, off=0.0):
	"""The skull's surface at longitude u (0 the face, + toward the figure's left, +X)
	and latitude v (-pi/2 under the jaw .. pi/2 the crown), pushed out by `off`."""
	cu, su, cv, sv = math.cos(u), math.sin(u), math.cos(v), math.sin(v)
	ax = 0.086
	ay = 0.096 if cu > 0 else 0.106
	az = 0.106 if sv > 0 else 0.11
	x, y, z = ax * su * cv, -ay * cu * cv, az * sv
	if sv < 0:
		t = -sv
		x *= 1 - 0.2 * t ** 1.6                       # the jaw a little narrower than the skull
		if cu > 0:
			y *= 1 - 0.08 * t                          # the chin stays forward
		else:
			y *= 1 - 0.5 * t ** 1.1                   # the back tucks in to the nape
			z += 0.035 * t * (-cu)                     # the nape is higher than the chin
	# the face is flatter than the skull
	if cu > 0.0 and sv > -0.55:
		y = max(y, -0.094)
	# eye sockets under the brow
	for sx in (-1, 1):
		d2 = ((u - sx * 0.36) / 0.19) ** 2 + ((v - 0.08) / 0.12) ** 2
		y += 0.014 * math.exp(-d2) * max(0.0, cu)
	# cheekbones
	for sx in (-1, 1):
		d2 = ((u - sx * 0.75) / 0.3) ** 2 + ((v + 0.12) / 0.2) ** 2
		k = 0.006 * math.exp(-d2)
		x += sx * k
		y -= k * 0.5
	p = HEAD_C + Vector((x, y, z))
	if off:
		d = (p - HEAD_C)
		d.z *= 0.8
		p = p + d.normalized() * off
	return p


def build_head():
	P = "Head"
	with piece(P, "head", "a plain head: a big nose, a heavy brow, dark eyes, ears, a neck; bald (hair is a cover)"):
		nu, nv = 16, 12
		rows = []
		for j in range(1, nv):
			v = -math.pi / 2 + math.pi * j / nv
			rows.append([head_point(TAU * i / nu, v) for i in range(nu)])
		with tag(K.DEFAULT, SKIN):
			hd = grid(rows, "head", closed=True, cap0=head_point(0, -math.pi / 2), cap1=head_point(0, math.pi / 2))
			vlines(hd)
			# the neck, down into the collar
			vlines(sweep([Vector((0, 0.018, 1.335)), Vector((0, 0.012, 1.43)), Vector((0, 0.006, 1.52))], [0.058, 0.055, 0.05], seg=8, name="neck", aspect=1.05))
			# the nose: a wedge from the brow to the tip
			secs = [(0.612, 0.007, 0.004), (0.592, 0.011, 0.014), (0.57, 0.015, 0.026), (0.553, 0.019, 0.033), (0.544, 0.016, 0.022)]
			nrows = []
			for z, w, pr in secs:
				zz = HEAD_C.z + (z - 0.585)
				base = -0.089
				nrows.append([Vector((-w, base + 0.004, zz)), Vector((0, base - pr, zz + 0.002)), Vector((w, base + 0.004, zz))])
			nverts = [p for r in nrows for p in r]
			nfaces = []
			for j in range(len(nrows) - 1):
				a, b = 3 * j, 3 * (j + 1)
				nfaces += [(a, a + 1, b + 1, b), (a + 1, a + 2, b + 2, b + 1), (a + 2, a, b, b + 2)]
			nfaces += [(0, 2, 1), (3 * (len(nrows) - 1), 3 * (len(nrows) - 1) + 1, 3 * (len(nrows) - 1) + 2)]
			nose = mesh(nverts, nfaces, "nose", smooth=False)
			flip_outward(nose, HEAD_C + Vector((0, 0.02, 0)))
			# ears
			for sx in (-1, 1):
				c = head_point(sx * math.pi / 2, -0.03) + Vector((sx * -0.002, 0.014, 0))
				blob(0.032, c, scale=(0.34, 0.6, 1.0), sub=1, name="ear")
			# the chin, a little forward and square
			blob(0.034, head_point(0, -1.0, -0.024), scale=(1.25, 0.72, 0.72), sub=1, name="chin")
		with tag(K.DEFAULT, BROW, grain=(1, 0, 0)):
			for sx in (-1, 1):
				pts = [head_point(sx * u, v, 0.003) for u, v in ((0.12, 0.22), (0.33, 0.27), (0.55, 0.24), (0.7, 0.18))]
				sweep(pts, [0.009, 0.012, 0.011, 0.007], seg=5, name="brow", aspect=0.75, up=(0, 0, 1))
		with tag(K.DEFAULT, EYE, grain=(1, 0, 0)):
			for sx in (-1, 1):
				c = head_point(sx * 0.36, 0.08, -0.002)
				diamond(c, (0.018, 0.006, 0.0085), name="eye")
		with tag(K.DEFAULT, LIP, grain=(1, 0, 0)):
			c = head_point(0, -0.33, -0.001)
			chamfer_box((0.036, 0.008, 0.006), frame(c, (1, 0, 0)), "mouth", chamfer=0.0015)
		anchor(P, "Neck", NECK)
		anchor(P, "Crown", head_point(0, math.pi / 2))


# ------------------------------------------------------------------ head coverings
def hood_like(levels, opening, peak, n=18, fold=None, lip=0.014, lining=None, rim_r=0.016, hem=None, name="hood"):
	"""A hood and its shoulder cape as one shell: sections from the hem up to the crown,
	the face opening an oval (zc, half height, half width) cut out of the front, a roll
	round the opening's edge, and a dark lining inside so the face sits in shadow."""
	fn = section_fn(levels, fold)
	zs = [l[0] for l in levels]
	zc, hh, hw = opening
	rows, gaps = [], []
	for z in zs:
		rx = keyed([(l[0], l[1]) for l in levels], z)
		g = oval_gap(z, zc, hh, hw, rx)
		gaps.append(g)
		row = gap_row(fn, z, g, n)
		if hem and z == zs[0]:
			row = [p + Vector((0, 0, hem(math.atan2(p.x, -(p.y - keyed([(l[0], l[4]) for l in levels], z)))))) for p in row]
		rows.append(row)
	if lip:
		rows.insert(0, [Vector((p.x * (1 - lip / max(0.05, math.hypot(p.x, p.y))), p.y * (1 - lip / max(0.05, math.hypot(p.x, p.y))), p.z + 0.006)) for p in rows[0]])
		gaps.insert(0, 0.0)
	top = Vector(peak)
	o = grid(rows, name, closed=False, cap1=top)
	flip_outward(o, (0, 0, zc))
	vlines(o)
	# the roll round the face opening
	loop = []
	for k, (r, g) in enumerate(zip(rows, gaps)):
		if g > 0:
			loop.append(r[0])
	for k in range(len(rows) - 1, -1, -1):
		if gaps[k] > 0:
			loop.append(rows[k][-1])
	objs = [o]
	if loop:
		lo = min(p.z for p in loop)
		hi = max(p.z for p in loop)
		bot = Vector((0, min(p.y for p in loop if p.z < lo + 0.02) - 0.004, lo - 0.008))
		tp = Vector((0, min(p.y for p in loop if p.z > hi - 0.02) - 0.004, hi + 0.008))
		path = [bot] + [p for p in loop[:len(loop) // 2]] + [tp] + [p for p in loop[len(loop) // 2:]]
		# keep the roll on the outside of the edge
		path = [p + Vector((p.x, 0, 0)).normalized() * 0.004 if abs(p.x) > 1e-4 else p for p in path]
		roll = sweep(path, rim_r, seg=5, name=name + "_roll", closed=True, aspect=0.8, up=(0, -1, 0))
		objs.append(roll)
	if lining:
		c, rad = lining
		with tag(K.CLOTH, 0.08, grain=(0, 0, 1)):
			lo_ = L.sphere(1.0, c, None, scale=rad, sub=2, name=name + "_lining")
			bm = bmesh.new()
			bm.from_mesh(lo_.data)
			M = lo_.matrix_basis
			dead = [f for f in bm.faces if (M @ f.calc_center_median()).y < c[1] - rad[1] * 0.35]
			bmesh.ops.delete(bm, geom=dead, context="FACES")
			bmesh.ops.reverse_faces(bm, faces=bm.faces)
			bm.to_mesh(lo_.data)
			bm.free()
			objs.append(lo_)
	return objs


def cover_hood():
	P = "CoverHood"
	with piece(P, "cover", "a traveller's hood pulled up, deep enough to shadow the face, with a short dagged shoulder cape"):
		lv = [
			# z     rx     ryf    ryb    cy
			(1.215, 0.286, 0.222, 0.228, 0.0),
			(1.28, 0.272, 0.2, 0.212, 0.0),
			(1.335, 0.235, 0.168, 0.18, 0.004),
			(1.39, 0.158, 0.13, 0.138, 0.008),
			(1.435, 0.117, 0.13, 0.124, 0.008),
			(1.47, 0.118, 0.158, 0.13, 0.002),
			(1.52, 0.123, 0.17, 0.136, 0.0),
			(1.575, 0.126, 0.176, 0.139, 0.0),
			(1.63, 0.124, 0.175, 0.137, 0.004),
			(1.678, 0.114, 0.166, 0.13, 0.01),
			(1.718, 0.094, 0.14, 0.116, 0.022),
			(1.75, 0.062, 0.095, 0.088, 0.04),
			(1.772, 0.03, 0.05, 0.05, 0.062),
		]

		def fold(th, z):
			k = smoothstep(1.4, 1.22, z)
			return k * (0.012 * math.sin(8 * th + 0.5) + 0.006 * math.sin(13 * th)) + 0.003 * nz(math.cos(th) * 2, math.sin(th) * 2, z * 6)

		def hem(th):
			return -0.022 * abs(math.sin(5 * th + 0.3)) ** 0.7

		with tag(K.CLOTH, HOOD):
			hood_like(lv, (1.585, 0.122, 0.088), (0, 0.092, 1.785), n=20, fold=fold, hem=hem,
				lining=((0, 0.012, 1.592), (0.11, 0.13, 0.13)), rim_r=0.013, name="hood")
			# the tail (liripipe) from the peak down the back
			vlines(sweep([Vector((0, 0.082, 1.772)), Vector((0, 0.15, 1.69)), Vector((0, 0.185, 1.55)), Vector((0.01, 0.215, 1.4)), Vector((0.02, 0.232, 1.27))],
				[0.03, 0.026, 0.021, 0.016, 0.01], seg=5, name="hood_tail"))
		anchor(P, "Neck", NECK)


def cover_cowl():
	P = "CoverCowl"
	with piece(P, "cover", "a monk's cowl thrown back, bunched round the neck, on a round shoulder cape to the elbows; a tonsure"):
		lv = [
			(1.075, 0.338, 0.262, 0.275, 0.0),
			(1.16, 0.316, 0.236, 0.25, 0.0),
			(1.25, 0.278, 0.205, 0.218, 0.002),
			(1.325, 0.228, 0.168, 0.18, 0.006),
			(1.385, 0.152, 0.128, 0.138, 0.008),
			(1.425, 0.098, 0.092, 0.1, 0.01),
		]

		def fold(th, z):
			k = smoothstep(1.4, 1.1, z)
			return k * (0.014 * math.sin(7 * th + 1.2) + 0.006 * math.sin(11 * th + 0.4)) + 0.003 * nz(math.cos(th) * 2 + 9, math.sin(th) * 2, z * 6)

		fn = section_fn(lv, fold)
		n = 26
		rows = [[fn(TAU * i / n, l[0]) for i in range(n)] for l in lv]
		rows.insert(0, [Vector((p.x * (1 - 0.014 / max(0.05, math.hypot(p.x, p.y))), p.y * (1 - 0.014 / max(0.05, math.hypot(p.x, p.y))), p.z + 0.006)) for p in rows[0]])
		# the neck hole: turned down inside
		rows.append([Vector((p.x * 0.8, 0.01 + (p.y - 0.01) * 0.8, p.z - 0.012)) for p in rows[-1]])
		with tag(K.CLOTH, COWL):
			cape = grid(rows, "cowl_cape", closed=True)
			flip_outward(cape, (0, 0, 1.2))
			vlines(cape)
			# the cowl itself, thrown back: a thick roll round the neck, higher behind
			ring = []
			for i in range(16):
				t = TAU * i / 16
				c = math.cos(t)
				ring.append(Vector((0.118 * math.sin(t), 0.012 - 0.112 * c, 1.418 + 0.035 * (1 - c) / 2)))
			radii = [0.026 + 0.022 * (1 - math.cos(TAU * i / 16)) / 2 for i in range(16)]
			roll = sweep(ring, 0.034, seg=6, name="cowl_roll", closed=True, aspect=1.25, up=(0, 0, 1))
			# fatten it behind, where the hood is bunched
			for v in roll.data.vertices:
				back = max(0.0, v.co.y - 0.02) / 0.12
				v.co.z += 0.02 * back
				v.co.y += 0.012 * back
			vlines(roll)
			# the empty hood hanging down the back
			bag = sweep([Vector((0, 0.13, 1.45)), Vector((0, 0.2, 1.36)), Vector((0, 0.235, 1.24)), Vector((0, 0.24, 1.13))],
				[0.075, 0.08, 0.06, 0.012], seg=8, name="cowl_bag", aspect=1.5, up=(1, 0, 0))
			vlines(bag)
		with tag(K.CLOTH, HAIR, grain=(0, 1, 0)):
			# the tonsure: a ring of cropped hair round a shaven crown
			def lo(u):
				c = math.cos(u)
				if c > 0.4:
					return 0.46
				if c > -0.3:
					return lerp(0.02, 0.46, smoothstep(-0.3, 0.4, c))
				return lerp(-0.6, 0.02, smoothstep(-0.95, -0.3, c))

			def hi(u):
				return 0.74 + 0.04 * math.cos(u)
			hair_band(lo, hi, 0.011, "tonsure", n=18, m=4, jag=0.03)
		anchor(P, "Neck", NECK)


def hair_band(lo, hi, off, name, n=18, m=5, us=None, closed=True, jag=0.0):
	"""Hair lying on the skull between latitudes lo(u) and hi(u), `off` thick, its edges
	tucked onto the skin; jag roughens the lower edge (a fringe)."""
	us = us or [TAU * i / n for i in range(n)]
	rows = [[head_point(u, lo(u) - jag * abs(math.sin(5.3 * u + 0.4)), 0.0015) for u in us]]
	for j in range(m):
		t = (j + 0.5) / m
		rows.append([head_point(u, lerp(lo(u) + 0.03, hi(u) - 0.03, t), off) for u in us])
	rows.append([head_point(u, hi(u), 0.0015) for u in us])
	o = grid(rows, name, closed=closed)
	return flip_outward(o, HEAD_C)


def scalp_rows(hairline, top_off, edge_off, n=16, m=5, slouch=None, bag=0.0):
	"""Rows over the skull from a hairline v = hairline(u) up to the crown, pushed out by
	edge_off at the edge growing to top_off on top; the first row is tucked onto the skull."""
	rows = []
	us = [TAU * i / n for i in range(n)]
	rows.append([head_point(u, hairline(u), 0.0015) for u in us])
	for j in range(m):
		t = j / m
		row = []
		for u in us:
			v0 = hairline(u)
			v = lerp(v0, math.pi / 2, t ** 1.1)
			off = lerp(edge_off, top_off, smoothstep(0, 1, t)) + bag * max(0.0, -math.cos(u) * 0.7 + 0.3) * math.sin(math.pi * min(1.0, t * 1.3))
			p = head_point(u, v, off)
			if slouch:
				p = p + slouch * (t ** 2)
			row.append(p)
		rows.append(row)
	top = head_point(0, math.pi / 2, top_off) + (slouch if slouch else Vector())
	return rows, top


def cover_cap():
	P = "CoverCap"
	with piece(P, "cover", "a linen coif: a close cap over the ears, baggy behind, a dark fringe under its edge"):
		def capline(u):
			c = math.cos(u)
			if c > 0.55:
				return 0.56 - 0.05 * (1 - c)
			if c > -0.25:
				return lerp(-0.34, 0.54, smoothstep(-0.25, 0.55, c))     # down over the ears
			return lerp(-0.6, -0.34, smoothstep(-0.9, -0.25, c))       # to the nape

		with tag(K.CLOTH, LINEN * 0.95, grain=(0, 1, 0)):
			rows, top = scalp_rows(capline, 0.03, 0.017, n=18, m=5, slouch=Vector((0.0, 0.03, -0.012)), bag=0.03)
			cap = grid(rows[1:], "coif", closed=True, cap1=top)
			vlines(cap)
			us = [TAU * i / 18 for i in range(18)]
			pts = [head_point(u, capline(u) + 0.01, 0.019) for u in us]
			sweep(pts, 0.008, seg=5, name="coif_hem", closed=True, aspect=1.4, up=(0, 0, 1))
		with tag(K.CLOTH, HAIR, grain=(0, 0, 1)):
			# the fringe on the brow, under the coif's edge
			us = [math.radians(a) for a in range(-80, 81, 10)]
			o = hair_band(lambda u: capline(u) - 0.17, lambda u: capline(u) + 0.03, 0.01, "fringe", m=3, us=us, closed=False, jag=0.05)
			vlines(o)
		anchor(P, "Neck", NECK)


def cover_hat():
	P = "CoverHat"
	with piece(P, "cover", "a broad-brimmed felt hat, its brim drooping before and behind"):
		zb = 1.648
		n = 28

		def band(th, extra=0.0):
			return Vector(((0.091 + extra) * math.sin(th), 0.004 - (0.107 + extra) * math.cos(th), zb))

		def brim_edge(th):
			droop = 0.022 * math.cos(th) ** 2 + 0.008 * (1 - math.cos(th) ** 2) * -1
			w = 0.006 * math.sin(5 * th + 0.4)
			return Vector(((0.205 + w) * math.sin(th), 0.006 - (0.198 + w) * math.cos(th), zb - 0.006 - droop))

		ths = [TAU * i / n for i in range(n)]
		with tag(K.CLOTH, HAT, grain=(1, 0, 0)):
			inner_top = [band(t, 0.002) + Vector((0, 0, 0.004)) for t in ths]
			mid_top = [(band(t) + brim_edge(t)) * 0.5 + Vector((0, 0, 0.002)) for t in ths]
			edge_top = [brim_edge(t) + Vector((0, 0, 0.004)) for t in ths]
			edge_bot = [brim_edge(t) - Vector((0, 0, 0.006)) for t in ths]
			mid_bot = [(band(t) + brim_edge(t)) * 0.5 - Vector((0, 0, 0.006)) for t in ths]
			inner_bot = [band(t, -0.002) - Vector((0, 0, 0.004)) for t in ths]
			brim = grid([inner_bot, mid_bot, edge_bot, edge_top, mid_top, inner_top], "hat_brim", closed=True)
		with tag(K.CLOTH, HAT, grain=(0, 0, 1)):
			crown = []
			for z, k in ((zb - 0.004, 1.0), (zb + 0.035, 1.03), (zb + 0.068, 0.98), (zb + 0.092, 0.85), (zb + 0.106, 0.58)):
				crown.append([Vector((0.095 * k * math.sin(t), 0.012 - 0.11 * k * math.cos(t), z + 0.006 * math.cos(t) - 0.008 * math.cos(2 * t) * (z > zb + 0.08))) for t in ths[::2]])
			top = Vector((0, 0.016, zb + 0.108))
			grid(crown, "hat_crown", closed=True, cap1=top)
		with tag(K.CLOTH, HAT * 0.6, grain=(1, 0, 0)):
			ring_rows = [[Vector((0.098 * math.sin(t), 0.012 - 0.113 * math.cos(t), zb + dz)) for t in ths[::2]] for dz in (0.006, 0.026)]
			grid(ring_rows, "hat_band", closed=True)
		with tag(K.CLOTH, HAIR, grain=(0, 0, 1)):
			# hair at the back and sides under the brim
			us = [TAU * i / 16 for i in range(16)]

			def hline(u):
				c = math.cos(u)
				return -0.6 if c < -0.3 else lerp(-0.6, 0.12, smoothstep(-0.3, 0.6, c))
			r0 = [head_point(u, hline(u) + 0.03 * math.sin(6 * u), 0.002) for u in us]
			r1 = [head_point(u, hline(u) + 0.06, 0.01) for u in us]
			r2 = [head_point(u, 0.48, 0.006) for u in us]
			hair = grid([r0, r1, r2], "hair", closed=True)
			vlines(hair)
		anchor(P, "Neck", NECK)


def cover_veil():
	P = "CoverVeil"
	with piece(P, "cover", "a dark veil over the head, close round the face, wrapped round the throat, falling over the shoulders"):
		vl = [
			(1.12, 0.29, 0.22, 0.235, 0.02),
			(1.22, 0.282, 0.205, 0.218, 0.02),
			(1.31, 0.245, 0.172, 0.19, 0.018),
			(1.375, 0.165, 0.13, 0.148, 0.014),
			(1.425, 0.112, 0.116, 0.124, 0.006),
			(1.462, 0.104, 0.122, 0.12, -0.002),
			(1.5, 0.103, 0.124, 0.12, -0.004),
			(1.545, 0.104, 0.124, 0.122, -0.004),
			(1.59, 0.104, 0.122, 0.122, -0.004),
			(1.635, 0.1, 0.118, 0.12, -0.002),
			(1.67, 0.09, 0.108, 0.112, 0.002),
			(1.703, 0.066, 0.082, 0.092, 0.006),
			(1.724, 0.034, 0.045, 0.058, 0.01),
		]

		def vfold(th, z):
			k = smoothstep(1.42, 1.12, z)
			return k * (0.016 * math.sin(7 * th + 0.8) + 0.008 * math.sin(12 * th)) + 0.003 * nz(math.cos(th) * 2 + 4, math.sin(th) * 2, z * 5)

		fn = section_fn(vl, vfold)
		rxk = [(l[0], l[1]) for l in vl]
		face = (1.563, 0.106, 0.074)

		def gap(z):
			g = oval_gap(z, face[0], face[1], face[2], keyed(rxk, z))
			if z < 1.37:
				g = math.radians(keyed([(1.12, 72.0), (1.22, 62.0), (1.31, 40.0), (1.37, 0.0)], z))
			return g
		n = 20
		zs = [l[0] for l in vl]
		rows = [gap_row(fn, z, gap(z), n) for z in zs]
		rows.insert(0, [Vector((p.x * (1 - 0.012 / max(0.05, math.hypot(p.x, p.y - 0.02))), 0.02 + (p.y - 0.02) * (1 - 0.012 / max(0.05, math.hypot(p.x, p.y - 0.02))), p.z + 0.008)) for p in rows[0]])
		with tag(K.CLOTH, VEIL):
			veil = grid(rows, "veil", closed=False, cap1=Vector((0, 0.012, 1.73)))
			flip_outward(veil, (0, 0.02, 1.45))
			vlines(veil)
			# a roll round the face
			fr = [k for k, z in enumerate(zs) if z > 1.4 and gap(z) > 0]
			loop = [rows[k + 1][0] for k in fr] + [rows[k + 1][-1] for k in reversed(fr)]
			lo, hi = min(p.z for p in loop), max(p.z for p in loop)
			bot = Vector((0, rows[fr[0] + 1][0].y - 0.006, lo - 0.01))
			tp = Vector((0, rows[fr[-1] + 1][0].y - 0.004, hi + 0.01))
			half = len(loop) // 2
			path = [bot] + loop[:half] + [tp] + loop[half:]
			sweep(path, 0.009, seg=5, name="veil_roll", closed=True, aspect=0.8, up=(0, -1, 0))
			# its end wrapped across the throat, from under the left cheek to over the right shoulder
			wrap_pts = []
			for th, z in ((0.75, 1.47), (0.3, 1.43), (-0.15, 1.395), (-0.6, 1.36), (-1.05, 1.33), (-1.5, 1.31)):
				p = fn(th, z)
				d = Vector((p.x, p.y - 0.01, 0)).normalized()
				wrap_pts.append(p + d * 0.014)
			w = sweep(wrap_pts, [0.03, 0.036, 0.038, 0.036, 0.032, 0.026], seg=6, name="veil_wrap", aspect=0.42, up=(0, 0, 1))
			vlines(w)
		anchor(P, "Neck", NECK)


def cover_bare():
	P = "CoverBare"
	with piece(P, "cover", "cropped hair, a ragged fringe"):
		def hairline(u):
			c = math.cos(u)
			front = 0.4 + 0.05 * abs(math.sin(4 * u))
			if c > 0.55:
				return front
			if c > -0.2:
				return lerp(0.02, front, smoothstep(-0.2, 0.55, c))      # down to the ear tops, sideburns
			return lerp(-0.62, 0.02, smoothstep(-0.95, -0.2, c))     # the nape

		with tag(K.CLOTH, HAIR, grain=(0, 1, 0)):
			rows, top = scalp_rows(lambda u: hairline(u) - 0.05 * abs(math.sin(4.7 * u + 0.3)) * max(0.2, math.cos(u)), 0.02, 0.011, n=20, m=5)
			hair = grid(rows, "hair", closed=True, cap1=top)
			# a few tufts sticking up and out, so the head's outline is hair, not a helmet
			for k, (u, v) in enumerate(((0.3, 0.9), (-0.6, 0.75), (1.3, 0.55), (-1.4, 0.5), (2.3, 0.45), (-2.5, 0.3), (3.0, 0.1))):
				a = head_point(u, v, 0.012)
				d = (a - HEAD_C).normalized()
				sweep([a - d * 0.01, a + d * 0.02 + Vector((0, 0.012, -0.006))], [0.016, 0.003], seg=4, name="tuft", cap1=False)
		anchor(P, "Neck", NECK)


# ------------------------------------------------------------------ carried things
def carry_lantern():
	P = "CarryLantern"
	with piece(P, "carry", "an iron lantern with horn panes, its little door open toward the caller's front"):
		g = HAND_R
		x, y = g.x, g.y
		z0 = 0.665                 # the base
		zt = z0 + 0.165            # the top of the panes
		with tag(K.IRON, IRONV, grain=(0, 0, 1)):
			L.lathe([(0, z0 - 0.012), (0.066, z0 - 0.012), (0.068, z0 + 0.004), (0, z0 + 0.004)], (x, y, 0), None, seg=12, name="lantern_base")
			L.lathe([(0, zt - 0.004), (0.068, zt - 0.004), (0.064, zt + 0.008), (0.03, zt + 0.045), (0.014, zt + 0.062), (0, zt + 0.064)], (x, y, 0), None, seg=12, name="lantern_cone")
			for k in range(4):
				a = math.pi / 4 + k * math.pi / 2
				p = Vector((x + 0.062 * math.cos(a), y + 0.062 * math.sin(a), 0))
				sweep([p + Vector((0, 0, z0)), p + Vector((0, 0, zt))], 0.0055, seg=4, name="lantern_bar")
			# the ring at the top, through the fist
			ring = [Vector((x, y + 0.026 * math.sin(TAU * i / 10), zt + 0.06 + 0.04 * (1 - math.cos(TAU * i / 10)) * 0.5 + 0.0)) + Vector((0.0, 0, 0)) for i in range(10)]
			ring = [Vector((x + 0.0, y + 0.024 * math.sin(TAU * i / 10), zt + 0.062 + 0.024 * (1 - math.cos(TAU * i / 10)) + (g.z - zt - 0.11) * (1 - math.cos(TAU * i / 10)) / 2)) for i in range(10)]
			sweep(ring, 0.004, seg=4, name="lantern_ring", closed=True)
			# the open door, swung out to the caller's left
			hinge = Vector((x + 0.062 * math.cos(-math.pi / 4), y + 0.062 * math.sin(-math.pi / 4), 0))
			dd = Vector((math.cos(-0.15), math.sin(-0.15), 0))
			sweep([hinge + Vector((0, 0, z0 + 0.01)), hinge + Vector((0, 0, zt - 0.01)), hinge + dd * 0.085 + Vector((0, 0, zt - 0.01)), hinge + dd * 0.085 + Vector((0, 0, z0 + 0.01))], 0.004, seg=4, name="lantern_door", closed=True)
		with tag(K.DEFAULT, HORN, grain=(0, 0, 1)):
			# horn panes on three sides (the front's door is open), each a shallow arc
			for k in (1, 2, 3):
				a0 = -math.pi / 4 + k * math.pi / 2 - math.pi / 2 + math.pi / 2
				a0 = math.pi / 4 + (k - 1) * math.pi / 2 + 0.06 + (0 if k else 0)
				ths = [a0 + (math.pi / 2 - 0.12) * i / 3 for i in range(4)]
				rows = [[Vector((x + 0.06 * math.cos(t), y + 0.06 * math.sin(t), z)) for t in ths] for z in (z0 + 0.004, zt - 0.004)]
				o = grid(rows, "pane", closed=False)
				flip_outward(o, (x, y, (z0 + zt) / 2))
				# and its back face, so the pane shows from inside through the open door
				rows2 = [[Vector((x + 0.056 * math.cos(t), y + 0.056 * math.sin(t), z)) for t in ths] for z in (z0 + 0.004, zt - 0.004)]
				o2 = grid(rows2, "pane", closed=False)
				flip_outward(o2, (x, y, (z0 + zt) / 2))
				flip(o2)
			# the candle stub
			L.lathe([(0, z0 + 0.004), (0.016, z0 + 0.004), (0.016, z0 + 0.04), (0, z0 + 0.042)], (x, y, 0), None, seg=8, name="candle")
		fz = z0 + 0.068
		with tag(K.FLAME, 1.0, flame=True):
			L.lathe([(0, -0.012), (0.011, -0.004), (0.012, 0.008), (0.006, 0.024), (0, 0.034)], (x, y, fz - 0.012), None, seg=8, name="flame")
		anchor(P, "Grip", g)
		anchor(P, "Flame", Vector((x, y, fz)))


def staff_points(top_z, bend_seed=1, foot=Vector((-0.132, -0.335, 0.0))):
	"""The shaft from its foot in the snow up through the fist (HAND_R), a little crooked."""
	g = HAND_R
	d = (g - foot)
	d = d / d.z
	pts = []
	for k in range(8):
		z = top_z * k / 7
		p = foot + d * z
		w = math.sin(math.pi * z / top_z)
		p = p + Vector((0.008 * nz(bend_seed, z * 2.0, 0.3) * w, 0.008 * nz(bend_seed + 5, z * 2.0, 0.7) * w, 0))
		pts.append(p)
	# exactly through the fist
	k = min(range(8), key=lambda i: abs(pts[i].z - g.z))
	pts[k] = Vector((g.x, g.y, pts[k].z)) if abs(pts[k].z - g.z) < 1e-3 else pts[k]
	return pts, d


def carry_staff():
	P = "CarryStaff"
	with piece(P, "carry", "a tall walking staff, knobbed at the top"):
		pts, d = staff_points(1.62, bend_seed=2)
		with tag(K.WOOD, WOODV, grain=(0, 0, 1)):
			sweep(pts, [0.016, 0.0165, 0.017, 0.0175, 0.018, 0.0185, 0.019, 0.02], seg=6, name="staff")
			blob(0.03, pts[-1] + Vector((0, 0, 0.012)), scale=(1, 1, 1.2), sub=1, name="staff_knob", seed=3, jit=0.25)
			# the iron ferrule at the foot
		with tag(K.IRON, IRONV, grain=(0, 0, 1)):
			sweep([pts[0], pts[0] + d * 0.06], [0.014, 0.017], seg=6, name="ferrule")
		anchor(P, "Grip", HAND_R)


def carry_crook():
	P = "CarryCrook"
	with piece(P, "carry", "a shepherd's crook, its hook turned out to the caller's right"):
		pts, d = staff_points(1.58, bend_seed=4)
		top = pts[-1]
		with tag(K.WOOD, WOODV, grain=(0, 0, 1)):
			c = top + Vector((-0.06, 0, 0.065))
			hook = [top + Vector((0, 0, 0.03))]
			for k in range(9):
				a = math.pi * k / 8
				hook.append(c + Vector((0.06 * math.cos(a), 0, 0.06 * math.sin(a))))
			hook.append(c + Vector((-0.064, 0, -0.04)))
			hook.append(c + Vector((-0.05, 0, -0.07)))
			allp = pts + hook
			radii = [0.016 + 0.003 * min(1, i / 7) for i in range(len(pts))] + [0.018 - 0.006 * i / len(hook) for i in range(len(hook))]
			sweep(allp, radii, seg=6, name="crook")
		with tag(K.IRON, IRONV, grain=(0, 0, 1)):
			sweep([pts[0], pts[0] + d * 0.06], [0.014, 0.017], seg=6, name="ferrule")
		anchor(P, "Grip", HAND_R)


def carry_basket():
	P = "CarryBasket"
	with piece(P, "carry", "a covered basket hung on the arm by its handle"):
		g = HAND_R
		cx, cy = g.x + 0.005, g.y - 0.06
		zb, zr = 0.62, 0.8
		n = 16

		def sect(t, z, k=1.0):
			return Vector((cx + 0.17 * k * math.sin(t), cy - 0.112 * k * math.cos(t), z))
		ths = [TAU * i / n for i in range(n)]
		with tag(K.WOOD, WICKER, grain=(0, 0, 1)):
			rows = [[sect(t, z, k) for t in ths] for z, k in ((zb, 0.86), (zb + 0.06, 0.95), (zr - 0.03, 1.0), (zr, 1.02))]
			grid(rows, "basket", closed=True, cap0=Vector((cx, cy, zb)))
			sweep([sect(t, zr + 0.004, 1.04) for t in ths], 0.012, seg=5, name="basket_rim", closed=True)
			# the handle, arching from end to end through the fist
			hp = []
			for k in range(9):
				a = math.pi * k / 8
				hp.append(Vector((cx - 0.15 * math.cos(a), g.y, zr + (g.z - zr) * math.sin(a))))
			sweep(hp, 0.011, seg=5, name="basket_handle")
		with tag(K.CLOTH, LINEN, grain=(1, 0, 0)):
			# the cloth over it, tucked at the rim and hanging in folds over the ends
			rows = []
			for k, (kk, dz) in enumerate(((1.08, -0.035), (1.06, 0.006), (0.75, 0.03), (0.35, 0.042))):
				rows.append([sect(t, zr + dz + 0.012 * math.sin(3 * t + k), kk) for t in ths])
			o = grid(rows, "basket_cloth", closed=True, cap1=Vector((cx, cy, zr + 0.046)))
		anchor(P, "Grip", g)


def carry_bundle():
	P = "CarryBundle"
	with piece(P, "carry", "a cloth bundle held at the breast, knotted on top"):
		g = HAND_R
		c = Vector((-0.04, -0.315, 1.075))
		with tag(K.CLOTH, BUNDLE, grain=(1, 0, 0)):
			nu, nv = 16, 10
			rows = []
			for j in range(1, nv):
				v = -math.pi / 2 + math.pi * j / nv
				row = []
				for i in range(nu):
					u = TAU * i / nu
					p = Vector((0.17 * math.cos(v) * math.cos(u), 0.1 * math.cos(v) * math.sin(u), 0.12 * math.sin(v) * (0.8 if v < 0 else 1.0)))
					p *= 1 + 0.1 * nz(p.x * 9, p.y * 9 + 3, p.z * 9) + 0.05 * math.sin(5 * u) * math.cos(v)
					row.append(c + p)
				rows.append(row)
			o = grid(rows, "bundle", closed=True, cap0=c + Vector((0, 0, -0.096)), cap1=c + Vector((0, 0, 0.12)))
			# the knot and its two ears
			kn = c + Vector((0.01, -0.01, 0.13))
			blob(0.026, kn, scale=(1.2, 1, 0.8), sub=1, name="bundle_knot", seed=7, jit=0.2)
			for sx in (-1, 1):
				sweep([kn, kn + Vector((sx * 0.06, -0.01, 0.045)), kn + Vector((sx * 0.085, -0.01, 0.03))], [0.016, 0.012, 0.004], seg=5, name="bundle_ear", aspect=0.5, up=(0, 1, 0))
		anchor(P, "Grip", g)


# ------------------------------------------------------------------ the reaching forearm
def arm_reach():
	P = "ArmReach"
	with piece(P, "arm", "the left forearm and hand, palm up; turns about its Elbow to reach for a bottle"):
		e = ELBOW_L
		h = HAND_L_REST
		d = (h - e).normalized()
		wrist = h - d * 0.055
		with tag(K.CLOTH, 0.2, grain=tuple(d)):
			sweep([e - d * 0.03, e + d * 0.08, wrist], [0.05, 0.047, 0.041], seg=8, name="forearm")
			sweep([wrist - d * 0.035, wrist], [0.048, 0.05], seg=8, name="forearm_cuff", rim=(0.014, 0.01))
		with tag(K.DEFAULT, SKIN, grain=tuple(d)):
			# the hand, palm up: a broad flat block, the fingers a little curled, the thumb on the inside
			side = d.cross(Vector((0, 0, 1))).normalized()      # to the hand's outer side
			up = side.cross(d).normalized()
			M = Matrix(((d.x, side.x, up.x, 0), (d.y, side.y, up.y, 0), (d.z, side.z, up.z, 0), (0, 0, 0, 1)))
			pc = wrist + d * 0.045
			chamfer_box((0.075, 0.07, 0.026), Matrix.Translation(pc) @ M, "hand", chamfer=0.009)
			fz = pc + d * 0.05 + up * 0.012
			chamfer_box((0.03, 0.066, 0.022), Matrix.Translation(fz) @ M @ Matrix.Rotation(-0.5, 4, "Y"), "fingers", chamfer=0.007)
			ins = -side if side.x > 0 else side
			ins = -side
			tb = pc - d * 0.012 + ins * 0.036
			sweep([tb, tb + d * 0.03 + up * 0.016 + ins * 0.006], [0.013, 0.011], seg=6, name="thumb")
		anchor(P, "Elbow", e)
		anchor(P, "Palm", pc + up * 0.014)


BUILDERS = [
	("BodyCloak", body_cloak), ("BodyRobe", body_robe), ("BodyDress", body_dress), ("BodyCoat", body_coat), ("BodySmall", body_small),
	("Head", build_head),
	("CoverHood", cover_hood), ("CoverCowl", cover_cowl), ("CoverCap", cover_cap), ("CoverHat", cover_hat), ("CoverVeil", cover_veil), ("CoverBare", cover_bare),
	("CarryLantern", carry_lantern), ("CarryStaff", carry_staff), ("CarryCrook", carry_crook), ("CarryBasket", carry_basket), ("CarryBundle", carry_bundle),
	("ArmReach", arm_reach),
]


# ------------------------------------------------------------------ print data: vertical lines on cloth
C_TILT = 0.88   # bake() cuts rings on CLOTH whose grain is within ~26 deg of vertical; just outside that


def split_vertical(o):
	"""bake() cuts lines along an object's grain, choosing per face the more in-plane of
	two axes across it, and cuts rings (horizontal lines) on cloth whose grain is near
	vertical. To get vertical lines everywhere on a garment, split it by the way its
	faces face (front, back, sides, the diagonals between, and up/down), and tilt each
	part's grain a little toward its faces, so bake() picks the horizontal axis. The
	parts are welded together again after the bake."""
	me = o.data
	R = o.matrix_basis.to_3x3()
	groups = {}
	for p in me.polygons:
		n = (R @ p.normal)
		h = math.hypot(n.x, n.y)
		if h < 0.3 * max(1e-6, n.length):
			k = "u"
		else:
			a = math.degrees(math.atan2(n.y, n.x)) % 360
			c = int(round(a / 90.0)) % 4
			dev = abs((a - c * 90 + 180) % 360 - 180)
			k = ("c", c) if dev <= 40 else ("d", int(a // 90) % 4)
		groups.setdefault(k, []).append(p.index)
	s = math.sqrt(1 - C_TILT * C_TILT)
	out = []
	for k, idxs in groups.items():
		if k == "u":
			ang = -90.0
		elif k[0] == "c":
			ang = k[1] * 90.0
		else:
			ang = k[1] * 90.0 + 45.0
		g = Vector((s * math.cos(math.radians(ang)), s * math.sin(math.radians(ang)), C_TILT)).normalized()
		if len(groups) == 1:
			o["grain"] = tuple(g)
			return [o]
		new = o.copy()
		new.data = o.data.copy()
		bpy.context.collection.objects.link(new)
		keep = set(idxs)
		bm = bmesh.new()
		bm.from_mesh(new.data)
		bm.faces.ensure_lookup_table()
		bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.index not in keep], context="FACES")
		bm.to_mesh(new.data)
		bm.free()
		new["grain"] = tuple(g)
		new.name = o.name + "_v"
		out.append(new)
	bpy.data.objects.remove(o, do_unlink=True)
	return out


# ------------------------------------------------------------------ assembly (as the game should do it), for the previews
LOOKS = [
	# name, body, head, carries, height, girth, stoop
	("a hooded boy with a lantern", "BodyCloak", "CoverHood", "CarryLantern", 0.84, 0.85, 0.0),
	("the shepherd, crook and cap", "BodyCoat", "CoverCap", "CarryCrook", 1.05, 1.0, 0.1),
	("Brother Anselm", "BodyRobe", "CoverCowl", "CarryLantern", 1.02, 1.25, 0.15),
	("the widow, veil and basket", "BodyDress", "CoverVeil", "CarryBasket", 0.95, 0.9, 0.15),
	("the bailiff", "BodyCoat", "CoverHat", None, 1.06, 1.25, 0.05),
	("the pedlar and his pack", "BodyCloak", "CoverHat", "CarryBundle", 1.0, 1.2, 0.2),
	("Old Wat, the soldier", "BodyCoat", "CoverBare", "CarryStaff", 1.05, 0.9, 0.4),
	("the lady's maid", "BodyDress", "CoverCap", None, 0.96, 0.9, 0.0),
]
EXTRAS = [
	("Nessa, a child", "BodySmall", "CoverHood", None, 0.7, 0.8, 0.0),
	("Alys, bareheaded", "BodySmall", "CoverBare", None, 0.72, 0.8, 0.0),
	("Ellen Wray", "BodyCloak", "CoverHood", "CarryStaff", 0.88, 0.9, 0.4),
	("the priest", "BodyRobe", "CoverBare", "CarryLantern", 1.0, 0.95, 0.2),
	("Lady Isolde, veiled", "BodyDress", "CoverVeil", None, 1.0, 0.9, 0.0),
	("Hob, hooded, with a crook", "BodyCloak", "CoverHood", "CarryCrook", 1.05, 1.0, 0.1),
]


CAPED = ("CoverHood", "CoverCowl", "CoverVeil")      # these lie on the shoulders: they widen with the body


def assembly(body, height, girth, stoop, reach=0.0):
	"""The transforms the game should use (Blender frame; the game's are the same with
	y and z swapped). Returns {part: matrix} for body, head, cover, carry, arm."""
	P = PIECES
	small = body == "BodySmall"
	k = min(1.2, max(0.6, height))
	g = min(1.5, max(0.7, girth))
	if small:
		S = Matrix.Diagonal((1.0, 1.0, 1.0, 1.0))
		hs = 0.88
		cs, ar = 0.8, 0.78
	else:
		S = Matrix.Diagonal((g, g, k, 1.0))
		hs = 1.0
		cs, ar = 1.0, 1.0
	lean = Matrix.Rotation(math.radians(-min(1.0, stoop * 2) * 9.0), 4, "X")       # forward, about the feet
	A = P[body]["anchors"]
	neck = S @ A["Neck"]
	hand = S @ A["HandR"]
	elbow = S @ A["ElbowL"]
	# head and cover: at the neck, scaled a little with the height, widened half as much as the body
	hw = hs * (1 + (g - 1) * 0.5) if not small else hs
	hk = hs * (1 + (k - 1) * 0.5) if not small else hs
	Hs = Matrix.Diagonal((hw, hw, hk, 1.0))
	head = lean @ Matrix.Translation(neck) @ Hs @ Matrix.Translation(-P["Head"]["anchors"]["Neck"])
	cw = max(hw, g) if not small else hs
	Cs = Matrix.Diagonal((cw, cw, hk, 1.0))
	cover_m = lean @ Matrix.Translation(neck) @ Cs @ Matrix.Translation(-P["Head"]["anchors"]["Neck"])
	carry = lean @ Matrix.Translation(hand) @ Matrix.Diagonal((cs, cs, cs, 1)) @ Matrix.Translation(-HAND_R)
	# the arm: a hinge at the elbow turns about X; the forearm is scaled as the body is (or shrunk for a child)
	As = S if not small else Matrix.Diagonal((ar, ar, ar, 1))
	arm = lean @ Matrix.Translation(elbow) @ Matrix.Rotation(math.radians(reach), 4, "X") @ As @ Matrix.Translation(-P["ArmReach"]["anchors"]["Elbow"])
	return dict(body=lean @ S, head=head, cover=head, caped=cover_m, carry=carry, arm=arm)


# ------------------------------------------------------------------ previews
NAVY = (0.10, 0.13, 0.25)
PAPER = (0.945, 0.918, 0.851)


def preview_colour(o):
	if o.get("flame"):
		return (1.0, 0.55, 0.15, 1)
	if o.get("ghost"):
		return (0.8, 0.8, 0.8, 1)
	v = float(o.get("val", 0.5))
	t = 0.12 + 0.88 * min(1.0, max(0.0, (v - 0.08) / 0.8)) ** 0.8
	c = [L.lin((NAVY[i] + (PAPER[i] - NAVY[i]) * t,) * 3)[0] for i in range(3)]
	return (c[0], c[1], c[2], 1)


def setup_preview():
	s = bpy.context.scene
	s.render.engine = "BLENDER_WORKBENCH"
	sh = s.display.shading
	sh.light = "STUDIO"
	sh.color_type = "OBJECT"
	sh.show_shadows = True
	sh.shadow_intensity = 0.45
	sh.show_cavity = True
	sh.cavity_type = "BOTH"
	sh.cavity_ridge_factor = 1.0
	sh.cavity_valley_factor = 1.4
	sh.show_object_outline = True
	sh.object_outline_color = (0.03, 0.04, 0.09)
	sh.show_specular_highlight = False
	s.display.light_direction = (-0.35, -0.75, 0.56)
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


def place_copies(pname, M, made):
	for o in bpy.data.objects:
		if o.type == "MESH" and o.get("piece") == pname and not o.get("copy"):
			d = o.copy()
			d["copy"] = True
			bpy.context.scene.collection.objects.link(d)
			d.matrix_basis = M @ o.matrix_basis
			d.hide_render = False
			d.color = preview_colour(o)
			made.append(d)


def assemble(look, at, made, reach=0.0, face=0.0):
	name, body, cover, carry, h, g, st = look
	T = Matrix.Translation(at) @ Matrix.Rotation(face, 4, "Z")
	A = assembly(body, h, g, st, reach)
	place_copies(body, T @ A["body"], made)
	place_copies("Head", T @ A["head"], made)
	place_copies(cover, T @ A["caped" if cover in CAPED else "cover"], made)
	if carry:
		place_copies(carry, T @ A["carry"], made)
	place_copies("ArmReach", T @ A["arm"], made)


def shot(cam, path, w, h, loc, look, fov=None, ortho=None):
	s = bpy.context.scene
	s.render.resolution_x, s.render.resolution_y = w, h
	cam.location = loc
	L.look(cam, Vector(look))
	if ortho:
		cam.data.type = "ORTHO"
		cam.data.ortho_scale = ortho
	else:
		cam.data.type = "PERSP"
		cam.data.angle_y = math.radians(fov or 30)
	s.render.filepath = path
	bpy.ops.render.render(write_still=True)
	print("PREVIEW", path)


def render_previews():
	os.makedirs(PREVIEWS, exist_ok=True)
	cam = setup_preview()
	originals = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece")]
	for o in originals:
		o.hide_render = True
	with grab() as gsn:
		L.box((14, 8, 0.02), (0, 2, -0.01), None, name="snow")
	for o in gsn.objs:
		o["ghost"] = True
		o.color = (0.93, 0.92, 0.9, 1)

	def clear(made):
		for o in made:
			bpy.data.objects.remove(o, do_unlink=True)
		made.clear()

	made = []
	# the eight callers, side by side, from the front and a little above
	sp = 0.95
	for i, lk in enumerate(LOOKS):
		assemble(lk, Vector(((i - 3.5) * sp, 0, 0)), made)
	shot(cam, os.path.join(PREVIEWS, "callers_front.png"), 1800, 600, (0, -13.0, 1.5), (0, 0, 0.92), fov=11)
	shot(cam, os.path.join(PREVIEWS, "callers_3q.png"), 1800, 600, (-5.5, -11.8, 1.9), (0, 0, 0.9), fov=11.5)
	clear(made)
	for i, lk in enumerate(EXTRAS):
		assemble(lk, Vector(((i - 2.5) * sp, 0, 0)), made)
	shot(cam, os.path.join(PREVIEWS, "callers_more.png"), 1500, 600, (0, -11.5, 1.5), (0, 0, 0.92), fov=11)
	clear(made)
	# from the hatch: the eye at 1.5 m, 1.6 m away, looking a little down (the game's camera is about 60 deg)
	for k, lk in enumerate((LOOKS[0], LOOKS[2], LOOKS[3])):
		assemble(lk, Vector((0, 0, 0)), made, reach=(0 if k != 1 else 35))
		shot(cam, os.path.join(PREVIEWS, "_hatch%d.png" % k), 640, 760, (0, -1.6, 1.5), (0, 0, 1.18), fov=58)
		clear(made)
	stack_h([os.path.join(PREVIEWS, "_hatch%d.png" % k) for k in range(3)], os.path.join(PREVIEWS, "hatch_view.png"))
	# the kit laid out: bodies; heads under each cover; carried things; the arm's reach
	for view in range(2):
		for i, b in enumerate(("BodyCloak", "BodyRobe", "BodyDress", "BodyCoat", "BodySmall")):
			M = Matrix.Translation(((i - 2) * 0.8, 0, 0)) @ Matrix.Rotation(-math.pi / 2 * view, 4, "Z")
			place_copies(b, M, made)
			place_copies("ArmReach", M @ Matrix.Translation(PIECES[b]["anchors"]["ElbowL"] - ELBOW_L), made)
		shot(cam, os.path.join(PREVIEWS, "_b%d.png" % view), 1500, 520, (0, -8.0, 1.2), (0, 0, 0.8), fov=12.5)
		clear(made)
	stack_v([os.path.join(PREVIEWS, "_b0.png"), os.path.join(PREVIEWS, "_b1.png")], os.path.join(PREVIEWS, "kit_bodies.png"))
	tiles = []
	for view in range(3):
		for i, c in enumerate(("CoverHood", "CoverCowl", "CoverCap", "CoverHat", "CoverVeil", "CoverBare", None)):
			place_copies("Head", Matrix.Identity(4), made)
			if c:
				place_copies(c, Matrix.Identity(4), made)
			p = os.path.join(PREVIEWS, "_t%d_%d.png" % (view, i))
			eye = [(0, -1.6, 1.62), (-1.0, -1.25, 1.7), (-1.6, 0.0, 1.6)][view]
			shot(cam, p, 300, 360, eye, (0, 0, 1.53), fov=17)
			tiles.append(p)
			clear(made)
	tile(tiles, 7, os.path.join(PREVIEWS, "kit_heads.png"))
	for i, c in enumerate(("CarryLantern", "CarryStaff", "CarryCrook", "CarryBasket", "CarryBundle")):
		place_copies(c, Matrix.Translation(((i - 2) * 0.55 - HAND_R.x, 0, 0)), made)
	shot(cam, os.path.join(PREVIEWS, "kit_carried.png"), 1400, 600, (0, -6.5, 1.5), (0, -0.3, 0.92), fov=17)
	clear(made)
	# the reach: the same figure at 0, 30, 60 and 90 degrees, from the side
	for i, deg in enumerate((0, 30, 60, 90)):
		assemble(EXTRAS[2] if False else LOOKS[7], Vector(((i - 1.5) * 0.9, 0, 0)), made, reach=deg, face=-math.pi / 2)
	shot(cam, os.path.join(PREVIEWS, "kit_reach.png"), 1400, 520, (0, -9.0, 1.3), (0, 0, 1.0), fov=10)
	clear(made)
	for o in gsn.objs:
		bpy.data.objects.remove(o, do_unlink=True)
	for o in originals:
		o.hide_render = False
	bpy.data.objects.remove(cam, do_unlink=True)


# ------------------------------------------------------------------ the print, roughly (EEVEE): what the game's PrintInk shader does with the baked data
INK = (30 / 255, 36 / 255, 72 / 255)
PAPERP = (241 / 255, 234 / 255, 217 / 255)
AMBER = "ec9634"
PERIOD = {K.DEFAULT: 0.02, K.WOOD: 0.016, K.PLASTER: 0.03, K.IRON: 0.012, K.CLOTH: 0.012}


def print_material(cls, flame=False):
	name = "print_flame" if flame else "print_%d" % cls
	if name in bpy.data.materials:
		return bpy.data.materials[name]
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for nd in list(nt.nodes):
		nt.nodes.remove(nd)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	em = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(em.outputs[0], out.inputs["Surface"])
	if flame:
		em.inputs["Color"].default_value = L.lin(AMBER)
		return m

	def op(kind, a, b=None, clamp=False):
		n = nt.nodes.new("ShaderNodeMath")
		n.operation = kind
		n.use_clamp = clamp
		for i, v in enumerate((a, b)):
			if v is None:
				continue
			if isinstance(v, (int, float)):
				n.inputs[i].default_value = v
			else:
				nt.links.new(v, n.inputs[i])
		return n.outputs[0]
	diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
	diff.inputs["Color"].default_value = (1, 1, 1, 1)
	s2r = nt.nodes.new("ShaderNodeShaderToRGB")
	nt.links.new(diff.outputs[0], s2r.inputs[0])
	bw = nt.nodes.new("ShaderNodeRGBToBW")
	nt.links.new(s2r.outputs["Color"], bw.inputs[0])
	vc = nt.nodes.new("ShaderNodeVertexColor")
	vc.layer_name = "Col"
	sep = nt.nodes.new("ShaderNodeSeparateColor")
	nt.links.new(vc.outputs["Color"], sep.inputs[0])
	albedo = op("POWER", sep.outputs[0], 1 / 2.2)          # the attribute node gives linear; the shader reads the stored sRGB value
	tone = op("MULTIPLY", op("MULTIPLY", albedo, bw.outputs[0]), 2.0)     # exposure 2.0
	t = op("DIVIDE", op("SUBTRACT", tone, 0.06), 0.39, clamp=True)        # solid below 0.06, paper above 0.45
	w = op("ADD", op("MULTIPLY", op("SUBTRACT", 1.0, t), 0.9), 0.05)
	uv = nt.nodes.new("ShaderNodeUVMap")
	uv.uv_map = "Lines"
	sx = nt.nodes.new("ShaderNodeSeparateXYZ")
	nt.links.new(uv.outputs[0], sx.inputs[0])
	f = op("FRACT", op("DIVIDE", sx.outputs[0], PERIOD.get(cls, 0.02)))
	lines = op("LESS_THAN", f, w)
	cov = op("MULTIPLY", op("MAXIMUM", lines, op("LESS_THAN", tone, 0.06)), op("LESS_THAN", tone, 0.45))
	mix = nt.nodes.new("ShaderNodeMix")
	mix.data_type = "RGBA"
	nt.links.new(cov, mix.inputs[0])
	mix.inputs[6].default_value = L.lin(PAPERP)
	mix.inputs[7].default_value = L.lin(INK)
	nt.links.new(mix.outputs[2], em.inputs["Color"])
	return m


def render_print():
	"""The hatch's view and the eight callers, printed (roughly) as the game will print them."""
	s = bpy.context.scene
	s.render.engine = "BLENDER_EEVEE_NEXT"
	s.eevee.taa_render_samples = 8
	s.render.film_transparent = True
	s.render.image_settings.color_mode = "RGBA"
	s.view_settings.view_transform = "Standard"
	w = bpy.data.worlds.new("night")
	w.color = (0.035, 0.035, 0.035)
	s.world = w
	cam = bpy.data.objects.new("pcam", bpy.data.cameras.new("pcam"))
	s.collection.objects.link(cam)
	s.camera = cam
	cam.data.sensor_fit = "VERTICAL"
	cam.data.clip_start = 0.01
	originals = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece")]
	for o in originals:
		o.hide_render = True
	lights = []

	def light(kind, loc, energy, target=None, colour=(1, 1, 1)):
		ld = bpy.data.lights.new("l", kind)
		ld.energy = energy
		ld.color = colour
		if kind == "POINT":
			ld.shadow_soft_size = 0.02
		lo = bpy.data.objects.new("l", ld)
		s.collection.objects.link(lo)
		lo.location = loc
		if target is not None:
			L.look(lo, Vector(target))
		lights.append(lo)
		return lo

	def dress(made):
		for o in made:
			o.data = o.data.copy()
			o.data.materials.clear()
			o.data.materials.append(print_material(int(o.get("cls", 0)), bool(o.get("flame"))))

	def lantern_lights(made):
		for o in made:
			if o.get("flame"):
				c = sum((o.matrix_world @ v.co for v in o.data.vertices), Vector()) / len(o.data.vertices)
				light("POINT", c + Vector((0, -0.04, 0.02)), 6.0, colour=(1.0, 0.8, 0.6))

	def clear(made):
		for o in made:
			me = o.data
			bpy.data.objects.remove(o, do_unlink=True)
			if me.users == 0:
				bpy.data.meshes.remove(me)
		made.clear()
		for lo in lights:
			bpy.data.objects.remove(lo, do_unlink=True)
		lights.clear()

	made = []
	paths = []
	for k, lk in enumerate((LOOKS[0], LOOKS[2], LOOKS[3], LOOKS[6])):
		assemble(lk, Vector((0, 0, 0)), made, reach=(35 if k == 1 else 0))
		dress(made)
		# the hatch's spill: a warm light at the hatch, in front of the caller and a little above
		light("POINT", (0.05, -1.25, 1.55), 75.0, colour=(1.0, 0.85, 0.7))
		light("SUN", (0, 0, 5), 0.25, target=(1.5, 1.0, 0))      # the moon, behind, from the right
		lantern_lights(made)
		p = os.path.join(PREVIEWS, "_ph%d.png" % k)
		shot(cam, p, 520, 700, (0, -1.6, 1.5), (0, 0, 1.18), fov=58)
		paths.append(p)
		clear(made)
	over_paper(paths)
	stack_h(paths, os.path.join(PREVIEWS, "print_hatch.png"))
	sp = 0.95
	for i, lk in enumerate(LOOKS):
		assemble(lk, Vector(((i - 3.5) * sp, 0, 0)), made)
	dress(made)
	for i in range(8):
		light("POINT", ((i - 3.5) * sp, -1.3, 1.55), 75.0, colour=(1.0, 0.85, 0.7))
	light("SUN", (0, 0, 5), 0.25, target=(1.5, 1.0, 0))
	lantern_lights(made)
	p = os.path.join(PREVIEWS, "print_callers.png")
	shot(cam, p, 1800, 600, (0, -13.0, 1.5), (0, 0, 0.92), fov=11)
	over_paper([p])
	clear(made)
	for o in originals:
		o.hide_render = False
	bpy.data.objects.remove(cam, do_unlink=True)


def over_paper(paths):
	"""Lay transparent renders on the paper colour."""
	import numpy as np
	for p in paths:
		a = _load(p)
		al = a[..., 3:4]
		bg = np.array(PAPERP + (1.0,), dtype=np.float32)
		out = a * al + bg * (1 - al)
		out[..., 3] = 1
		_save(out, p, [])


def _load(p):
	import numpy as np
	im = bpy.data.images.load(p)
	a = np.array(im.pixels[:], dtype=np.float32).reshape(im.size[1], im.size[0], 4)
	bpy.data.images.remove(im)
	return a


def _save(a, out, paths):
	im = bpy.data.images.new("sheet", a.shape[1], a.shape[0], alpha=False)
	im.pixels = a.ravel()
	im.filepath_raw = out
	im.file_format = "PNG"
	im.save()
	bpy.data.images.remove(im)
	for p in paths:
		os.remove(p)
	print("PREVIEW", out)


def stack_v(paths, out):
	import numpy as np
	arrs = [_load(p) for p in paths]
	_save(np.concatenate(arrs[::-1], axis=0), out, paths)


def tile(paths, cols, out):
	import numpy as np
	arrs = [_load(p) for p in paths]
	rows = [np.concatenate(arrs[r * cols:(r + 1) * cols], axis=1) for r in range(len(arrs) // cols)]
	_save(np.concatenate(rows[::-1], axis=0), out, paths)


def stack_h(paths, out):
	import numpy as np
	arrs = [_load(p) for p in paths]
	_save(np.concatenate(arrs, axis=1), out, paths)


# ------------------------------------------------------------------ joining and export
def triangulate(o):
	bm = bmesh.new()
	bm.from_mesh(o.data)
	bmesh.ops.triangulate(bm, faces=bm.faces[:], quad_method="BEAUTY", ngon_method="BEAUTY")
	bm.to_mesh(o.data)
	bm.free()


def weld(o):
	"""Put the parts split for the line bake back together (UVs and colours stay per corner)."""
	bm = bmesh.new()
	bm.from_mesh(o.data)
	bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
	bm.to_mesh(o.data)
	bm.free()


def to_unity(v):
	"""This file's figure frame -> the figure's frame in Unity (after the half turn)."""
	return (round(v[0], 4), round(v[2], 4), round(v[1], 4))


LAYOUT = {"body": 0.0, "head": 2.0, "cover": 2.0, "carry": 4.0, "arm": 6.0}


def finish():
	stats = {}
	col = {}
	for pname, P in PIECES.items():
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname and not o.get("copy")]
		if not objs:
			continue
		kind = P["kind"]
		row = col.setdefault(kind, 0)
		col[kind] += 1
		off = Vector((row * 0.9, LAYOUT[kind], 0))
		kinds = {}
		for o in objs:
			kinds.setdefault(o.get("kind", "Ink"), []).append(o)
		root = bpy.data.objects.new(pname, None)
		bpy.context.scene.collection.objects.link(root)
		root.location = EXPORT_ROT.to_3x3() @ off
		root.empty_display_size = 0.1
		st = dict(kind=kind, what=P["what"], objects={}, anchors={})
		lo = Vector((1e9, 1e9, 1e9))
		hi = -lo
		for kd, lst in sorted(kinds.items()):
			for o in lst:
				o.hide_render = False
			if len(lst) > 1:
				with bpy.context.temp_override(active_object=lst[0], selected_editable_objects=lst, selected_objects=lst):
					bpy.ops.object.join()
			o = lst[0]
			o.name = "%s__%s" % (pname, kd)
			o.data.name = o.name
			o.data.transform(o.matrix_basis)
			o.matrix_basis = Matrix.Identity(4)
			weld(o)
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
		st["budget"] = BUDGET[kind]
		ulo, uhi = to_unity(lo), to_unity(hi)
		st["bounds_unity"] = [ulo, uhi]
		st["size_unity"] = [round(uhi[i] - ulo[i], 3) for i in range(3)]
		stats[pname] = st
	return stats


# ------------------------------------------------------------------ reading the FBX back
def verify(path):
	"""Read the FBX with Blender's own parser, as Unity will see it (Unity flips x on import),
	and print the facts the README states."""
	from io_scene_fbx import parse_fbx
	root, ver = parse_fbx.parse(path)

	def child(e, name):
		for c in e.elems:
			if c.id == name:
				return c
		return None

	def props70(e):
		out = {}
		p70 = child(e, b"Properties70")
		if p70 is None:
			return out
		for p in p70.elems:
			key = p.props[0].decode()
			out[key] = p.props[4:]
		return out

	gs = props70(child(root, b"GlobalSettings"))
	print("FBX GlobalSettings: UpAxis %s FrontAxis %s CoordAxis %s UnitScaleFactor %s" % (gs.get("UpAxis"), gs.get("FrontAxis"), gs.get("CoordAxis"), gs.get("UnitScaleFactor")))
	objs = child(root, b"Objects")
	models, geoms = {}, {}
	for e in objs.elems:
		if e.id == b"Model":
			name = e.props[1].split(b"\x00")[0].decode()
			pr = props70(e)
			models[e.props[0]] = dict(name=name, type=e.props[2].decode(), t=tuple(pr.get("Lcl Translation", (0, 0, 0))), r=tuple(pr.get("Lcl Rotation", (0, 0, 0))), s=tuple(pr.get("Lcl Scaling", (1, 1, 1))))
		elif e.id == b"Geometry":
			v = child(e, b"Vertices").props[0]
			geoms[e.props[0]] = [(v[i], v[i + 1], v[i + 2]) for i in range(0, len(v), 3)]
	parent, geom_of = {}, {}
	for c in child(root, b"Connections").elems:
		if c.props[0] == b"OO":
			a, b = c.props[1], c.props[2]
			if a in geoms and b in models:
				geom_of[b] = a
			elif a in models:
				parent[a] = b
	bad = [m["name"] for m in models.values() if any(abs(x) > 1e-6 for x in m["r"]) or any(abs(x - 1) > 1e-6 for x in m["s"])]
	print("models with a rotation or scale:", bad or "none")
	byname = {m["name"]: k for k, m in models.items()}
	facts = {}
	for mid, m in models.items():
		if m["type"] != "Mesh":
			continue
		if any(abs(x) > 1e-6 for x in m["t"]):
			print("mesh with an offset:", m["name"], m["t"])
		vs = geoms[geom_of[mid]]
		u = [(-x, y, z) for x, y, z in vs]       # Unity's import flips x
		lo = [min(p[i] for p in u) for i in range(3)]
		hi = [max(p[i] for p in u) for i in range(3)]
		facts[m["name"]] = (lo, hi, u)
		print("  %-26s x %6.3f..%6.3f  y %6.3f..%6.3f  z %6.3f..%6.3f  (%d verts)" % (m["name"], lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], len(u)))
	anchors = {}
	for mid, m in models.items():
		if "__Anchor_" in m["name"]:
			t = m["t"]
			anchors[m["name"]] = (-t[0], t[1], t[2])
	for k in sorted(anchors):
		print("  %-30s Unity (%.3f, %.3f, %.3f)" % ((k,) + tuple(anchors[k])))
	# the face: where is the nose? (the head's most forward vertex)
	lo, hi, u = facts["Head__Ink"]
	front = min(u, key=lambda p: p[2])
	print("Head: the most forward point (the nose tip) is at Unity", tuple(round(c, 3) for c in front), "-> the face looks toward", "-z" if front[2] < 0 else "+z")
	# the right hand: the body's HandR anchor
	hr = anchors["BodyCloak__Anchor_HandR"]
	print("BodyCloak HandR at Unity x %.3f (%s of the figure's middle; the figure faces -z, so its right is -x)" % (hr[0], "-x" if hr[0] < 0 else "+x"))
	# the reach: turn the palm about the elbow with Unity's AngleAxis(+40, right) (the right-hand rule, numerically)
	e, p = Vector(anchors["ArmReach__Anchor_Elbow"]), Vector(anchors["ArmReach__Anchor_Palm"])
	r = p - e
	for deg in (40, -40):
		a = math.radians(deg)
		ax = Vector((1, 0, 0))
		r2 = r * math.cos(a) + ax.cross(r) * math.sin(a) + ax * ax.dot(r) * (1 - math.cos(a))
		print("ArmReach: AngleAxis(%+d, Vector3.right) about the elbow moves the palm from %s to %s (up %+.3f, forward %+.3f)" % (deg, tuple(round(c, 3) for c in p), tuple(round(c, 3) for c in e + r2), r2.y - r.y, -(r2.z - r.z)))
	return facts, anchors


def main():
	L.reset()
	for o in list(bpy.data.objects):
		bpy.data.objects.remove(o, do_unlink=True)
	for name, fn in BUILDERS:
		if ONLY and name not in ONLY:
			continue
		fn()
		bpy.context.view_layer.update()
		K.finish_tags()
		U.apply_modifiers()
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == name]
		for o in list(objs):
			if o.get("vlines"):
				split_vertical(o)
		bpy.context.view_layer.update()
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == name]
		# bake now, in the figure's own frame (only this piece is visible to the bake)
		hidden = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") != name and not o.hide_render]
		for o in hidden:
			o.hide_render = True
		U.bake()
		for o in hidden:
			o.hide_render = False
	if PREVIEWS and not ONLY:
		render_previews()
		render_print()
	stats = finish()
	for k, v in stats.items():
		flag = "" if v["tris"] < v["budget"] else "   OVER BUDGET"
		print("PIECE %-13s tris %5d / %5d  size %s  %s%s" % (k, v["tris"], v["budget"], v["size_unity"], " ".join("%s=%d" % (a.split("__")[1], b) for a, b in v["objects"].items()), flag))
	print("TOTAL TRIS", sum(v["tris"] for v in stats.values()))
	if STATS:
		os.makedirs(os.path.dirname(os.path.abspath(STATS)), exist_ok=True)
		json.dump(stats, open(STATS, "w"), indent=1)
	os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
	U.export(OUT)
	if VERIFY:
		verify(OUT)


main()
