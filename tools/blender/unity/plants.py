"""The ten witch's plants on the bench under the window, each in three growth
stages, with the parts the herbalist cuts as separate objects.

	[PLANTS_PREVIEW=<dir>] [PLANTS_ONLY=Mandrake,Fern] \
	xvfb-run -a blender -b --factory-startup --python tools/blender/unity/plants.py -- <out.fbx>

Every object stands on the soil centre of its pot: origin (0, 0, 0), up +Z,
metres. Names:

	<Plant>__<Stage>__Leaves     stems and foliage: what wilts (Pot paints it
	                             by the plant's mood). Several tints per vertex
	<Plant>__<Stage>__Flowers    blossoms that are not cut: flowers, buds,
	                             calyces, which keep their own colours
	<Plant>__<Stage>__Root       the crown at the soil (Mandrake, Fern, Hellebore)
	<Plant>__3__Part_<i>         i = 0..4: one cutting each (a berry, a root
	                             limb, a pod ...). Show Part_0 .. Part_(n-1)
	                             for n cuttings left: the order spreads them
	                             round the plant

Stages: 1 sprout (seed leaves, 3-6 cm), 2 young (half size, no parts),
3 bearing (full size, five parts).

Built procedurally from a few primitives (tapered tubes with parallel-
transported frames, leaf sheets with a folded midrib, lathed bells, pods and
roots), all written straight into per-object vertex lists. Leaves and petals
are two sheets 1.2 mm apart with opposite windings, so they print from both
sides whatever the shader culls and their normals always face outward.

unity_export.bake() then writes the print data (class LIVING, line UVs) and
this script overwrites the vertex colour per face with each face's tint, so
one mesh can carry several colours (a leaf's upper side, its underside, its
stem; a berry and its calyx). Faces tinted with
a GLOW colour (the fern-seed) get alpha 1, which the Living shader lights by
itself.

With PLANTS_PREVIEW set it also renders contact sheets (Cycles, emission only:
the toon shading is computed in the material, so it renders in seconds).
"""
import bpy, math, os, random, sys, zlib, json
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "concepts"))
sys.path.insert(0, HERE)
import lib as L
import house_kit as K
import unity_export as U

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else os.path.join(HERE, "..", "..", "..", "art", "staging", "plants", "Plants.fbx")
PREVIEW = os.environ.get("PLANTS_PREVIEW")
ONLY = [s for s in os.environ.get("PLANTS_ONLY", "").split(",") if s]

V = Vector
TAU = math.tau
GOLD = math.radians(137.508)
UP = V((0, 0, 1))
O = V((0, 0, 0))
TH = 0.0012          # leaf thickness: the gap between a leaf's two sheets
RIM_R, RIM_Z = 0.095, 0.03   # keep clear of a pot rim this wide and this high above the soil
rad = math.radians

# ------------------------------------------------------------------ colours
# Muted botanical tints for a hand-coloured print: clear enough to read on the
# cream paper and the bistre bench, never brighter than a watercolour wash.
PAL = {
	"Mandrake": dict(leaf="4e7a3c", under="87a56a", root="c9a77b", rootdark="9c7a52", flower="8467b0", flower_in="5a4486"),
	"Belladonna": dict(leaf="537a3a", under="8ba46b", stem="737a48", bell="7b4d6b", bell_in="4f3444", calyx="6b8b3d", berry="2b1931", shine="d8cde2"),
	"Wolfsbane": dict(leaf="3f6a43", under="78997b", stem="5c7a48", flower="4b58a8", mouth="25295b", bud="5d6aa8", tuber="5b4331", tuber_top="7a5e42"),
	"Vervain": dict(leaf="62824a", under="90a777", stem="789a56", flower="c2aee0", bud="9d7fb3"),
	"Yarrow": dict(leaf="5d8a4c", under="8aab77", stem="7b9a5a", flower="efe8d8", flower2="e3dac6"),
	"Fern": dict(leaf="4d8648", under="7fa56f", stem="6c7a42", scale="7a5a3a", seed="f2c23c"),
	"Henbane": dict(leaf="768a5a", under="a6b08b", stem="8a9662", flower="ddcc86", heart="40203b", vein="7d4568", pod="aaa66d", podtip="86965a"),
	"Mugwort": dict(leaf="557a4f", under="c6cdbf", young="91a78c", stem="8a5552", bud="9c6e56"),
	"Rue": dict(leaf="6c998b", under="a0beb2", stem="87a080", sprig="88b8a4", flower="d8c03e", eye="a3a548"),
	"Hellebore": dict(leaf="2f5a3d", under="617f67", stem="6e6a48", flower="e4e9d2", flower_base="c3d3a2", stamen="d9c963", carpel="86a050", root="2e2528"),
}
GLOW = {PAL["Fern"]["seed"]}


# ------------------------------------------------------------------ geometry
def perp(axis):
	axis = V(axis).normalized()
	ref = UP if abs(axis.z) < 0.9 else V((1, 0, 0))
	x = (ref - axis * ref.dot(axis)).normalized()
	return x, axis.cross(x)


def sph(az, el):
	"""Unit vector at azimuth az (from +X toward +Y) and elevation el."""
	return V((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))


def up_normal(a):
	"""The leaf normal for a blade running along a: as near to +Z as it can be."""
	a = V(a).normalized()
	s = UP.cross(a)
	if s.length < 1e-4:
		s = V((1, 0, 0))
	return a.cross(s.normalized()).normalized()


def polyline(p0, d0, length, n=6, bend=(0, 0, 0), wander=0.0, r=None):
	"""A stem: n segments from p0, heading d0, turned a little by bend each step."""
	pts = [V(p0)]
	d = V(d0).normalized()
	b = V(bend)
	dl = length / n
	for k in range(n):
		w = V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-0.3, 0.3))) * wander if r else V()
		d = (d + b * (1.0 / n) + w).normalized()
		pts.append(pts[-1] + d * dl)
	return pts


def at(pts, t):
	"""Point and tangent at fraction t of a polyline (by segment)."""
	n = len(pts) - 1
	x = max(0.0, min(1.0, t)) * n
	i = min(int(x), n - 1)
	f = x - i
	return pts[i].lerp(pts[i + 1], f), (pts[i + 1] - pts[i]).normalized()


def shape(peak=0.4, power=0.9, w=0.3):
	"""Leaf outline: half-width (as a fraction of the length) at t along it,
	widest at `peak`, 0 at both ends; power < 1 rounds it, > 1 sharpens it."""
	e = math.log(0.5) / math.log(peak)
	return lambda t: w * math.sin(math.pi * (t ** e)) ** power


def lobed(n, w, depth=0.5, peak=0.45, sweep=0.3, base=0.0, power=0.8):
	"""Row widths for a pinnately lobed (or toothed) outline: n lobes a side,
	the lobe points swept toward the tip, the sinuses cut `depth` deep."""
	rows = 2 * n + 2
	env = shape(peak, power, w)
	out = [base]
	for k in range(1, rows):
		t = k / rows
		if k % 2 == 1:
			out.append((env(t), sweep * env(t)))
		else:
			out.append(max(env(t) * (1 - depth), 0.004))
	out.append(0.0)
	return out


def strip(a, b):
	if len(a) == len(b):
		return [(a[i], a[i + 1], b[i + 1], b[i]) for i in range(len(a) - 1)]
	if len(a) == 1:
		return [(a[0], b[i + 1], b[i]) for i in range(len(b) - 1)]
	if len(b) == 1:
		return [(a[i], a[i + 1], b[0]) for i in range(len(a) - 1)]
	raise ValueError("rows of %d and %d points" % (len(a), len(b)))


class Mesh:
	"""Vertices and faces, each face with its tint (an sRGB hex string)."""

	def __init__(self):
		self.v, self.f, self.t = [], [], []

	def add(self, p):
		self.v.append(V(p))
		return len(self.v) - 1

	def face(self, idx, tint):
		out = []
		for i in idx:
			if not out or out[-1] != i:
				out.append(i)
		if len(out) > 1 and out[0] == out[-1]:
			out.pop()
		if len(out) < 3:
			return
		self.f.append(tuple(out))
		self.t.append(tint)

	def tris(self):
		return sum(len(f) - 2 for f in self.f)

	# -------------------------------------------------------------- primitives
	def tube(self, pts, r0=0.003, r1=None, tint="000000", seg=6, cap0=True, cap1=True, radii=None, tip=0.0):
		"""A tapered tube along a polyline; frames carried along it so it never twists."""
		pts = [V(p) for p in pts]
		n = len(pts)
		if radii is None:
			r1 = r0 if r1 is None else r1
			radii = [r0 + (r1 - r0) * k / max(1, n - 1) for k in range(n)]
		T = [(pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized() for k in range(n)]
		nn, _ = perp(T[0])
		rings = []
		for k in range(n):
			if k > 0:
				nn = T[k - 1].rotation_difference(T[k]) @ nn
				nn = (nn - T[k] * nn.dot(T[k])).normalized()
			b = T[k].cross(nn)
			rings.append([self.add(pts[k] + (nn * math.cos(TAU * i / seg) + b * math.sin(TAU * i / seg)) * radii[k]) for i in range(seg)])
		for a, b in zip(rings, rings[1:]):
			for i in range(seg):
				j = (i + 1) % seg
				self.face((a[i], a[j], b[j], b[i]), tint)
		if cap0:
			c = self.add(pts[0] - T[0] * radii[0] * 0.3)
			for i in range(seg):
				self.face((rings[0][(i + 1) % seg], rings[0][i], c), tint)
		if cap1:
			c = self.add(pts[-1] + T[-1] * (radii[-1] * 0.3 + tip))
			for i in range(seg):
				self.face((rings[-1][i], rings[-1][(i + 1) % seg], c), tint)
		return pts

	def sheet(self, rows, nrms, tint, tint_b=None, th=TH):
		"""Two sheets th apart, the top one wound to face along nrms; rows run
		base to tip, each from left to right (a single point closes a row)."""
		tint_b = tint_b or tint
		nr = len(rows) - 1
		for side in (1, -1):
			ids = [[self.add(p + n * (side * th * 0.5)) for p in row] for row, n in zip(rows, nrms)]
			for k, (a, b) in enumerate(zip(ids, ids[1:])):
				tt = tint if side == 1 else tint_b
				if callable(tt):
					tt = tt((k + 0.5) / nr)
				for fc in strip(a, b):
					self.face(fc if side == 1 else fc[::-1], tt)

	def leaf(self, base, a, n, length, wfn, rows=None, cols=(-1, 0, 1), fold=0.2, curl=0.0, twist=0.0, wave=None, tint="000000", tint_b=None, th=TH):
		"""A blade from base along a, its upper face toward n. wfn: half-width
		as a fraction of the length, a function of t or a list per row (an
		entry may be (width, shift) to sweep that edge point toward the tip).
		fold lifts the edges (a midrib valley), curl bends it (negative
		droops), twist turns it about its midrib. Returns the midrib points,
		normals and tangents."""
		a = V(a).normalized()
		n = V(n)
		n = (n - a * n.dot(a)).normalized()
		if isinstance(wfn, (list, tuple)):
			ws = list(wfn)
			rows = len(ws) - 1
		else:
			rows = rows or 6
			ws = [wfn(k / rows) for k in range(rows + 1)]
		p = V(base)
		dl = length / rows
		R_, NR, C, T = [], [], [], []
		for k in range(rows + 1):
			t = k / rows
			s = a.cross(n)
			w = ws[k]
			sh = 0.0
			if isinstance(w, tuple):
				w, sh = w
			w *= length
			sh = min(sh, 0.8 / rows) * length
			if w < 1e-5:
				row = [p.copy()]
			else:
				row = []
				for u in cols:
					q = p + s * (u * w) + n * (fold * abs(u) * w)
					if wave:
						q = q + n * (wave(t, u) * length)
					if sh and abs(u) > 0.99:
						q = q + a * sh
					row.append(q)
			R_.append(row)
			NR.append(n.copy())
			C.append(p.copy())
			T.append(a.copy())
			if k < rows:
				c = curl(t) if callable(curl) else curl
				m3 = Matrix.Rotation(c / rows, 3, s)
				a = (m3 @ a).normalized()
				n = (m3 @ n).normalized()
				if twist:
					n = (Matrix.Rotation(twist / rows, 3, a) @ n).normalized()
				p = p + a * dl
		self.sheet(R_, NR, tint, tint_b, th)
		return C, NR, T

	def lathe(self, prof, base, axis, seg=8, tint="000000", tintfn=None, warp=None, phase=0.0):
		"""Revolve [(r, z), ...] about axis from base; r = 0 closes a ring to a point."""
		axis = V(axis).normalized()
		x, y = perp(axis)
		base = V(base)
		rings = []
		for ri, (r, z) in enumerate(prof):
			if r < 1e-6:
				q = base + axis * z
				if warp:
					q = warp(q, ri, -1, 0.0, V())
				rings.append([self.add(q)])
			else:
				ring = []
				for i in range(seg):
					th_ = TAU * i / seg + phase
					radial = x * math.cos(th_) + y * math.sin(th_)
					q = base + axis * z + radial * r
					if warp:
						q = warp(q, ri, i, th_, radial)
					ring.append(self.add(q))
				rings.append(ring)
		for ri, (a, b) in enumerate(zip(rings, rings[1:])):
			for i in range(seg):
				j = (i + 1) % seg
				tt = tintfn(ri, i) if tintfn else tint
				self.face((a[i % len(a)], a[j % len(a)], b[j % len(b)], b[i % len(b)]), tt)
		return rings

	def blob(self, c, r, axis=UP, seg=6, rings=4, sx=1.0, sz=1.0, tint="000000", warp=None, tintfn=None, phase=0.0):
		prof = [(r * sx * math.sin(math.pi * k / rings), -r * sz * math.cos(math.pi * k / rings)) for k in range(rings + 1)]
		prof[0] = (0.0, prof[0][1])
		prof[-1] = (0.0, prof[-1][1])
		return self.lathe(prof, c, axis, seg, tint, tintfn=tintfn, warp=warp, phase=phase)

	def shell(self, base, axis, outer, seg=10, tint="000000", tint_in=None, th=0.0009, lobes=0, lobe_z=0.0, lobe_r=0.0, tintfn_in=None, phase=0.0):
		"""A thin-walled bell, funnel or cup: the outer profile from the base up
		to the rim, then back down inside. lobes: points on the rim."""
		tint_in = tint_in or tint
		inner = [(max(r - th, 0.0), z + th * 0.6) for r, z in reversed(outer)]
		inner[0] = (outer[-1][0] - th * 0.5, outer[-1][1] - th * 0.2)
		prof = outer + inner
		rim = len(outer) - 1
		ax = V(axis).normalized()

		def warp(q, ri, i, th_, radial):
			if lobes and i >= 0 and ri in (rim, rim + 1, rim - 1):
				k = 1.0 if ri != rim - 1 else 0.35
				c = math.cos(lobes * (th_ - phase))
				return q + ax * (lobe_z * c * k) + radial * (lobe_r * c * k)
			return q

		def tf(ri, i):
			if ri < rim:
				return tint
			if ri == rim:
				return tint
			return tintfn_in(ri - rim - 1, i) if tintfn_in else tint_in
		return self.lathe(prof, base, ax, seg, tintfn=tf, warp=warp, phase=phase)


def jitter(r, amt):
	"""A warp for lathe(): pushes each vertex a little in or out at random."""
	def w(q, ri, i, th_, radial):
		return q + radial * r.uniform(-amt, amt)
	return w


def star(m, c, axis, n, length, tint, back=0.5, w=0.32, phase=0.0, fold=0.3):
	"""A calyx: n pointed lobes spreading from c around axis, swept back by `back` rad."""
	x, y = perp(axis)
	for i in range(n):
		th_ = TAU * i / n + phase
		radial = x * math.cos(th_) + y * math.sin(th_)
		a = radial * math.cos(back) - V(axis) * math.sin(back)
		m.leaf(c, a, -V(axis), length, shape(0.35, 1.0, w), rows=2, fold=fold, tint=tint, th=0.0008)


# ------------------------------------------------------------------ common bits
def seedling(m, r, stem, leaf, under, h=0.034, cot=0.021, cot_w=0.34):
	"""A seedling stalk with two seed leaves; returns its top and the free azimuth."""
	az0 = r.uniform(0, TAU)
	pts = polyline(V((0, 0, -0.004)), V((r.uniform(-0.12, 0.12), r.uniform(-0.12, 0.12), 1)), h + 0.004, n=3, bend=(0.06, 0, 0))
	m.tube(pts, 0.0026, 0.0021, stem, seg=5, cap0=False)
	top = pts[-1]
	for s in (0, 1):
		a = sph(az0 + s * math.pi, rad(r.uniform(30, 40)))
		m.leaf(top, a, up_normal(a), cot * r.uniform(0.92, 1.08), shape(0.55, 0.6, cot_w), rows=4, fold=0.25, curl=-0.7, tint=leaf, tint_b=under)
	return top, az0 + math.pi / 2


def order(n=5):
	"""Azimuth slots for n parts so that the first k of them are spread round."""
	return [TAU * j / n for j in (0, 2, 4, 1, 3)][:n]


# ------------------------------------------------------------------ the plants
def mandrake(stage, r):
	"""A rosette of broad crinkled leaves over a pale man-shaped root whose
	head and shoulders heave out of the soil; violet bells in its heart.
	Parts: the root's limbs (two arms, two knees, a tail root), each arching
	out of the soil and back in."""
	P = PAL["Mandrake"]
	b, parts = Mesh(), []

	def crinkle(ph, amp):
		return lambda t, u: amp * abs(u) ** 1.5 * math.sin(t * math.pi * 6.0 + ph) * min(1.0, t * 3.0)

	if stage == 1:
		b.lathe([(0, -0.008), (0.009, -0.008), (0.0095, 0.002), (0.006, 0.01), (0, 0.013)], O, UP, 7, P["root"])
		for i in range(4):
			az = i * TAU / 4 + 0.4 + r.uniform(-0.2, 0.2)
			a = sph(az, rad(r.uniform(38, 55)))
			b.leaf(V((0, 0, 0.01)), a, up_normal(a), r.uniform(0.042, 0.05), shape(0.5, 0.62, 0.36), rows=5, fold=0.25, curl=-0.9, wave=crinkle(i, 0.03), tint=P["leaf"], tint_b=P["under"])
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	crown = [(0, -0.02), (0.03, -0.02), (0.032, 0.0), (0.029, 0.013), (0.021, 0.021), (0.0165, 0.027), (0.0195, 0.036), (0.016, 0.048), (0.008, 0.054), (0, 0.056)]
	b.lathe([(x * g, z * g) for x, z in crown], O, UP, 9, P["root"], warp=jitter(r, 0.0015 * g))
	n = 8 if stage == 3 else 6
	for i in range(n):
		az = -math.pi / 2 + 0.9 + i * GOLD
		f = i / (n - 1)
		ln = g * r.uniform(0.16, 0.18) * (1 - 0.3 * f)
		el = rad(50 + 26 * f)
		base = V((0.008 * math.cos(az), 0.008 * math.sin(az), 0.047 * g))
		a = sph(az, el)
		b.leaf(base, a, up_normal(a), ln, shape(0.55, 0.6, 0.36), rows=7, cols=(-1, -0.5, 0, 0.5, 1), fold=0.2, curl=-1.5,
			twist=r.uniform(-0.25, 0.25), wave=crinkle(r.uniform(0, 6), 0.03), tint=P["leaf"], tint_b=P["under"])
	if stage == 2:
		return b, parts
	# violet bells nestled in the heart of the rosette
	for i in range(4):
		az = i * TAU / 4 + 0.8
		d = sph(az, rad(56))
		p0 = V((0, 0, 0.05))
		end = p0 + d * 0.034 + V((0, 0, 0.008))
		b.tube([p0, p0 + d * 0.017 + V((0, 0, 0.005)), end], 0.0022, 0.0018, P["leaf"], seg=4)
		b.shell(end, d, [(0, 0), (0.005, 0.003), (0.009, 0.014), (0.0145, 0.024)], seg=10, tint=P["flower"], tint_in=P["flower_in"], lobes=5, lobe_z=0.003, lobe_r=0.0012)
	# the limbs: right arm, left knee, left arm, right knee, a tail root behind
	limbs = [(-0.3, "arm"), (-math.pi / 2 - 0.5, "leg"), (math.pi + 0.3, "arm"), (-math.pi / 2 + 0.5, "leg"), (math.pi / 2 + 0.25, "tail")]
	for az, kind in limbs:
		pm = Mesh()
		c, s = math.cos(az), math.sin(az)

		def Q(rr, z, side=0.0):
			return V((rr * c - side * s, rr * s + side * c, z))
		if kind == "arm":
			pts = [Q(0.015, 0.016), Q(0.03, 0.018), Q(0.045, 0.017, 0.003), Q(0.058, 0.011, 0.005), Q(0.066, 0.001, 0.004), Q(0.07, -0.012, 0.002)]
			radii = [0.0095, 0.009, 0.0078, 0.0062, 0.0047, 0.0032]
		elif kind == "leg":
			pts = [Q(0.028, -0.014), Q(0.036, 0.004), Q(0.046, 0.0145, -0.002), Q(0.058, 0.0135, -0.004), Q(0.067, 0.003, -0.003), Q(0.072, -0.013, -0.002)]
			radii = [0.012, 0.0115, 0.0105, 0.009, 0.0065, 0.0042]
		else:
			pts = [Q(0.026, -0.01), Q(0.036, 0.006), Q(0.05, 0.01, 0.004), Q(0.062, 0.003, 0.006), Q(0.068, -0.012, 0.006)]
			radii = [0.009, 0.0085, 0.007, 0.005, 0.0032]
		pts = [p + V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-0.5, 0.5))) * 0.0012 for p in pts]
		pm.tube(pts, radii=radii, tint=P["root"], seg=7, cap0=False, cap1=True, tip=0.002)
		for h in range(2):
			p, T = at(pts, 0.4 + 0.25 * h)
			side = T.cross(UP).normalized() * (1 if h == 0 else -1)
			p = p + side * 0.003
			pm.tube([p, p + side * 0.007 + V((0, 0, -0.002)), p + side * 0.012 + V((0, 0, -0.009))], 0.0016, 0.0006, P["rootdark"], seg=4, cap0=False)
		if kind == "leg":   # a toe forking off the foot
			p, T = at(pts, 0.75)
			side = T.cross(UP).normalized()
			pm.tube([p, p + T * 0.008 + side * 0.006, p + T * 0.012 + side * 0.01 + V((0, 0, -0.01))], 0.004, 0.002, P["root"], seg=5, cap0=False)
		parts.append(pm)
	return b, parts


def belladonna(stage, r):
	"""A forked, leafy bush: unequal pairs of soft pointed leaves, dull purple
	bells hanging from the forks. Parts: five glossy black berries, each in its
	green star of a calyx."""
	P = PAL["Belladonna"]
	b, parts = Mesh(), []
	lf = shape(0.42, 0.85, 0.33)
	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.036, cot=0.02)
		for s in (0, 1):
			a = sph(az + s * math.pi, rad(50))
			b.leaf(top, a, up_normal(a), 0.024 if s == 0 else 0.016, lf, rows=4, fold=0.2, curl=-0.5, tint=P["leaf"], tint_b=P["under"])
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	gl = 1.0 if stage == 3 else 0.75
	main = polyline(V((0, 0, -0.004)), V((0.06, 0.03, 1)), 0.19 * g, n=5, wander=0.04, r=r)
	b.tube(main, 0.0062 * g + 0.0015, 0.0052 * g + 0.0012, P["stem"], seg=6, cap0=False)
	nodes = []
	for t, side in ((0.35, 0), (0.72, 1)):
		p, T = at(main, t)
		a = sph(side * math.pi + 0.6, rad(20))
		b.leaf(p, a, up_normal(a), 0.11 * gl, lf, rows=6, fold=0.2, curl=-0.9, tint=P["leaf"], tint_b=P["under"])
	nbr = 3 if stage == 3 else 2
	for j in range(nbr):
		az = j * TAU / nbr + 0.5 + r.uniform(-0.2, 0.2)
		br = polyline(main[-1], sph(az, rad(58)), r.uniform(0.19, 0.23) * g, n=5, bend=(0, 0, 0.4), wander=0.05, r=r)
		b.tube(br, 0.0045 * g + 0.0012, 0.0024 * g + 0.001, P["stem"], seg=5, cap0=False, tip=0.003)
		for kk, t in enumerate((0.28, 0.6, 0.9)):
			p, T = at(br, t)
			ta = math.atan2(T.y, T.x)
			for sd, sz in ((1, 1.0), (-1, 0.55)):
				sgn = sd if kk % 2 == 0 else -sd
				a = sph(ta + sgn * 1.7 + r.uniform(-0.3, 0.3), rad(r.uniform(5, 25)))
				b.leaf(p, a, up_normal(a), gl * 0.098 * sz * (1 - 0.28 * t), lf, rows=6, fold=0.22, curl=-0.8, twist=r.uniform(-0.3, 0.3), tint=P["leaf"], tint_b=P["under"])
			nodes.append((p, ta, j, kk))
	if stage == 2:
		return b, parts
	shine = V((-0.35, -0.6, 0.72)).normalized()
	bells = [nodes[i] for i in (1, 4, 7)]
	berries = [nodes[i] for i in (0, 5, 3, 8, 2)]
	for p, ta, j, kk in bells:
		d = sph(ta + 1.2, 0)
		p2 = p + d * 0.018 + V((0, 0, -0.007))
		b.tube([p, p + d * 0.011 + V((0, 0, 0.002)), p2], 0.0015, 0.0012, P["stem"], seg=4)
		ax = (V((0, 0, -1)) + d * 0.45).normalized()
		star(b, p2, ax, 5, 0.008, P["calyx"], back=1.0)
		b.shell(p2, ax, [(0, 0), (0.0045, 0.003), (0.0085, 0.016), (0.0125, 0.026)], seg=10, tint=P["bell"], tint_in=P["bell_in"], lobes=5, lobe_z=0.0025, lobe_r=0.0014)
	for p, ta, j, kk in berries:
		pm = Mesh()
		d = sph(ta - 1.2, 0)
		p2 = p + d * 0.017 + V((0, 0, -0.005))
		pm.tube([p, p + d * 0.011 + V((0, 0, 0.002)), p2], 0.0016, 0.0013, P["calyx"], seg=4)
		ax = (V((0, 0, -1)) + d * 0.35).normalized()
		star(pm, p2, ax, 5, 0.013, P["calyx"], back=0.35, w=0.3)
		c = p2 + ax * 0.0128
		pm.blob(c, 0.013, ax, seg=8, rings=6, tint=P["berry"])
		pm.blob(c + shine * 0.012, 0.0034, shine, seg=5, rings=2, sz=0.4, tint=P["shine"])
		parts.append(pm)
	return b, parts


def hood(m, q, d, s, P, bud=False):
	"""A monkshood flower facing d: a helmet leaning forward over a dark mouth,
	two round side petals under it."""
	az = math.atan2(d.y, d.x)
	if bud:
		m.blob(q + UP * 0.006 * s, 0.006 * s, UP, seg=5, rings=3, sz=1.3, tint=P["bud"])
		return
	prof = [(0, -0.004), (0.0056, -0.002), (0.0069, 0.0045), (0.0063, 0.0115), (0.0044, 0.0178), (0, 0.0212)]
	prof = [(x * s, z * s) for x, z in prof]

	def warp(v, ri, i, th_, radial):
		h = (v - q).dot(UP)
		return v + d * max(0.0, h) * 0.5

	def tf(ri, i):
		front = math.cos(TAU * (i + 0.5) / 6) > 0.4
		return P["mouth"] if front and ri <= 1 else P["flower"]
	m.lathe(prof, q, UP, 6, tintfn=tf, warp=warp, phase=az)
	side = d.cross(UP).normalized()
	for sg in (-1, 1):
		a = (side * sg * 0.75 + d * 0.45 - UP * 0.25).normalized()
		m.leaf(q + side * sg * 0.003 * s - UP * 0.001 * s, a, d, 0.012 * s, shape(0.5, 0.6, 0.5), rows=2, fold=0.3, curl=0.6, tint=P["flower"], th=0.0008)


def wolfsbane(stage, r):
	"""One tall stem of deeply cut hand-shaped leaves, topped by a spike of
	hooded blue-violet flowers. Parts: five dark tubers heaving out of the
	soil round its foot."""
	P = PAL["Wolfsbane"]
	b, parts = Mesh(), []

	def palmate(p, az, ln, el=rad(0), petiole=0.0, nseg=5):
		if petiole:
			q = p + sph(az, rad(38)) * petiole
			b.tube([p, p + sph(az, rad(55)) * petiole * 0.5, q], 0.0022, 0.0017, P["stem"], seg=4, cap0=False)
			p = q
		h = sph(az, el)
		nrm = up_normal(h)
		for k in range(nseg):
			off = k - (nseg - 1) / 2
			a = Matrix.Rotation(off * 0.56, 3, nrm) @ h
			b.leaf(p, a, nrm, ln * (1 - 0.15 * abs(off)), lobed(1, 0.2, 0.42, peak=0.55, sweep=0.35), fold=0.28, curl=-0.6, tint=P["leaf"], tint_b=P["under"])

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.034, cot=0.019, cot_w=0.36)
		palmate(top, az, 0.02, el=rad(35), petiole=0.01)
		return b, parts
	g = 1.0 if stage == 3 else 0.3
	gl = 1.0 if stage == 3 else 0.8
	H = 0.46 * g
	stem = polyline(V((0, 0, -0.004)), V((0.03, -0.02, 1)), H, n=9, wander=0.025, r=r)
	b.tube(stem, 0.0068 * g + 0.0012, 0.003 * g + 0.001, P["stem"], seg=6, cap0=False, tip=0.004)
	nl = 5 if stage == 3 else 4
	for i in range(nl):
		t = (0.08 if stage == 3 else 0.2) + (0.45 if stage == 3 else 0.7) * i / (nl - 1)
		p, T = at(stem, t)
		palmate(p, 0.7 + i * GOLD, (0.084 - 0.04 * t) * gl, petiole=(0.056 - 0.05 * t) * gl if stage == 3 else 0.06 - 0.03 * t)
	if stage == 2:
		return b, parts
	spikes = [(stem, 0.62, 11, 1.25)]
	if stage == 3:
		p, T = at(stem, 0.56)
		side = polyline(p, sph(3.6, rad(62)), 0.12, n=4, bend=(0, 0, 0.6))
		b.tube(side, 0.0034, 0.0024, P["stem"], seg=5, cap0=False, tip=0.003)
		spikes.append((side, 0.35, 4, 1.0))
	for st, t0, nf, sc in spikes:
		for i in range(nf):
			t = t0 + (0.985 - t0) * i / (nf - 1)
			p, T = at(st, t)
			d = sph(0.3 + i * GOLD, rad(8))
			s = sc * (1.0 - 0.32 * i / nf)
			q = p + d * 0.006 * s + UP * 0.002
			b.tube([p, q], 0.0013, 0.0011, P["stem"], seg=3, cap0=False, cap1=False)
			hood(b, q, d, s, P, bud=(i >= nf - 2))
	for az in order():
		az += -math.pi / 2 + 0.25
		pm = Mesh()
		c, s = math.cos(az), math.sin(az)
		top = V((0.034 * c, 0.034 * s, 0.013))
		ax = V((c * 0.88, s * 0.88, -0.47)).normalized()
		prof = [(0, -0.003), (0.0066, -0.0015), (0.0112, 0.005), (0.0124, 0.015), (0.0106, 0.026), (0.0068, 0.036), (0.0026, 0.045), (0, 0.05)]
		pm.lathe(prof, top, ax, 7, tintfn=lambda ri, i: P["tuber_top"] if ri < 2 else P["tuber"], warp=jitter(r, 0.0012))
		parts.append(pm)
	return b, parts


def vervain(stage, r):
	"""A spare, wiry plant: lobed leaves at its foot, square stems branching
	like a candelabrum. Parts: the slender spikes of little lilac flowers (the
	stems stay, green to their tips)."""
	P = PAL["Vervain"]
	b, parts = Mesh(), []

	def small_leaf(p, a, ln):
		b.leaf(p, a, up_normal(a), ln, lobed(2, 0.24, 0.3, peak=0.45, sweep=0.25), fold=0.25, curl=-0.6, tint=P["leaf"], tint_b=P["under"])

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.032, cot=0.019)
		for s in (0, 1):
			small_leaf(top, sph(az + s * math.pi, rad(48)), 0.02)
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	gl = 1.0 if stage == 3 else 0.75
	nb = 5 if stage == 3 else 6
	for i in range(nb):
		a = sph(i * TAU / nb + 0.3 + r.uniform(-0.2, 0.2), rad(r.uniform(18, 32) + (12 if stage == 2 else 0)))
		b.leaf(V((0, 0, 0.004)), a, up_normal(a), r.uniform(0.068, 0.08) * gl, lobed(3, 0.28, 0.5, peak=0.5, sweep=0.35), fold=0.2, curl=-0.8, tint=P["leaf"], tint_b=P["under"])
	tips = []
	if stage == 3:
		plan = [(0.4, 0.2, [(0.6, 0.2), (1.9, 0.19), (-0.4, 0.16)]), (3.6, 0.17, [(3.1, 0.22), (4.4, 0.2)])]
	else:
		plan = [(0.4, 0.2, []), (3.6, 0.17, [])]
	for az, ln, branches in plan:
		main = polyline(V((0.004 * math.cos(az), 0.004 * math.sin(az), -0.004)), sph(az, rad(80)), ln * g, n=4, wander=0.03, r=r)
		b.tube(main, 0.0042, 0.0035, P["stem"], seg=4, cap0=False, cap1=not branches)
		for t in (0.4, 0.8):
			p, T = at(main, t)
			for sd in (0, 1):
				small_leaf(p, sph(az + 1.6 + sd * math.pi + t, rad(28)), (0.048 if t < 0.5 else 0.04) * gl)
		if not branches:
			tips.append(main)
		for baz, bl in branches:
			br = polyline(main[-1], sph(baz, rad(72)), bl, n=5, wander=0.035, r=r)
			b.tube(br, 0.0034, 0.0025, P["stem"], seg=4, cap0=False, tip=0.003)
			p, T = at(br, 0.25)
			for sd in (0, 1):
				small_leaf(p, sph(baz + 1.6 + sd * math.pi, rad(30)), 0.03)
			tips.append(br)
	if stage == 2:
		return b, parts
	for k in (0, 2, 4, 1, 3):
		br = tips[k]
		pm = Mesh()
		nfl = 20
		for i in range(nfl):
			f = i / (nfl - 1)
			t = 0.48 + 0.52 * f ** 0.9
			p, T = at(br, t)
			out = T.cross(sph(i * GOLD, 0)).normalized()
			if out.length < 0.5:
				out = V((1, 0, 0))
			bud = f > 0.72
			rr = 0.0042 if bud else 0.006
			pm.blob(p + out * (0.0032 if bud else 0.0046), rr, out, seg=4, rings=2, sz=0.8 if not bud else 1.0, tint=P["bud"] if bud else P["flower"], phase=i)
		parts.append(pm)
	return b, parts


def yarrow(stage, r):
	"""Feathery leaves and straight furrowed stems, each ending in a green
	corymb. Parts: the flat white flower heads that crown the stems."""
	P = PAL["Yarrow"]
	b, parts = Mesh(), []

	def feather(p, a, ln, n=6, w=0.16):
		b.leaf(p, a, up_normal(a), ln, lobed(n, w, 0.84, peak=0.5, sweep=0.6, power=0.6), fold=0.05, curl=-0.9, twist=r.uniform(-0.4, 0.4), tint=P["leaf"], tint_b=P["under"])

	if stage == 1:
		for i in range(4):
			az = i * TAU / 4 + r.uniform(-0.3, 0.3)
			feather(V((0, 0, -0.002)), sph(az, rad(r.uniform(52, 68))), r.uniform(0.045, 0.06), n=4, w=0.2)
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	gl = 1.0 if stage == 3 else 0.72
	nl = 6 if stage == 3 else 5
	for i in range(nl):
		az = i * GOLD + 0.2
		feather(V((0.004 * math.cos(az), 0.004 * math.sin(az), 0.0)), sph(az, rad(r.uniform(46, 62))), r.uniform(0.13, 0.15) * gl, n=6, w=0.17)
	ns = 5 if stage == 3 else 1
	if stage == 2:
		for i in range(3):
			az = i * TAU / 3 + 1.0
			feather(V((0, 0, 0.0)), sph(az, rad(r.uniform(66, 74))), r.uniform(0.09, 0.11), n=6, w=0.17)
	heads = []
	for i in range(ns):
		az = order(5)[i] - math.pi / 2 + 0.3
		H = (0.37 - 0.05 * (i % 3) + r.uniform(-0.02, 0.02)) * g
		st = polyline(V((0.006 * math.cos(az), 0.006 * math.sin(az), -0.004)), sph(az, rad(80)), H, n=5, bend=sph(az, 0) * 0.12, wander=0.02, r=r)
		b.tube(st, 0.0044, 0.0034, P["stem"], seg=5, cap0=False, cap1=False)
		p, T = at(st, 0.4)
		feather(p, sph(az + 1.4 + i, rad(35)), 0.08 * gl, n=5)
		top = st[-1]
		if stage == 2:
			b.blob(top + UP * 0.003, 0.0045, UP, seg=5, rings=3, sz=0.7, tint=P["stem"])
			continue
		ends = []
		for k in range(6):
			e = top + UP * 0.017 if k == 0 else top + sph(k * TAU / 5 + az, 0) * 0.017 + UP * 0.013
			b.tube([top, top.lerp(e, 0.5) + UP * 0.002, e], 0.0016, 0.0013, P["stem"], seg=3, cap0=False, cap1=False)
			ends.append(e)
		heads.append(ends)
	if stage == 2:
		return b, parts
	for ends in heads:
		pm = Mesh()
		for k, e in enumerate(ends):
			c = e + UP * 0.002
			rr = 0.0105 if k else 0.0095
			col = P["flower"] if k % 2 == 0 else P["flower2"]
			pm.lathe([(0, -0.003), (rr, 0.0), (rr * 0.75, rr * 0.42), (0, rr * 0.58)], c, UP, 5, tint=col, warp=jitter(r, 0.0009), phase=k)
		parts.append(pm)
	return b, parts


def fern(stage, r):
	"""A shuttlecock of arching fronds from a scaly crown, one fiddlehead still
	uncurling in the middle. Parts: the fern-seed, five little clusters of
	glowing gold on the fronds."""
	P = PAL["Fern"]
	b, parts = Mesh(), []

	def crozier(base, az, h, s, rr=0.003):
		st = polyline(base, sph(az, rad(80)), h, n=3, wander=0.02, r=r)
		top = st[-1]
		out = sph(az, 0)
		pts = []
		for k in range(1, 9):
			ang = k * 0.8
			sc = s * (1.0 - k * 0.085)
			pts.append(top + (out * math.sin(ang) + UP * (1 - math.cos(ang)) * 0.9) * sc)
		b.tube(st + pts, rr, rr * 0.45, P["stem"], seg=5, cap0=False)

	def frond(az, ln, el, pairs=13, lmax=0.17):
		st = polyline(V((0.005 * math.cos(az), 0.005 * math.sin(az), 0.004)), sph(az, el), ln * 0.2, n=2, bend=(0, 0, -0.1), r=r)
		b.tube(st, 0.0032, 0.0026, P["stem"], seg=5, cap0=False, cap1=False)
		T = (st[-1] - st[-2]).normalized()
		ws = []
		nrow = 2 * pairs + 2
		for k in range(nrow + 1):
			t = k / nrow
			env = lmax * math.sin(math.pi * min(1.0, (t * 0.9 + 0.1)) ** 0.72) ** 0.8
			if k == 0:
				ws.append(0.014)
			elif k == nrow:
				ws.append(0.0)
			elif k % 2 == 1:
				ws.append((env, 0.5 * env))
			else:
				ws.append(max(0.011, env * 0.1))
		return b.leaf(st[-1], T, up_normal(T), ln * 0.8, ws, fold=-0.22, curl=-1.3 - r.uniform(0, 0.25), twist=r.uniform(-0.25, 0.25), tint=P["leaf"], tint_b=P["under"])

	if stage == 1:
		b.blob(V((0, 0, 0.0)), 0.006, UP, seg=6, rings=3, sz=0.6, tint=P["scale"])
		crozier(V((0.002, 0, 0)), 0.3, 0.03, 0.009)
		crozier(V((-0.002, 0.001, 0)), 3.3, 0.02, 0.007, rr=0.0026)
		st = polyline(V((0, -0.002, 0)), sph(4.9, rad(62)), 0.014, n=2)
		b.tube(st, 0.002, 0.0017, P["stem"], seg=4, cap0=False, cap1=False)
		T = (st[-1] - st[-2]).normalized()
		b.leaf(st[-1], T, up_normal(T), 0.042, lobed(5, 0.26, 0.82, peak=0.4, sweep=0.45), fold=-0.2, curl=-1.3, tint=P["leaf"], tint_b=P["under"])
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	b.blob(V((0, 0, 0.0)), 0.017 * g, UP, seg=7, rings=3, sz=0.55, tint=P["scale"], warp=jitter(r, 0.002))
	nf = 6 if stage == 3 else 5
	fronds = []
	for i in range(nf):
		az = -math.pi / 2 + 0.3 + i * TAU / nf + r.uniform(-0.15, 0.15)
		fronds.append(frond(az, r.uniform(0.26, 0.285) * g, rad(r.uniform(74, 80)), pairs=13 if stage == 3 else 9))
	crozier(V((0, 0, 0.004)), 0.4, 0.09 * g, 0.016 * g, rr=0.0034 * g + 0.001)
	if stage == 2:
		return b, parts
	for k in (0, 2, 4, 1, 3):
		C, NR, T = fronds[k]
		j = int(len(C) * 0.36)
		nrm = NR[j]
		c = C[j] + nrm * 0.006
		pm = Mesh()
		side = T[j].cross(nrm).normalized()
		for q, rr in ((c, 0.0058), (c + side * 0.0072 + T[j] * 0.003, 0.0046), (c - side * 0.0072 + T[j] * 0.003, 0.0046), (c + T[j] * 0.0085 + nrm * 0.001, 0.0042), (c - T[j] * 0.0065, 0.004)):
			pm.blob(q, rr, nrm, seg=5, rings=3, tint=P["seed"])
		parts.append(pm)
	return b, parts


def henbane(stage, r):
	"""A stout, sticky grey-green plant with big toothed leaves; up the stem,
	each in the lap of a leafy bract, pale funnel flowers veined purple round a
	dark heart. Parts: five urn-shaped seed pods set along the stem below them."""
	P = PAL["Henbane"]
	b, parts = Mesh(), []

	def toothed(p, a, ln, n=4, depth=0.36, curl=-0.7):
		b.leaf(p, a, up_normal(a), ln, lobed(n, 0.33, depth, peak=0.45, sweep=0.35), fold=0.22, curl=curl, twist=r.uniform(-0.3, 0.3),
			wave=lambda t, u: 0.012 * abs(u) * math.sin(t * 19.0), tint=P["leaf"], tint_b=P["under"])

	def funnel(q, ax, s=1.0):
		prof = [(0, 0), (0.004, 0.003), (0.0075, 0.013), (0.0145, 0.02), (0.0175, 0.0215)]
		prof = [(x * s, z * s) for x, z in prof]

		def tin(ri, i):
			if ri >= 2:
				return P["heart"]
			return P["vein"] if ri == 1 and i % 2 == 0 else P["flower"]
		b.shell(q, ax, prof, seg=10, tint=P["flower"], tintfn_in=tin, lobes=5, lobe_z=0.0018 * s, lobe_r=0.0018 * s)
		star(b, q + ax * 0.002 * s, ax, 5, 0.009 * s, P["podtip"], back=-0.9, w=0.3)

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.026, cot=0.02, cot_w=0.3)
		for s in (0, 1):
			toothed(top, sph(az + s * math.pi, rad(40)), 0.024, n=2, depth=0.3)
		return b, parts
	if stage == 2:      # the first year: a rosette of big toothed leaves
		for i in range(6):
			toothed(V((0, 0, 0.004)), sph(i * GOLD + 0.25, rad(32 + 4 * i)), r.uniform(0.085, 0.095) * (1 - 0.06 * i), curl=-0.5)
		return b, parts
	g = 1.0
	nb = 4
	for i in range(nb):
		toothed(V((0, 0, 0.006)), sph(i * TAU / nb + 0.25, rad(r.uniform(32, 38))), r.uniform(0.11, 0.12) * g, curl=-0.5)
	H = 0.36 * g
	stem = polyline(V((0, 0, -0.004)), V((0.02, 0.03, 1)), H, n=8, bend=(0.12, -0.05, 0), wander=0.015, r=r)
	b.tube(stem, 0.0078 * g + 0.0012, 0.0042 * g + 0.001, P["stem"], seg=6, cap0=False, tip=0.004)
	nl = 4 if stage == 3 else 2
	for i in range(nl):
		t = 0.12 + 0.3 * i / max(1, nl - 1)
		p, T = at(stem, t)
		toothed(p, sph(1.2 + i * GOLD, rad(22)), (0.1 - 0.05 * t) * g, n=3)
	# up the stem: pods below (older), flowers above, each with its bract
	slots = [0.5, 0.57, 0.64, 0.71, 0.78, 0.85, 0.92, 0.99]
	pods = []
	for k, t in enumerate(slots):
		p, T = at(stem, t)
		az = -math.pi / 2 + (0.7 if k % 2 == 0 else -0.7)
		out = sph(az, 0)
		b.leaf(p, sph(az + (1.3 if k % 2 == 0 else -1.3), rad(25)), up_normal(out), 0.03 - 0.008 * (k > 4), shape(0.35, 0.9, 0.32), rows=3, fold=0.3, curl=-0.6, tint=P["leaf"], tint_b=P["under"])
		if k < 5:
			ax = (T * 0.75 + out * 0.65).normalized()
			pods.append((p + out * 0.005, ax))
		else:
			ax = (out * 0.7 + UP * 0.7).normalized()
			funnel(p + out * 0.004, ax, 1.25 - 0.1 * (k - 5))
	for base, ax in pods:
		pm = Mesh()
		prof = [(x * 1.15, z * 1.15) for x, z in [(0, 0), (0.0045, 0.0012), (0.0094, 0.008), (0.011, 0.017), (0.0076, 0.0275), (0.0088, 0.032), (0.0064, 0.0298), (0, 0.0285)]]

		def warp(q, ri, i, th_, radial, ax=ax):
			if ri == 5 and i >= 0 and i % 2 == 0:
				return q + ax * 0.006 + radial * 0.0016
			return q
		pm.lathe(prof, base, ax, 10, tintfn=lambda ri, i: P["podtip"] if ri >= 4 else P["pod"], warp=warp)
		parts.append(pm)
	parts = [parts[i] for i in (0, 3, 1, 4, 2)]
	return b, parts


def mugwort(stage, r):
	"""A clump of tall purple-red stems with deeply cut leaves, dark green
	above and silver beneath. Parts: the five silvery leafy top sprays, with
	their rusty buds."""
	P = PAL["Mugwort"]
	b, parts = Mesh(), []

	def cut_leaf(m, p, a, ln, n=3, depth=0.6, twist=0.0, top=None, curl=-0.9):
		m.leaf(p, a, up_normal(a), ln, lobed(n, 0.34, depth, peak=0.5, sweep=0.5), fold=0.15, curl=curl, twist=twist, tint=top or P["leaf"], tint_b=P["under"])

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.034, cot=0.019)
		for s in (0, 1):
			cut_leaf(b, top, sph(az + s * math.pi, rad(45)), 0.024, n=1, depth=0.5)
		return b, parts
	g = 1.0 if stage == 3 else 0.5
	gl = 1.0 if stage == 3 else 0.75
	ns = 5 if stage == 3 else 3
	for i in range(ns):
		az = order(5)[i] + 0.4
		H = r.uniform(0.37, 0.43) * g
		st = polyline(V((0.007 * math.cos(az), 0.007 * math.sin(az), -0.004)), sph(az, rad(r.uniform(76, 82))), H, n=8, bend=sph(az, 0) * 0.1, wander=0.025, r=r)
		cut = 5 if stage == 3 else 8
		b.tube(st[:cut + 1], 0.0034 * g + 0.001, 0.0029 * g + 0.001, P["stem"], seg=5, cap0=False, cap1=True)
		for k, t in enumerate((0.24, 0.48, 0.72, 0.94)):
			p, T = at(st, t * (cut / 8))
			cut_leaf(b, p, sph(az + 2.1 * k + r.uniform(-0.3, 0.3), rad(r.uniform(22, 34) - 6 * k)), (0.112 - 0.014 * k) * gl, twist=r.uniform(-0.6, 0.6), curl=-0.75)
		if stage == 2:
			continue
		pm = Mesh()
		top = st[cut:]
		pm.tube(top, 0.0029 * g + 0.001, 0.002, P["stem"], seg=5, cap0=False, tip=0.002)
		for k, t in enumerate((0.12, 0.42, 0.72)):
			p, T = at(top, t)
			cut_leaf(pm, p, sph(az + 2.2 * k + 1.0, rad(30 + 10 * k)), (0.066 - 0.012 * k), n=2 if k < 2 else 1, depth=0.55, twist=r.uniform(0.5, 1.1), top=P["young"], curl=-0.6)
		for k in range(6):
			p, T = at(top, 0.6 + 0.4 * k / 5)
			pm.blob(p + sph(k * GOLD, 0) * 0.0045, 0.0034, UP, seg=4, rings=2, sz=1.2, tint=P["bud"])
		parts.append(pm)
	return b, parts


def rue(stage, r):
	"""A small, rounded blue-green shrub of spoon-shaped leaflets, with loose
	heads of yellow four-petalled flowers. Parts: five fresh, paler leafy
	sprigs standing out from the bush."""
	P = PAL["Rue"]
	b, parts = Mesh(), []

	def leaflet(m, p, a, ln, tint):
		m.leaf(p, a, up_normal(a), ln, shape(0.68, 0.55, 0.42), rows=3, fold=0.24, curl=-0.5, tint=tint, tint_b=P["under"])

	def rue_leaf(m, p, a, s, tint):
		"""A compound leaf: a short stalk, a terminal leaflet and a pair below it."""
		q = p + a * 0.016 * s
		m.tube([p, q], 0.0016, 0.0013, P["stem"], seg=3, cap0=False, cap1=False)
		leaflet(m, q, a, 0.036 * s, tint)
		nrm = up_normal(a)
		for sg in (-1, 1):
			leaflet(m, p + a * 0.007 * s, Matrix.Rotation(sg * 1.0, 3, nrm) @ a, 0.031 * s, tint)

	def flower(q, ax, s=1.0):
		x, y = perp(ax)
		for i in range(4):
			rd = x * math.cos(i * TAU / 4) + y * math.sin(i * TAU / 4)
			b.leaf(q, (rd * 0.85 + ax * 0.4).normalized(), ax, 0.016 * s, shape(0.66, 0.55, 0.46), rows=2, fold=0.45, curl=0.7, tint=P["flower"], th=0.0008)
		b.blob(q + ax * 0.002, 0.0046 * s, ax, seg=5, rings=2, tint=P["eye"])

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.03, cot=0.018)
		rue_leaf(b, top, sph(az, rad(55)), 0.6, P["leaf"])
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	gl = 1.0 if stage == 3 else 0.75
	ns = 4 if stage == 3 else 3
	stems = []
	for i in range(ns):
		az = i * TAU / ns + 0.5 + r.uniform(-0.2, 0.2)
		st = polyline(V((0.005 * math.cos(az), 0.005 * math.sin(az), -0.004)), sph(az, rad(r.uniform(56, 63))), r.uniform(0.22, 0.25) * g, n=4, bend=(0, 0, 0.9), wander=0.03, r=r)
		b.tube(st, 0.0042 * g + 0.001, 0.0022 * g + 0.001, P["stem"], seg=5, cap0=False, tip=0.002)
		stems.append((st, az))
		for k in range(5):
			t = 0.16 + 0.8 * k / 4
			p, T = at(st, t)
			a = sph(az + (k - 2) * 1.15 + r.uniform(-0.25, 0.25), rad(r.uniform(24, 34) + 18 * t))
			rue_leaf(b, p, a, (1.1 - 0.25 * t) * gl, P["leaf"])
	if stage == 2:
		return b, parts
	for j, (st, az) in enumerate(stems):
		top = st[-1]
		for k in range(2 if j == 0 else 1):
			d = sph(az + k * 2.3 + 0.5, rad(45))
			q = top + d * 0.022 + UP * 0.01
			b.tube([top, top + d * 0.011 + UP * 0.009, q], 0.0017, 0.0014, P["stem"], seg=3, cap0=False, cap1=False)
			flower(q, (d * 0.45 + UP).normalized())
	for k, j in enumerate((0, 2, 1, 3, 0)):
		st, az = stems[j]
		p, T = at(st, 0.38 if k < 4 else 0.62)
		saz = az + (1.3 if k % 2 == 0 else -1.3)
		pm = Mesh()
		sp = polyline(p, sph(saz, rad(26)), 0.05, n=3, bend=(0, 0, 0.45))
		pm.tube(sp, 0.0026, 0.0018, P["stem"], seg=4, cap0=False, tip=0.001)
		for kk, tt in enumerate((0.5, 1.0)):
			q, T2 = at(sp, tt)
			rue_leaf(pm, q, sph(saz + (0.9, -0.2)[kk], rad(30 + 15 * kk)), 0.95, P["sprig"])
		parts.append(pm)
	return b, parts


def hellebore(stage, r):
	"""Dark, leathery, hand-shaped leaves on long stalks and wide, open cups of
	green-white flowers: the Christmas rose. Parts: five knuckles of its black
	root, broken out of the soil round the crown."""
	P = PAL["Hellebore"]
	b, parts = Mesh(), []

	def hand(p, az, ln, nseg=7, el=rad(-4)):
		h = sph(az, el)
		nrm = up_normal(h)
		for k in range(nseg):
			off = k - (nseg - 1) / 2
			a = Matrix.Rotation(off * (1.25 / ((nseg - 1) / 2)), 3, nrm) @ h
			b.leaf(p, a, nrm, ln * (1 - 0.12 * abs(off)), lobed(2, 0.15, 0.18, peak=0.55, sweep=0.3), fold=0.32, curl=-0.55, tint=P["leaf"], tint_b=P["under"])

	def flower(q, f, s=1.0):
		x, y = perp(f)
		for i in range(5):
			rd = x * math.cos(i * TAU / 5) + y * math.sin(i * TAU / 5)
			b.leaf(q, (rd * 0.92 + f * 0.36).normalized(), f, 0.037 * s, shape(0.62, 0.5, 0.46), rows=4, fold=0.18, curl=0.3,
				tint=lambda t: P["flower_base"] if t < 0.3 else P["flower"], tint_b=P["flower_base"], th=0.001)
		b.lathe([(0, 0.0), (0.0095 * s, 0.001), (0.009 * s, 0.0055), (0, 0.004)], q, f, 8, tint=P["stamen"])
		b.blob(q + f * 0.006 * s, 0.0038 * s, f, seg=5, rings=3, sz=1.2, tint=P["carpel"])

	if stage == 1:
		top, az = seedling(b, r, P["stem"], P["leaf"], P["under"], h=0.026, cot=0.02, cot_w=0.34)
		st = polyline(V((0.002, 0, -0.002)), sph(az, rad(70)), 0.036, n=3, bend=(0, 0, -0.3))
		b.tube(st, 0.002, 0.0017, P["stem"], seg=4, cap0=False, cap1=False)
		hand(st[-1], az, 0.022, nseg=5)
		return b, parts
	g = 1.0 if stage == 3 else 0.55
	gl = 1.0 if stage == 3 else 0.72
	b.blob(V((0, 0, 0.0)), 0.013 * g, UP, seg=7, rings=3, sz=0.5, tint=P["root"], warp=jitter(r, 0.0015))
	nl = 4 if stage == 3 else 3
	for i in range(nl):
		az = -math.pi / 2 + 1.0 + i * TAU / nl + r.uniform(-0.2, 0.2)
		pet = polyline(V((0.004 * math.cos(az), 0.004 * math.sin(az), 0.0)), sph(az, rad(80)), r.uniform(0.13, 0.15) * (1.0 if stage == 3 else 0.72), n=4, bend=sph(az, -0.5) * 0.95)
		b.tube(pet, 0.0036, 0.0028, P["stem"], seg=4, cap0=False, cap1=True)
		hand(pet[-1], az, 0.08 * gl, el=rad(-8 if stage == 3 else 0))
	if stage == 2:
		return b, parts
	for k, (az, H) in enumerate(((-math.pi / 2 - 0.15, 0.22), (-math.pi / 2 + 1.25, 0.19), (math.pi / 2 + 1.0, 0.23))):
		st = polyline(V((0.004 * math.cos(az), 0.004 * math.sin(az), 0.0)), sph(az, rad(84)), H, n=4, bend=sph(az, -0.2) * 0.5, wander=0.02, r=r)
		b.tube(st, 0.0034, 0.0028, P["stem"], seg=4, cap0=False, cap1=False)
		flower(st[-1], (sph(az, 0) * 0.75 + UP * 0.66).normalized(), 1.0 - 0.06 * k)
	st = polyline(V((0, 0.004, 0.0)), sph(1.4, rad(80)), 0.15, n=4, bend=sph(1.4, -0.8) * 1.1)
	b.tube(st, 0.003, 0.0026, P["stem"], seg=4, cap0=False, cap1=False)
	T = (st[-1] - st[-2]).normalized()
	b.blob(st[-1] + T * 0.009, 0.0088, T, seg=6, rings=4, sz=1.35, tint=P["flower_base"])
	for az in order():
		az += -math.pi / 2 + 0.3
		pm = Mesh()
		c, s = math.cos(az), math.sin(az)

		def Q(rr, z, side=0.0):
			return V((rr * c - side * s, rr * s + side * c, z))
		pts = [Q(0.03, -0.01), Q(0.038, 0.007), Q(0.05, 0.013, 0.003), Q(0.063, 0.01, 0.005), Q(0.072, -0.001, 0.004), Q(0.076, -0.012, 0.002)]
		pts = [p + V((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-0.5, 0.5))) * 0.0015 for p in pts]
		pm.tube(pts, radii=[0.0092, 0.0089, 0.0084, 0.0072, 0.0055, 0.004], tint=P["root"], seg=6, cap0=False, tip=0.002)
		parts.append(pm)
	return b, parts


SPECIES = [("Mandrake", mandrake), ("Belladonna", belladonna), ("Wolfsbane", wolfsbane), ("Vervain", vervain), ("Yarrow", yarrow),
	("Fern", fern), ("Henbane", henbane), ("Mugwort", mugwort), ("Rue", rue), ("Hellebore", hellebore)]


# ------------------------------------------------------------------ objects
# What part of a plant each palette entry colours: the foliage (what wilts:
# Pot paints it by the plant's mood), its crown or root at the soil, or its
# blossoms (flowers, buds, calyces, which keep their own colours).
LEAF_KEYS = {"leaf", "under", "stem", "young"}
ROOT_KEYS = {"root", "rootdark", "scale", "tuber", "tuber_top"}


def split(name, m):
	"""Divide a plant's body into Leaves, Flowers and Root by the tint of each face."""
	group = {}
	for k, h in PAL[name].items():
		group[h] = "Leaves" if k in LEAF_KEYS else "Root" if k in ROOT_KEYS else "Flowers"
	out = {}
	remap = {}
	for f, t in zip(m.f, m.t):
		g = group[t]
		sub = out.setdefault(g, Mesh())
		rm = remap.setdefault(g, {})
		idx = []
		for i in f:
			if i not in rm:
				rm[i] = sub.add(m.v[i])
			idx.append(rm[i])
		sub.f.append(tuple(idx))
		sub.t.append(t)
	return out


def make_obj(name, m):
	me = bpy.data.meshes.new(name)
	me.from_pydata([tuple(v) for v in m.v], [], m.f)
	tints = sorted(set(m.t), key=m.t.index)
	att = me.attributes.new("tint", "INT", "FACE")
	att.data.foreach_set("value", [tints.index(t) for t in m.t])
	me.shade_smooth()
	me.set_sharp_from_angle(angle=rad(60))
	me.update()
	o = bpy.data.objects.new(name, me)
	bpy.context.scene.collection.objects.link(o)
	main = max(tints, key=m.t.count)
	o["cls"] = K.LIVING
	o["val"] = 0.5
	o["colour"] = main
	o["grain"] = (0.0, 0.0, 1.0)
	o["glow"] = False
	for k in ("glass", "flame", "bright", "contents"):
		o[k] = False
	o["tints"] = tints
	return o


def recolour():
	"""After bake(): each face takes its own tint (alpha: class, or 1 to glow)."""
	base_a = (K.LIVING + 0.5) / 16.0
	for o in bpy.data.objects:
		if o.type != "MESH" or "tints" not in o:
			continue
		me = o.data
		tints = list(o["tints"])
		rgb = [[int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)] for h in tints]
		ti = [0] * len(me.polygons)
		me.attributes["tint"].data.foreach_get("value", ti)
		col = me.color_attributes["Col"]
		for poly in me.polygons:
			k = ti[poly.index]
			a = 1.0 if tints[k] in GLOW else base_a
			c = (rgb[k][0], rgb[k][1], rgb[k][2], a)
			for li in poly.loop_indices:
				col.data[li].color_srgb = c
		me.attributes.remove(me.attributes["tint"])


def build():
	stats = {}
	for name, fn in SPECIES:
		if ONLY and name not in ONLY:
			continue
		for stage in (1, 2, 3):
			r = random.Random(zlib.crc32(name.encode()) + stage * 7)
			body, parts = fn(stage, r)
			st = {"parts": []}
			for g, sub in split(name, body).items():
				make_obj("%s__%d__%s" % (name, stage, g), sub)
				st[g.lower()] = sub.tris()
			for i, pm in enumerate(parts):
				make_obj("%s__%d__Part_%d" % (name, stage, i), pm)
				st["parts"].append(pm.tris())
			st["total"] = body.tris() + sum(st["parts"])
			stats.setdefault(name, {})[stage] = st
			lo = min(min(v.z for v in body.v), min((min(v.z for v in pm.v) for pm in parts), default=0))
			hi = max(max(v.z for v in body.v), max((max(v.z for v in pm.v) for pm in parts), default=0))
			wide = max(math.hypot(v.x, v.y) for v in body.v)
			# the pot's rim: nothing may stick out of the soil disc below the rim's height
			clash = sum(1 for m in [body] + parts for v in m.v if math.hypot(v.x, v.y) > RIM_R and v.z < RIM_Z)
			if clash:
				print("RIM %s stage %d: %d vertices outside r %.3f below z %.3f" % (name, stage, clash, RIM_R, RIM_Z))
			st["height"] = round(hi, 3)
			st["depth"] = round(lo, 3)
			st["radius"] = round(wide, 3)
			print("PLANT %-10s stage %d  tris %5d (leaves %d, flowers %d, root %d, parts %s)  height %.3f  below %.3f  radius %.3f" % (
				name, stage, st["total"], st.get("leaves", 0), st.get("flowers", 0), st.get("root", 0), st["parts"], hi, lo, wide))
	return stats


# ------------------------------------------------------------------ preview
INK = "36271d"
PAPER = "f1ead9"
LIGHT = V((-0.45, -0.55, 0.7)).normalized()


def _toon_nodes(nt, colour_socket, alpha_socket=None):
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	geo = nt.nodes.new("ShaderNodeNewGeometry")
	dot = nt.nodes.new("ShaderNodeVectorMath")
	dot.operation = "DOT_PRODUCT"
	nt.links.new(geo.outputs["Normal"], dot.inputs[0])
	dot.inputs[1].default_value = LIGHT
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.interpolation = "CONSTANT"
	ramp.color_ramp.elements[0].position = 0.0
	ramp.color_ramp.elements[0].color = (0.5, 0.5, 0.5, 1)
	ramp.color_ramp.elements[1].position = 0.14
	ramp.color_ramp.elements[1].color = (1, 1, 1, 1)
	nt.links.new(dot.outputs["Value"], ramp.inputs["Fac"])
	mul = nt.nodes.new("ShaderNodeMix")
	mul.data_type = "RGBA"
	mul.blend_type = "MULTIPLY"
	mul.inputs["Factor"].default_value = 1.0
	nt.links.new(colour_socket, mul.inputs[6])
	nt.links.new(ramp.outputs["Color"], mul.inputs[7])
	# pigment pools at the edges
	d2 = nt.nodes.new("ShaderNodeVectorMath")
	d2.operation = "DOT_PRODUCT"
	nt.links.new(geo.outputs["Normal"], d2.inputs[0])
	nt.links.new(geo.outputs["Incoming"], d2.inputs[1])
	ab = nt.nodes.new("ShaderNodeMath")
	ab.operation = "ABSOLUTE"
	nt.links.new(d2.outputs["Value"], ab.inputs[0])
	mr = nt.nodes.new("ShaderNodeMapRange")
	mr.inputs["From Min"].default_value = 0.05
	mr.inputs["From Max"].default_value = 0.45
	mr.inputs["To Min"].default_value = 0.75
	mr.inputs["To Max"].default_value = 1.0
	nt.links.new(ab.outputs[0], mr.inputs["Value"])
	rim = nt.nodes.new("ShaderNodeMix")
	rim.data_type = "RGBA"
	rim.blend_type = "MULTIPLY"
	rim.inputs["Factor"].default_value = 1.0
	nt.links.new(mul.outputs[2], rim.inputs[6])
	nt.links.new(mr.outputs[0], rim.inputs[7])
	last = rim.outputs[2]
	if alpha_socket is not None:
		gt = nt.nodes.new("ShaderNodeMath")
		gt.operation = "GREATER_THAN"
		gt.inputs[1].default_value = 0.97
		nt.links.new(alpha_socket, gt.inputs[0])
		mx = nt.nodes.new("ShaderNodeMix")
		mx.data_type = "RGBA"
		nt.links.new(gt.outputs[0], mx.inputs["Factor"])
		nt.links.new(last, mx.inputs[6])
		nt.links.new(colour_socket, mx.inputs[7])
		last = mx.outputs[2]
	em = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(last, em.inputs["Color"])
	nt.links.new(em.outputs[0], out.inputs["Surface"])


def pv_living():
	m = bpy.data.materials.new("pv_living")
	m.use_nodes = True
	nt = m.node_tree
	nt.nodes.clear()
	vc = nt.nodes.new("ShaderNodeVertexColor")
	vc.layer_name = "Col"
	_toon_nodes(nt, vc.outputs["Color"], vc.outputs["Alpha"])
	return m


def pv_flat(hexs):
	m = bpy.data.materials.new("pv_" + hexs)
	m.use_nodes = True
	nt = m.node_tree
	nt.nodes.clear()
	rgb = nt.nodes.new("ShaderNodeRGB")
	rgb.outputs[0].default_value = L.lin(hexs)
	_toon_nodes(nt, rgb.outputs[0])
	return m


def pv_pot():
	"""A stand-in pot (the real one is modelled elsewhere): soil at z = 0."""
	m = Mesh()
	m.lathe([(0, -0.125), (0.08, -0.125), (0.1, -0.005), (0.112, 0.0), (0.112, 0.018), (0.1, 0.018), (0.098, 0.0)], O, UP, 24, tint="b8a888")
	me = bpy.data.meshes.new("pvpot")
	me.from_pydata([tuple(v) for v in m.v], [], m.f)
	me.shade_smooth()
	s = Mesh()
	s.lathe([(0, -0.004), (0.099, -0.004), (0.099, 0.0), (0, 0.001)], O, UP, 24)
	sm = bpy.data.meshes.new("pvsoil")
	sm.from_pydata([tuple(v) for v in s.v], [], s.f)
	me.materials.append(pv_flat("cbbd9c"))
	sm.materials.append(pv_flat("5a4838"))
	return me, sm


def preview(outdir):
	os.makedirs(outdir, exist_ok=True)
	scene = bpy.context.scene
	liv = pv_living()
	plants = {}
	for o in list(bpy.data.objects):
		if o.type == "MESH" and "__" in o.name:
			o.data.materials.clear()
			o.data.materials.append(liv)
			o.hide_render = True
			nm, st, what = o.name.split("__")
			plants.setdefault(nm, {}).setdefault(int(st), []).append(o)
	potme, soilme = pv_pot()
	labelm = L.emit(INK, 1.0, name="pv_label")
	w = bpy.data.worlds.new("pvw")
	scene.world = w
	w.use_nodes = True
	w.node_tree.nodes["Background"].inputs["Color"].default_value = L.lin(PAPER)
	w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
	scene.render.engine = "CYCLES"
	scene.cycles.samples = 12
	scene.cycles.use_denoising = False
	scene.cycles.max_bounces = 0
	scene.view_settings.view_transform = "Standard"
	scene.view_settings.look = "None"
	scene.render.film_transparent = False
	scene.render.use_freestyle = True
	scene.render.line_thickness_mode = "ABSOLUTE"
	scene.render.line_thickness = 1.1
	fs = bpy.context.view_layer.freestyle_settings
	fs.crease_angle = rad(88)      # the game creases at 45 degrees of smooth normal; flat facets here
	ls = fs.linesets[0]
	ls.select_by_visibility = True
	ls.select_silhouette = ls.select_border = ls.select_crease = True
	ls.select_external_contour = True
	ls.linestyle.color = L.lin(INK)[:3]
	labels = bpy.data.collections.new("labels")
	scene.collection.children.link(labels)
	ls.select_by_collection = True
	ls.collection = labels
	ls.collection_negation = "EXCLUSIVE"
	cam = bpy.data.objects.new("pvcam", bpy.data.cameras.new("pvcam"))
	scene.collection.objects.link(cam)
	scene.camera = cam
	made = []

	def clear():
		for o in made:
			bpy.data.objects.remove(o, do_unlink=True)
		made.clear()

	def place(objs, loc, pot=True, rotz=0.0, scale=1.0):
		for o in objs:
			d = o.copy()
			d.location = loc
			d.rotation_euler = (0, 0, rotz)
			d.scale = (scale, scale, scale)
			d.hide_render = False
			scene.collection.objects.link(d)
			made.append(d)
		if pot:
			for me in (potme, soilme):
				d = bpy.data.objects.new("pv", me)
				d.location = loc
				d.scale = (scale, scale, scale)
				scene.collection.objects.link(d)
				made.append(d)

	def label(text, loc, size, elev):
		cu = bpy.data.curves.new("lab", "FONT")
		cu.body = text
		cu.size = size
		cu.align_x = "CENTER"
		o = bpy.data.objects.new("lab", cu)
		o.location = loc
		o.rotation_euler = (math.pi / 2 - elev, 0, 0)
		o.data.materials.append(labelm)
		labels.objects.link(o)
		made.append(o)

	def grid(path, cells, ncols, cw, rh, ppm, elev=rad(22), zmid=0.16, lab=0.035, labz=-0.2):
		"""cells: (label, objects[, scale[, turn]]) laid out in rows, seen
		from in front and a little above with an orthographic camera."""
		clear()
		nrows = (len(cells) + ncols - 1) // ncols
		for idx, cell in enumerate(cells):
			text, objs = cell[0], cell[1]
			sc = cell[2] if len(cell) > 2 else 1.0
			rz = cell[3] if len(cell) > 3 else 0.0
			cx, cz = (idx % ncols) * cw, -(idx // ncols) * rh
			place(objs, (cx, 0, cz), rotz=rz, scale=sc)
			if text:
				label(text, (cx, -0.16, cz + labz), lab, elev)
		W = ncols * cw
		Hh = nrows * rh * math.cos(elev)
		cam.data.type = "ORTHO"
		cam.data.sensor_fit = "HORIZONTAL"
		cam.data.ortho_scale = W
		vd = V((0, math.cos(elev), -math.sin(elev)))
		tgt = V(((ncols - 1) * cw / 2, 0, -(nrows - 1) * rh / 2 + zmid))
		cam.location = tgt - vd * 6
		cam.rotation_euler = (math.pi / 2 - elev, 0, 0)
		scene.render.resolution_x = int(W * ppm)
		scene.render.resolution_y = int(Hh * ppm)
		scene.render.filepath = path
		bpy.ops.render.render(write_still=True)
		print("PREVIEW", path)

	names = [n for n, _ in SPECIES if n in plants]

	def objs(n, st, k=5):
		return [o for o in plants[n][st] if "Part_" not in o.name or int(o.name.rsplit("_", 1)[1]) < k]
	which = os.environ.get("PLANTS_SHEETS", "contact,bearing,sprouts,parts,bench,close").split(",")
	half = (len(names) + 1) // 2
	if "contact" in which:      # every plant at every stage
		cells = []
		for st in (3, 2, 1):
			for n in names:
				cells.append(("%s %d" % (n, st), objs(n, st)))
		grid(os.path.join(outdir, "contact.png"), cells, len(names), 0.42, 0.74, 400, zmid=0.1)
	if "bearing" in which:      # the grown plants, big
		grid(os.path.join(outdir, "bearing.png"), [(n, objs(n, 3)) for n in names], half, 0.42, 0.78, 760, zmid=0.1)
	if "sprouts" in which:
		grid(os.path.join(outdir, "sprouts.png"), [(n, objs(n, 1)) for n in names], half, 0.26, 0.38, 1100, elev=rad(32), zmid=-0.06, lab=0.022, labz=-0.17)
	if "parts" in which:        # 5, 2 and 0 cuttings left
		cells = []
		for k in (5, 2, 0):
			for n in names:
				cells.append(("%s %d" % (n, k), objs(n, 3, k)))
		grid(os.path.join(outdir, "parts.png"), cells, len(names), 0.42, 0.74, 400, zmid=0.1)
	if "close" in which:        # each plant: grown from three sides, young, sprout (x3)
		for n in names:
			cells = [("%s 3" % n, objs(n, 3)), ("turned", objs(n, 3), 1.0, TAU / 3), ("turned", objs(n, 3), 1.0, 2 * TAU / 3),
				("young", objs(n, 2)), ("sprout x3", objs(n, 1), 3.0)]
			grid(os.path.join(outdir, "close_%s.png" % n), cells, 5, 0.44, 0.8, 900, elev=rad(32), zmid=0.07, labz=-0.18)
	if "bench" in which:        # from where the herbalist stands: the ten pots on the bench
		clear()
		for i, n in enumerate(names):
			place(objs(n, 3), ((i - (len(names) - 1) / 2) * 0.36, 0, 0))
		cam.data.type = "PERSP"
		cam.data.lens = 17
		cam.data.sensor_fit = "AUTO"
		cam.location = (0.0, -1.45, 0.8)
		L.look(cam, (0.0, 0.0, 0.1))
		scene.render.resolution_x = 1800
		scene.render.resolution_y = 700
		scene.render.filepath = os.path.join(outdir, "bench.png")
		bpy.ops.render.render(write_still=True)
		print("PREVIEW bench")


# ------------------------------------------------------------------ main
L.reset()
for m in list(bpy.data.meshes):
	bpy.data.meshes.remove(m)
STATS = build()
U.bake()
recolour()
os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
U.export(OUT)
with open(os.path.splitext(OUT)[0] + "_stats.json", "w") as f:
	json.dump(STATS, f, indent=1)
if PREVIEW:
	preview(PREVIEW)
