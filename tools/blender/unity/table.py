"""The Alchemy Table's body and its instruments, for the Unity game to put in place
of the boxes and rods AlchemyTable.Build() makes in code. The round brass field
and the square engraved plate stay in code (they carry the engraving through
their own materials), and so does everything that moves: tokens, nails, the open
compass, threads, the light itself. Here are only the static bodies, and empties
marking where the code's parts go.

	xvfb-run -a blender -b --factory-startup --python tools/blender/unity/table.py -- <out.fbx>

	TABLE_PREVIEWS=<dir>   also renders preview PNGs into <dir> (the brass field and plate
	                       the code keeps are drawn in orange, with a few tokens, to show the fit)
	TABLE_STATS=<file>     writes the names, triangle counts, bounds and anchors as JSON

Pieces (each is what the game parents as one thing; all share the Table's origin):
	TableOak         the oak stand: a top of four boards between breadboard ends, an
	                 apron with a drawer front (the drawer of proofs, static), four
	                 stop-chamfered legs, a box stretcher, the token tray on the near edge
	TableLamp        the hanging lamp: a beaten iron shade, a glass oil cup in an iron
	                 ring, its flame and oil (Flame), a chain up to the ceiling beam
	CompassResting   brass dividers, closed, lying on the oak at the right
	Spool            a brass spool; Spool__Silk is the red silk wound on it (and its loose end)
	NailDish         a pewter dish of seven silver nails
	TableDressing    chalk in a box and a stub of it, a turned box of incense cones and
	                 its lid, a wax tablet and stylus: on the oak's left, clear of the field

Each piece is an empty <Piece> holding one mesh per material kind, named
<Piece>__Ink, __Living, __Glass, __Flame (the game picks the material from the text
after the last "__"; Spool__Silk is Living, kept apart so it can be recoloured), and
anchors <Piece>__Anchor_<What> as empties.

Coordinates. The Table's origin is the floor under its centre. Unity's Table frame
has y up, +z away from the player (toward Fire, the top of the map) and +x to the
player's right; the tray is on the near side, at -z. Everything here is modelled
in that frame with Blender +Z up and the near side toward Blender -Y, so a point
the C# puts at Unity (x, y, z) is modelled at Blender (x, z, y). Just before export
every piece is turned half round about Z, about the origin, as apparatus.py and
bottles.py do; the room's export maps Blender (x, y, z) to Unity (-x, z, -y), so in
Unity a point modelled at (x, y, z) lands at (x, z, y) in the Table's frame.

The instruments rest on the oak just beyond the brass field's rim (COMPASS_HINGE,
SPOOL_AT, DISH_AT below), not where the C# put them, which is on the field itself.

The print data (unity_export.bake: tone, class, carved-line UVs) is baked in the
Table's frame. The oak is pushed through a gentle noise field (legs a little
splayed and crooked, edges not quite straight) that leaves the top's surface
exactly flat wherever the brass field, the tray and the instruments sit.
"""
import bpy, bmesh, json, math, os, random, sys
from mathutils import Vector, Matrix, noise
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "concepts"))
sys.path.insert(0, HERE)
import lib as L
import house_kit as K
from house_kit import tag
import unity_export as U

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT = ARGS[0] if ARGS else os.path.join(REPO, "art", "staging", "table", "Table.fbx")
PREVIEWS = os.environ.get("TABLE_PREVIEWS")
STATS = os.environ.get("TABLE_STATS")

EXPORT_ROT = Matrix.Rotation(math.pi, 4, "Z")   # the half turn: near side from Blender -Y to +Y

# the code's numbers (AlchemyTable.cs, TableView.cs)
OAK_TOP, DISK_TOP, PLATE_TOP = 0.87, 0.886, 0.9
PLATE, DISK_R, OAK = 0.82, 0.66, 1.6
TOKEN_R, TOKEN_H = 0.0115, 0.006
TRAY_Y, TRAY_FLOOR = -0.72, OAK_TOP + 0.012          # the code's Tray transform; tokens lie on 0.882
SLOTS = [-0.39 + k * 0.065 for k in range(12)]       # AlchemyTable.TraySpot
LIGHT = Vector((0.0, 0.05, PLATE_TOP + 1.35))        # the lamp's light (Unity (0, 2.25, 0.05))
BEAM_UNDER = 3.074                                   # the great beam's underside over the lamp, read from LabRoom.fbx
EYE = Vector((0.0, -0.8, PLATE_TOP + 1.42))          # TableView's eye and where it looks
LOOK = Vector((0.0, -0.13, PLATE_TOP))
# where the instruments rest (modelling frame x, y = Unity x, z). The C# puts the compass's hinge at
# (0.6, 0.2) and the spool at (0.62, -0.12): both on the brass field (radius 0.66), the spool sunk
# 16 mm into it and covering its engraved rim. Here they lie on the oak beyond the field's edge.
COMPASS_HINGE, COMPASS_TIPS = (0.729, 0.214), (0.712, 0.044)
SPOOL_AT = (0.722, -0.118)
DISH_AT = (0.642, -0.425)
BUDGET = dict(TableOak=6000, TableLamp=1500, CompassResting=800, Spool=800, NailDish=800, TableDressing=1500)

# hand tints (Living) and tones (Ink: 0 black .. 1 paper)
BRASS, STEEL, PEWTER, SILVER, SILK = "c89a50", "aab0b4", "a09d94", "d3d6d8", "b0283a"
OAKTOP, OAKEND, OAKLEG, OAKAPRON, OAKRAIL, OAKTRAY, OAKDRAWER, PEG, IRON = 0.44, 0.40, 0.34, 0.32, 0.30, 0.50, 0.38, 0.22, 0.1

# the oak's plan
LEG = 0.65            # legs' centres at (+-LEG, +-LEG)
LEG_H = 0.0525        # half the leg's width at the foot (0.055 at the top)
UNDER = OAK_TOP - 0.06   # the top's underside, 0.81
APRON_BOT = 0.69
APRON_FACE = 0.695    # the apron's outer face, 1 cm inside the legs'
APRON_T = 0.03
DRAWER_X = 0.25       # the drawer opening: x +-0.25, z 0.712 .. the top
DRAWER_Z0 = 0.712
BOARD_EDGES = [-0.8, -0.415, 0.01, 0.405, 0.8]   # the four boards of the top, front to back
END_IN, END_OUT = 0.7, 0.8                     # breadboard ends: x 0.7 .. 0.8 each side
END_LONG = 0.805                               # they stand 5 mm proud of the boards, front and back (the boards have shrunk)
JOINT, OVER = 0.003, 0.0008                    # the joints' chamfers (a V-groove), and how far each board runs under its neighbour


# ------------------------------------------------------------------ bookkeeping (as apparatus.py)
PIECES = {}     # piece -> {anchors {what: Vector in the modelling frame}}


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
	"""Everything made inside belongs to the piece `name`."""

	def __init__(self, name):
		self.name = name
		PIECES.setdefault(name, dict(anchors={}))

	def __exit__(self, *a):
		super().__exit__(*a)
		for o in self.objs:
			o["piece"] = self.name
		return False


def anchor(pname, what, loc):
	PIECES[pname]["anchors"][what] = Vector(loc)


def mark(objs, **kw):
	for o in objs:
		for k, v in kw.items():
			o[k] = v
	return objs


def smoothstep(a, b, x):
	t = min(1.0, max(0.0, (x - a) / (b - a)))
	return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ shapes
def mesh_from(name, build):
	"""Make an object from a bmesh filled by build(bm)."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	build(bm)
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, None)


def loft(sections, name="loft", cap0=True, cap1=True, closed=True):
	"""Quads between successive loops of points (all the same length), capped at the ends."""
	def build(bm):
		rings = [[bm.verts.new(Vector(p)) for p in s] for s in sections]
		n = len(sections[0])
		m = n if closed else n - 1
		for a, b in zip(rings, rings[1:]):
			for i in range(m):
				j = (i + 1) % n
				bm.faces.new((a[i], a[j], b[j], b[i]))
		if cap0:
			bm.faces.new(list(reversed(rings[0])))
		if cap1:
			bm.faces.new(rings[-1])
	return mesh_from(name, build)


def lathe(prof, loc=(0, 0, 0), seg=16, name="lathe", sharp=40.0):
	return L.lathe(prof, loc, None, seg=seg, name=name, sharp=sharp)


def lathe_on(prof, origin, axis, seg=12, name="lathe", sharp=40.0, spin=0.0):
	"""A lathe turned about `axis` through `origin` (the profile's z runs along the axis)."""
	o = L.lathe(prof, (0, 0, 0), None, seg=seg, name=name, sharp=sharp)
	q = Vector(axis).normalized().to_track_quat("Z", "Y")
	o.matrix_basis = Matrix.Translation(Vector(origin)) @ q.to_matrix().to_4x4() @ Matrix.Rotation(spin, 4, "Z")
	return o


def tube(pts, r, r_end=None, seg=6, name="tube"):
	return L.tube(pts, r, None, r_end=r_end, seg=seg, name=name)


def loop_tube(pts, r, seg=3, name="loop"):
	"""A closed cord through the points (no caps): a chain link, a ring."""
	def build(bm):
		P = [Vector(p) for p in pts]
		n = len(P)
		c = sum(P, Vector()) / n
		nrm = (P[0] - c).cross(P[n // 4] - c).normalized()
		rings = []
		for k, p in enumerate(P):
			t = (P[(k + 1) % n] - P[k - 1]).normalized()
			side = t.cross(nrm).normalized()
			up = side.cross(t).normalized()
			rings.append([bm.verts.new(p + (side * math.cos(2 * math.pi * i / seg + 0.3) + up * math.sin(2 * math.pi * i / seg + 0.3)) * r) for i in range(seg)])
		for k in range(n):
			a, b = rings[k], rings[(k + 1) % n]
			for i in range(seg):
				j = (i + 1) % seg
				bm.faces.new((a[i], a[j], b[j], b[i]))
	o = mesh_from(name, build)
	for p in o.data.polygons:
		p.use_smooth = True
	return o


def torus(c, R, r, normal, nmaj=12, nmin=4, name="ring_cyl"):
	n = Vector(normal).normalized()
	a = n.orthogonal().normalized()
	b = n.cross(a)
	pts = [Vector(c) + (a * math.cos(2 * math.pi * i / nmaj) + b * math.sin(2 * math.pi * i / nmaj)) * R for i in range(nmaj)]
	return loop_tube(pts, r, seg=nmin, name=name)


def slab(outline, origin, U_, V_, N_, t, name="slab", chamfer=0.0):
	"""A flat board: outline [(u, v), ...] in the plane (U_, V_) through origin, t thick along N_."""
	o0, u, v, n = Vector(origin), Vector(U_), Vector(V_), Vector(N_)
	def build(bm):
		F = [bm.verts.new(o0 + u * a + v * b) for a, b in outline]
		B = [bm.verts.new(o0 + u * a + v * b + n * t) for a, b in outline]
		bm.faces.new(F)
		bm.faces.new(list(reversed(B)))
		k = len(outline)
		for i in range(k):
			j = (i + 1) % k
			bm.faces.new((F[j], F[i], B[i], B[j]))
	ob = mesh_from(name, build)
	if chamfer:
		m = ob.modifiers.new("chamfer", "BEVEL")
		m.width = chamfer
		m.segments = 1
		m.limit_method = "ANGLE"
		m.angle_limit = math.radians(40)
	return ob


def box(size, loc, name="box", chamfer=0.0, rotz=0.0):
	o = L.box(size, loc, None, rot=(0, 0, rotz), name=name)
	if chamfer:
		m = o.modifiers.new("chamfer", "BEVEL")
		m.width = chamfer
		m.segments = 1
		m.limit_method = "ANGLE"
	return o


def rounded_rect(x0, x1, y0, y1, r, n=3):
	"""Counter-clockwise outline of a rectangle with rounded corners (4 (n + 1) points)."""
	pts = []
	for cx, cy, a0 in ((x1 - r, y0 + r, -math.pi / 2), (x1 - r, y1 - r, 0.0), (x0 + r, y1 - r, math.pi / 2), (x0 + r, y0 + r, math.pi)):
		for k in range(n + 1):
			a = a0 + (math.pi / 2) * k / n
			pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
	return pts


def stud(r, loc, name="stud"):
	"""A nail head: an octahedron, too small to need more."""
	def build(bm):
		vs = [bm.verts.new(Vector(loc) + Vector(v)) for v in ((r, 0, 0), (-r, 0, 0), (0, r, 0), (0, -r, 0), (0, 0, r * 0.6), (0, 0, -r * 0.6))]
		for a, b in ((0, 2), (2, 1), (1, 3), (3, 0)):
			bm.faces.new((vs[a], vs[b], vs[4]))
			bm.faces.new((vs[b], vs[a], vs[5]))
	return mesh_from(name, build)


# ------------------------------------------------------------------ the oak's parts
def edge_pts(kind, size, s_side, zt, sign, start_side):
	"""The points of a top edge in a board's section (s across, z up): `kind` 'round'
	(a worn quarter round, 4 points) or 'chamfer' (2 points). sign +1: the edge is at the
	board's high-s side, -1 at its low-s side. Ordered from the side face to the top if
	start_side, else from the top to the side."""
	if kind == "round":
		c = (s_side - sign * size, zt - size)
		angs = [0, 30, 60, 90]
		pts = [(c[0] + sign * size * math.cos(math.radians(a)), c[1] + size * math.sin(math.radians(a))) for a in angs]
	else:
		pts = [(s_side, zt - size), (s_side - sign * size, zt)]
	return pts if start_side else list(reversed(pts))


def board(axis, s0, s1, us, zt, zb, e0, e1, b0=0.0, b1=0.0, end_c=JOINT, corner=None, ov=(0.0, 0.0), name="board"):
	"""A board lofted along `axis` ('x' or 'y') through the stations us, its section running
	from s0 to s1 across. e0, e1 are its top edges at s0 and s1: (kind, size or size(u)).
	b0, b1 chamfer the bottom edges. The first and last stations are lowered by end_c
	(the end's chamfer). corner = (side, R) rounds the plan corners on that side. ov pushes
	the s0 and s1 sides out (a joint's overlap into the next board)."""
	s0, s1 = s0 - ov[0], s1 + ov[1]
	def f(sz, u):
		return sz(u) if callable(sz) else sz
	secs = []
	for k, u in enumerate(us):
		r0, r1 = f(e0[1], u), f(e1[1], u)
		pts = [(s0 + max(b0, 1e-4), zb), (s1 - max(b1, 1e-4), zb), (s1, zb + max(b1, 1e-4))]
		pts += edge_pts(e1[0], r1, s1, zt, +1, True)
		pts += edge_pts(e0[0], r0, s0, zt, -1, False)
		pts += [(s0, zb + max(b0, 1e-4))]
		if k in (0, len(us) - 1):
			pts = [(s, min(z, zt - end_c)) for s, z in pts]
		if corner:
			side, R = corner
			half = max(abs(us[0]), abs(us[-1]))
			d = max(0.0, abs(u) - (half - R))
			ci = R - math.sqrt(max(0.0, R * R - d * d))
			edge = s1 if side > 0 else s0
			pts = [(s - side * ci if abs(s - edge) < 0.03 else s, z) for s, z in pts]
		if axis == "x":
			secs.append([(u, s, z) for s, z in pts])
		else:
			secs.append([(s, u, z) for s, z in pts])
	o = loft(secs, name=name)
	o["nosub"] = True
	return o


def leg_section(cx, cy, z, h, c):
	"""A square leg's section, its corners chamfered by c (8 points)."""
	pts = [(h, -h + c), (h, h - c), (h - c, h), (-h + c, h), (-h, h - c), (-h, -h + c), (-h + c, -h), (h - c, -h)]
	return [(cx + x, cy + y, z) for x, y in pts]


def leg_h(z):
	return LEG_H + 0.0025 * z / UNDER


def leg(cx, cy, name="leg"):
	"""A heavy oak leg, square where the rails join it, chamfered between with run-out stops,
	its foot worn round."""
	levels = [(0.0, -0.004, 0.007), (0.016, 0.0, 0.004), (0.172, 0.0, 0.0015), (0.205, 0.0, 0.021),
		(0.632, 0.0, 0.021), (0.665, 0.0, 0.0015), (UNDER + 0.004, 0.0, 0.0015)]
	secs = [leg_section(cx, cy, z, leg_h(z) + dh, c) for z, dh, c in levels]
	o = loft(secs, name=name, cap0=True, cap1=False)
	o["nosub"] = True
	return o


def peg(p, axis, r=0.0055, out=0.0022, name="peg"):
	"""A trenail's end, standing a little proud of the face."""
	a = Vector(axis).normalized()
	p = Vector(p)
	return tube([p - a * 0.003, p + a * out], r, seg=6, name=name)


def rail(axis, at, us, s_half, zb, zt, dip=None, name="rail"):
	"""A stretcher: a bar along `axis` with chamfered edges; dip(u) wears its top down."""
	secs = []
	for u in us:
		d = dip(u) if dip else 0.0
		c = 0.007 + 0.5 * d
		t = zt - d
		pts = [(-s_half + 0.003, zb), (s_half - 0.003, zb), (s_half, zb + 0.003), (s_half, t - c), (s_half - c, t), (-s_half + c, t), (-s_half, t - c), (-s_half, zb + 0.003)]
		if axis == "x":
			secs.append([(u, at + s, z) for s, z in pts])
		else:
			secs.append([(at + s, u, z) for s, z in pts])
	o = loft(secs, name=name)
	o["nosub"] = True
	return o


def apron_outline(drawer=False):
	"""The apron board's outline (u along it, v up): an arched lower edge with a drop at the
	middle; the front one is straight, with the drawer's opening cut down from the top."""
	half = LEG - leg_h(0.75) + 0.008
	if drawer:
		bottom = [(-half, APRON_BOT), (-0.06, APRON_BOT), (-0.045, APRON_BOT - 0.006), (-0.026, APRON_BOT - 0.0125), (0.0, APRON_BOT - 0.0155),
			(0.026, APRON_BOT - 0.0125), (0.045, APRON_BOT - 0.006), (0.06, APRON_BOT), (half, APRON_BOT)]
		top = [(half, UNDER), (DRAWER_X, UNDER), (DRAWER_X, DRAWER_Z0), (-DRAWER_X, DRAWER_Z0), (-DRAWER_X, UNDER), (-half, UNDER)]
		return bottom + top
	ogee = [(0.515, 0.69), (0.502, 0.6912), (0.49, 0.6975), (0.48, 0.707), (0.467, 0.7155), (0.448, 0.7198), (0.43, 0.72)]
	drop = [(0.075, 0.72), (0.058, 0.7175), (0.042, 0.711), (0.024, 0.7035), (0.0, 0.7005)]
	pts = [(-half, APRON_BOT)] + [(-u, v) for u, v in ogee] + [(-u, v) for u, v in drop] + [(u, v) for u, v in reversed(drop[:-1])] + list(reversed(ogee)) + [(half, APRON_BOT)]
	pts += [(half, UNDER), (-half, UNDER)]
	return pts


def bracket_outline():
	"""A cove-cut spandrel under the apron, against the leg (u from the leg's face)."""
	pts = [(0.0, APRON_BOT + 0.004), (0.0, 0.615)]
	cu, cv, ru, rv = 0.066, 0.615, 0.066, APRON_BOT - 0.615
	for k in range(1, 6):
		a = math.pi - (math.pi / 2) * k / 6
		pts.append((cu + ru * math.cos(a), cv + rv * math.sin(a)))
	pts.append((0.066, APRON_BOT + 0.004))
	return pts


def trough(cx, cy, ox, oy, ix, iy, zb, zf, zt, name="tray"):
	"""The token tray: one block of oak, hollowed, its floor at zf; rounded inside and out,
	the outer top edge chamfered. It sits 0.5 mm into the top."""
	O = rounded_rect(cx - ox, cx + ox, cy - oy, cy + oy, 0.02)
	O2 = rounded_rect(cx - ox + 0.0035, cx + ox - 0.0035, cy - oy + 0.0035, cy + oy - 0.0035, 0.0165)
	I = rounded_rect(cx - ix, cx + ix, cy - iy, cy + iy, 0.011)
	I2 = rounded_rect(cx - ix - 0.0015, cx + ix + 0.0015, cy - iy - 0.0015, cy + iy + 0.0015, 0.0125)
	rings = [[(x, y, zb) for x, y in O], [(x, y, zt - 0.0035) for x, y in O], [(x, y, zt) for x, y in O2],
		[(x, y, zt) for x, y in I2], [(x, y, zt - 0.0015) for x, y in I], [(x, y, zf) for x, y in I]]
	o = loft(rings, name=name, cap0=True, cap1=True)
	o["nosub"] = True
	return o


# ------------------------------------------------------------------ 1. the oak stand
def table_oak():
	P = "TableOak"
	with piece(P):
		# the top: four boards along x, of uneven widths, between two breadboard ends.
		# The near edge is worn round where arms have rested on it for years.
		ue = END_IN + OVER
		us = [-ue, -ue + JOINT, -0.47, -0.3, -0.15, 0.0, 0.15, 0.3, 0.47, ue - JOINT, ue]
		wear = lambda x: 0.0085 + 0.0045 * math.exp(-(x / 0.3) ** 2)
		tones = [0.45, 0.42, 0.46, 0.43]
		for i in range(4):
			y0, y1 = BOARD_EDGES[i], BOARD_EDGES[i + 1]
			e0 = ("round", wear) if i == 0 else ("chamfer", JOINT)
			e1 = ("round", 0.009) if i == 3 else ("chamfer", JOINT)
			b0 = 0.011 if i == 0 else 0.0
			b1 = 0.011 if i == 3 else 0.0
			with tag(K.WOOD, tones[i], grain=(1, 0, 0)):
				o = board("x", y0, y1, us if i == 0 else [us[0], us[1], -0.35, 0.0, 0.35, us[-2], us[-1]], OAK_TOP, UNDER, e0, e1, b0, b1,
					ov=(0.0 if i == 0 else OVER, 0.0 if i == 3 else OVER), name="board%d" % i)
				o["topboard"] = True
		vs = [-END_LONG, -END_LONG + 0.002, -0.797, -0.788, -0.775, -0.5, 0.0, 0.5, 0.775, 0.788, 0.797, END_LONG - 0.002, END_LONG]
		for side in (-1, 1):
			s0, s1 = (END_IN, END_OUT) if side > 0 else (-END_OUT, -END_IN)
			e_in, e_out = ("chamfer", JOINT), ("round", 0.010)
			e0, e1 = (e_in, e_out) if side > 0 else (e_out, e_in)
			with tag(K.WOOD, OAKEND, grain=(0, 1, 0)):
				o = board("y", s0, s1, vs, OAK_TOP, UNDER, e0, e1, 0.011 if side < 0 else 0.0, 0.011 if side > 0 else 0.0,
					corner=(side, 0.028), ov=(OVER, 0.0) if side > 0 else (0.0, OVER), name="breadboard")
				o["topboard"] = True
			# the trenails that pin the boards' tongues into the end, flush and dark
			with tag(K.WOOD, PEG, grain=(0, 0, 1)):
				for y in (-0.62, -0.36, 0.36, 0.62):
					tube([(side * 0.736, y, OAK_TOP - 0.004), (side * 0.736, y, OAK_TOP + 0.0012)], 0.0065, seg=6, name="toppeg")

		# four legs
		for sx in (-1, 1):
			for sy in (-1, 1):
				with tag(K.WOOD, OAKLEG, grain=(0, 0, 1)):
					leg(sx * LEG, sy * LEG, name="leg")

		# the apron: arched on three sides; in front, straight, with the drawer
		for name, origin, U_, N_, drawer in (
				("apron_back", (0, APRON_FACE, 0), (1, 0, 0), (0, -1, 0), False),
				("apron_right", (APRON_FACE, 0, 0), (0, 1, 0), (-1, 0, 0), False),
				("apron_left", (-APRON_FACE, 0, 0), (0, 1, 0), (1, 0, 0), False),
				("apron_front", (0, -APRON_FACE, 0), (1, 0, 0), (0, 1, 0), True)):
			with tag(K.WOOD, OAKAPRON, grain=U_):
				slab(apron_outline(drawer), origin, U_, (0, 0, 1), N_, APRON_T, name=name, chamfer=0.003)
		# cove-cut spandrels under the apron, against each leg
		with tag(K.WOOD, OAKAPRON, grain=(0, 0, 1)):
			for sx in (-1, 1):
				for sy in (-1, 1):
					face_x = sx * (LEG - leg_h(0.65))      # the leg's inner faces
					face_y = sy * (LEG - leg_h(0.65))
					# under the front/back apron, running in from the leg toward the middle
					slab(bracket_outline(), (face_x, sy * (APRON_FACE - 0.003), 0), (-sx, 0, 0), (0, 0, 1), (0, -sy, 0), 0.022, name="spandrel", chamfer=0.002)
					# under the side apron
					slab(bracket_outline(), (sx * (APRON_FACE - 0.003), face_y, 0), (0, -sy, 0), (0, 0, 1), (-sx, 0, 0), 0.022, name="spandrel", chamfer=0.002)

		# the box stretcher, low; the front rail worn hollow by feet
		with tag(K.WOOD, OAKRAIL, grain=(1, 0, 0)):
			rail("x", -LEG, [-0.6, -0.4, -0.25, -0.12, 0.0, 0.12, 0.25, 0.4, 0.6], 0.021, 0.115, 0.165,
				dip=lambda x: 0.011 * math.exp(-((x - 0.03) / 0.2) ** 2), name="rail_front")
			rail("x", LEG, [-0.6, -0.2, 0.2, 0.6], 0.021, 0.115, 0.165, name="rail_back")
		with tag(K.WOOD, OAKRAIL, grain=(0, 1, 0)):
			for sx in (-1, 1):
				rail("y", sx * LEG, [-0.6, -0.2, 0.2, 0.6], 0.021, 0.075, 0.125, name="rail_side")

		# trenails through the legs, pinning the aprons' and stretchers' tenons
		with tag(K.WOOD, PEG, grain=(0, 0, 1)):
			for sx in (-1, 1):
				for sy in (-1, 1):
					for z in (0.727, 0.773):
						h = leg_h(z)
						peg((sx * (LEG - 0.028), sy * (LEG + h), z), (0, sy, 0))
						peg((sx * (LEG + h), sy * (LEG - 0.028), z), (sx, 0, 0))
					peg((sx * (LEG - 0.026), sy * (LEG + leg_h(0.14)), 0.14), (0, sy, 0))
					peg((sx * (LEG + leg_h(0.1)), sy * (LEG - 0.026), 0.1), (sx, 0, 0))

		# the drawer of proofs: its front a little proud, a raised field, an iron drop ring
		yf = -APRON_FACE - 0.003
		with tag(K.WOOD, OAKDRAWER, grain=(1, 0, 0)):
			g = 0.0025
			slab([(-DRAWER_X + g, DRAWER_Z0 + g), (DRAWER_X - g, DRAWER_Z0 + g), (DRAWER_X - g, UNDER - g), (-DRAWER_X + g, UNDER - g)],
				(0, yf, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 0.023, name="drawer_front", chamfer=0.003)
			m = 0.014
			slab([(-DRAWER_X + m, DRAWER_Z0 + m), (DRAWER_X - m, DRAWER_Z0 + m), (DRAWER_X - m, UNDER - m), (-DRAWER_X + m, UNDER - m)],
				(0, yf - 0.0025, 0), (1, 0, 0), (0, 0, 1), (0, 1, 0), 0.003, name="drawer_field", chamfer=0.0022)
		with tag(K.WOOD, 0.06, grain=(1, 0, 0)):
			# darkness behind the drawer's gaps
			L.box((2 * DRAWER_X + 0.01, 0.01, UNDER - DRAWER_Z0 + 0.004), (0, -APRON_FACE + APRON_T + 0.006, (UNDER + DRAWER_Z0) / 2), None, name="drawer_dark")
		zr = (DRAWER_Z0 + UNDER) / 2 + 0.008
		yr = yf - 0.0025
		with tag(K.IRON, IRON, grain=(0, 0, 1)):
			# a rosette backplate, a staple, and the ring hanging from it against the wood
			ros = []
			for k in range(16):
				a = 2 * math.pi * k / 16 + math.pi / 16
				r = 0.017 if k % 2 == 0 else 0.0105
				ros.append((r * math.cos(a), r * math.sin(a)))
			slab(ros, (0, yr, zr), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0.0022, name="rose")
			tube([(0, yr - 0.002, zr), (0, yr - 0.009, zr)], 0.003, seg=6, name="staple")
			ring_c = Vector((0, yr - 0.0075, zr - 0.0205))
			torus(ring_c, 0.019, 0.0026, (0, -1, 0.18), nmaj=14, nmin=4, name="dropring")
			for x in (-0.009, 0.009):
				stud(0.0018, (x, yr - 0.0024, zr + 0.009))
				stud(0.0018, (x, yr - 0.0024, zr - 0.009))
			# a keyhole plate on the field's left, its slot dark
			kx = -0.19
			slab([(0.0, 0.017), (0.008, 0.012), (0.009, -0.012), (0.0, -0.019), (-0.009, -0.012), (-0.008, 0.012)],
				(kx, yr, zr - 0.004), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0.0018, name="keyplate")
		with tag(K.IRON, 0.02, grain=(0, 0, 1)):
			slab([(-0.0016, 0.004), (0.0016, 0.004), (0.0016, -0.001), (0.0032, -0.0075), (-0.0032, -0.0075), (-0.0016, -0.001)],
				(kx, yr - 0.0019, zr - 0.004), (1, 0, 0), (0, 0, 1), (0, -1, 0), 0.0004, name="keyhole")

		# the token tray on the near edge: carved from one block, twelve shallow cups for the tokens
		with tag(K.WOOD, OAKTRAY, grain=(1, 0, 0)):
			tray = trough(0.0, TRAY_Y, 0.452, 0.062, 0.437, 0.0515, OAK_TOP - 0.0005, TRAY_FLOOR, OAK_TOP + 0.026)
		tray["tray"] = True
		tray["true"] = True
		cups(tray)

		# old marks on the top, off the field: a ring scorched by a hot pot, and a cup's stain
		with tag(K.WOOD, 0.14, grain=(1, 0, 0)):
			mark([annulus((0.575, 0.6), 0.041, 0.056, OAK_TOP + 0.0006, seed=3, seg=30, gap=(2.2, 0.7), name="scorch")], nosub=True)

	anchor(P, "Tray", (0.0, TRAY_Y, TRAY_FLOOR))
	anchor(P, "Field", (0.0, 0.0, OAK_TOP))
	anchor(P, "Drawer", (0.0, yf, (DRAWER_Z0 + UNDER) / 2))
	anchor(P, "DrawerRing", tuple(ring_c))


def annulus(c, r0, r1, z, seed=0, seg=20, gap=(0.0, 0.0), name="mark"):
	"""A flat ring lying on the top, uneven, thinning to nothing across `gap` (angle, width):
	where a hot pot was set down once."""
	rr = random.Random(seed)
	ph = [rr.uniform(0, 6.28) for _ in range(4)]
	def build(bm):
		inn, out = [], []
		for k in range(seg + 1):
			a = gap[0] + gap[1] / 2 + (2 * math.pi - gap[1]) * k / seg
			wob = 0.035 * math.sin(2 * a + ph[0]) + 0.02 * math.sin(3 * a + ph[1])
			thin = math.sin(math.pi * k / seg) ** 0.35
			rm = (r0 + r1) / 2 * (1 + wob)
			hw = (r1 - r0) / 2 * thin * (1 + 0.3 * math.sin(5 * a + ph[2]))
			inn.append(bm.verts.new((c[0] + (rm - hw) * math.cos(a), c[1] + (rm - hw) * math.sin(a), z)))
			out.append(bm.verts.new((c[0] + (rm + hw) * math.cos(a), c[1] + (rm + hw) * math.sin(a), z)))
		for k in range(seg):
			bm.faces.new((inn[k], out[k], out[k + 1], inn[k + 1]))
	o = mesh_from(name, build)
	for p in o.data.polygons:
		if p.normal.z < 0:
			p.flip()
	return o


def cups(tray):
	"""Cut twelve shallow round cups into the tray's floor, one under each token's place."""
	def build(bm):
		for x in SLOTS:
			prof = [(0.0, TRAY_FLOOR - 0.0026), (0.0085, TRAY_FLOOR - 0.0021), (0.0136, TRAY_FLOOR + 0.0001), (0.0136, TRAY_FLOOR + 0.004), (0.0, TRAY_FLOOR + 0.004)]
			seg = 12
			rings = []
			for r, z in prof:
				if r < 1e-6:
					rings.append([bm.verts.new((x, TRAY_Y, z))])
				else:
					rings.append([bm.verts.new((x + r * math.cos(2 * math.pi * i / seg), TRAY_Y + r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
			for a, b in zip(rings, rings[1:]):
				for i in range(seg):
					j = (i + 1) % seg
					if len(a) == 1:
						bm.faces.new((a[0], b[j], b[i]))
					elif len(b) == 1:
						bm.faces.new((a[i], a[j], b[0]))
					else:
						bm.faces.new((a[i], a[j], b[j], b[i]))
	c = mesh_from("cutter_cups", build)
	c.hide_render = True
	c.hide_viewport = True
	m = tray.modifiers.new("cups", "BOOLEAN")
	m.operation = "DIFFERENCE"
	m.solver = "EXACT"
	m.object = c


# ------------------------------------------------------------------ 2. the lamp
def table_lamp():
	P = "TableLamp"
	ax = Vector((LIGHT.x, LIGHT.y, 0.0))
	zl = LIGHT.z
	with piece(P):
		# the flame on the oil, and the oil glowing in its glass
		with tag(K.FLAME, 1.0, flame=True):
			lathe([(0, zl - 0.006), (0.0042, zl - 0.003), (0.0068, zl + 0.004), (0.0063, zl + 0.013), (0.0038, zl + 0.025), (0.0012, zl + 0.035), (0, zl + 0.04)],
				ax, seg=8, name="flame", sharp=70.0)
			lathe([(0, zl - 0.098), (0.008, zl - 0.094), (0.026, zl - 0.062), (0.040, zl - 0.028), (0.0455, zl - 0.006), (0, zl - 0.006)], ax, seg=10, name="oil_fill")
		# the glass cup, conical, with a knob at its foot; its inner wall down to the oil
		with tag(K.GLASS, 0.9, glass=True):
			lathe([(0, zl - 0.122), (0.0072, zl - 0.115), (0.006, zl - 0.105), (0.0105, zl - 0.098), (0.028, zl - 0.067),
				(0.043, zl - 0.032), (0.0505, zl - 0.007), (0.0525, zl + 0.002), (0.0505, zl + 0.0035), (0.0485, zl - 0.004), (0, zl - 0.004)],
				ax, seg=10, name="lampglass")
		with tag(K.IRON, IRON, grain=(0, 0, 1)):
			# the iron ring the glass hangs in, and three rods up to the shade's crown
			zr = zl - 0.024
			torus(ax + Vector((0, 0, zr)), 0.0485, 0.0026, (0, 0, 1), nmaj=12, nmin=3, name="cupring_cyl")
			for k in range(3):
				a = math.pi / 2 + k * 2 * math.pi / 3
				d = Vector((math.cos(a), math.sin(a), 0))
				tube([ax + d * 0.0485 + Vector((0, 0, zr + 0.002)), ax + d * 0.03 + Vector((0, 0, zl + 0.07)), ax + d * 0.013 + Vector((0, 0, zl + 0.18))],
					0.0017, seg=3, name="hanger")
		# the shade: beaten iron, a wide bell with a rolled rim, to throw the light down on the plate
		with tag(K.IRON, 0.14, grain=(0, 0, 1)):
			z0 = zl + 0.05
			prof = [(0.0235, z0 + 0.14), (0.06, z0 + 0.12), (0.11, z0 + 0.075), (0.152, z0 + 0.025), (0.165, z0 + 0.007),
				(0.1702, z0 - 0.001), (0.165, z0 - 0.007), (0.157, z0 - 0.002),
				(0.106, z0 + 0.066), (0.057, z0 + 0.11), (0.0235, z0 + 0.13), (0.0235, z0 + 0.14)]
			SEG = 12
			sh = lathe(prof, ax, seg=SEG, name="shade_lathe", sharp=50.0)
			rr = random.Random(12)
			bumps = [rr.uniform(-1, 1) for _ in range(SEG)]
			for v in sh.data.vertices:
				a = math.atan2(v.co.y, v.co.x)
				k = int(round(a / (2 * math.pi / SEG))) % SEG
				r = math.hypot(v.co.x, v.co.y)
				f = 1 + 0.006 * bumps[k] * smoothstep(0.03, 0.12, r)
				v.co.x *= f
				v.co.y *= f
				v.co.z += 0.0012 * bumps[(k + 4) % SEG] * smoothstep(0.05, 0.16, r)
			# four straps riveted over it, crown to rim
			for k in range(4):
				a = math.pi / 4 + k * math.pi / 2 + 2 * math.pi / SEG / 2
				d = Vector((math.cos(a), math.sin(a), 0))
				outer = prof[:5]
				pts = []
				for f in (0.08, 0.4, 0.72, 0.97):
					i = min(3, int(f * 4))
					t = f * 4 - i
					(r0, q0), (r1, q1) = outer[i], outer[i + 1]
					r, zz = r0 + (r1 - r0) * t, q0 + (q1 - q0) * t
					n2 = Vector((q1 - q0, -(r1 - r0))).normalized()      # outward in the (r, z) plane
					pts.append(ax + d * (r + n2.x * 0.0028) + Vector((0, 0, zz + n2.y * 0.0028)))
				tube(pts, 0.003, seg=3, name="strap")
			# its crown, and an eye for the chain
			zc = z0 + 0.128
			lathe([(0, zc), (0.0265, zc), (0.0285, zc + 0.008), (0.026, zc + 0.016), (0.016, zc + 0.022), (0.0115, zc + 0.03), (0, zc + 0.034)], ax, seg=10, name="crown_lathe")
			ze = zc + 0.034 + 0.0095
			eye = torus(ax + Vector((0, 0, ze)), 0.0095, 0.0025, (0, 1, 0), nmaj=8, nmin=3, name="eye_ring")
		# the chain, link by link, up to a staple driven into the beam
		with tag(K.IRON, IRON, grain=(0, 0, 1)):
			l, rr_, w = 0.02, 0.011, 0.0028
			pitch = 2 * (l + rr_) - 2 * w
			c = ze + 0.0095 - (0.0025 + w) + (l + rr_)
			n = 0
			while c + (l + rr_) - 2 * w < BEAM_UNDER - 0.022:
				turn = math.pi / 2 if n % 2 == 0 else 0.0
				side = Vector((math.cos(turn), math.sin(turn), 0))
				pts = []
				for k in range(4):
					a = math.radians(k * 60)
					pts.append(ax + Vector((0, 0, c + l)) + side * (rr_ * math.cos(a)) + Vector((0, 0, rr_ * math.sin(a))))
				for k in range(4):
					a = math.radians(180 + k * 60)
					pts.append(ax + Vector((0, 0, c - l)) + side * (rr_ * math.cos(a)) + Vector((0, 0, rr_ * math.sin(a))))
				loop_tube(pts, w, seg=3, name="link")
				top_wire = c + l + rr_
				c += pitch
				n += 1
			zs = top_wire - w - 0.003          # the staple's wire, under the top link's
			turn = 0.0 if (n - 1) % 2 == 0 else math.pi / 2
			side = Vector((math.cos(turn), math.sin(turn), 0))
			pts = [ax + side * -0.013 + Vector((0, 0, BEAM_UNDER + 0.05)), ax + side * -0.013 + Vector((0, 0, zs + 0.008))]
			for k in range(1, 4):
				a = math.pi + math.pi * k / 4
				pts.append(ax + side * (0.013 * math.cos(a)) + Vector((0, 0, zs + 0.008 + 0.013 * math.sin(a) * 0.62)))
			pts += [ax + side * 0.013 + Vector((0, 0, zs + 0.008)), ax + side * 0.013 + Vector((0, 0, BEAM_UNDER + 0.05))]
			tube(pts, 0.003, seg=3, name="beam_staple")
			# a square rove where it enters the beam
			L.box((0.04, 0.022, 0.004), ax + Vector((0, 0, BEAM_UNDER - 0.001)), None, rot=(0, 0, turn), name="rove")
	anchor(P, "Light", tuple(LIGHT))
	anchor(P, "Beam", tuple(ax + Vector((0, 0, BEAM_UNDER))))
	return n


# ------------------------------------------------------------------ 3. the dividers
def compass_resting():
	"""Brass dividers, closed, lying on the oak at the right, their steel points toward the player."""
	P = "CompassResting"
	H = Vector(COMPASS_HINGE + (0.0,))
	tip2 = Vector(COMPASS_TIPS + (0.0,))
	a = (tip2 - H).normalized()
	b = Vector((-a.y, a.x, 0))
	zh = OAK_TOP + 0.0058                    # the joint's middle (it is 11.6 mm thick and lies on the oak)
	with piece(P):
		with tag(K.BRASS, 0.7, colour=BRASS):
			# the joint: a scalloped round head, a rivet each side
			def head(bm):
				top, bot = [], []
				for k in range(16):
					t = 2 * math.pi * k / 16
					r = 0.0148 + 0.0013 * math.cos(8 * t)
					p = H + Vector((r * math.cos(t), r * math.sin(t), 0))
					bot.append(bm.verts.new((p.x, p.y, OAK_TOP + 0.0002)))
					top.append(bm.verts.new((p.x, p.y, OAK_TOP + 0.0116)))
				bm.faces.new(top)
				bm.faces.new(list(reversed(bot)))
				for k in range(16):
					l = (k + 1) % 16
					bm.faces.new((bot[k], bot[l], top[l], top[k]))
			mesh_from("compass_head", head)
			lathe([(0, OAK_TOP + 0.0146), (0.0036, OAK_TOP + 0.0138), (0.0054, OAK_TOP + 0.0119), (0.0054, OAK_TOP + 0.0112), (0, OAK_TOP + 0.0112)],
				H, seg=8, name="rivet_lathe")
			# a turned finial out behind the head, to hold it by
			lathe_on([(0, 0), (0.0036, 0.0), (0.0036, 0.004), (0.0054, 0.0072), (0.0036, 0.0102), (0.0032, 0.0128), (0.0056, 0.017), (0.0047, 0.0212), (0, 0.024)],
				H - a * 0.0135 + Vector((0, 0, zh)), -a, seg=10, name="finial_lathe")
			# the legs, tapering, a bead where each leaves the head
			for s in (-1, 1):
				secs = []
				for t in (0.0, 0.06, 0.3, 0.62, 0.84):
					c = H + a * (0.011 + t * 0.161) + b * s * (0.0055 - 0.0048 * t)
					w = 0.0084 - 0.0055 * t
					h = 0.0064 - 0.003 * t
					if t == 0.06:
						w, h = w + 0.0016, h + 0.0012
					zc = OAK_TOP + h / 2 + 0.0026 * (1 - t / 0.84) * 0.9
					secs.append(hex_section(c, a, b, zc, w, h))
				o = loft(secs, name="compass_leg")
				o["leg_end"] = s
				LEGS_END[s] = secs[-1]
		with tag(K.IRON, 0.6, colour=STEEL):
			for s in (-1, 1):
				last = LEGS_END[s]
				c = H + a * 0.172 + b * s * 0.0004
				tipz = OAK_TOP + 0.0008
				def point(bm, last=last, c=c, tipz=tipz):
					ring = [bm.verts.new(Vector(p)) for p in last]
					tip = bm.verts.new((c.x, c.y, tipz))
					n = len(ring)
					for i in range(n):
						bm.faces.new((ring[i], ring[(i + 1) % n], tip))
					bm.faces.new(list(reversed(ring)))
				mesh_from("compass_point", point)
	anchor(P, "Hinge", (H.x, H.y, zh))
	anchor(P, "Tips", (H + a * 0.172).to_tuple()[:2] + (OAK_TOP + 0.001,))


LEGS_END = {}


def hex_section(c, a, b, zc, w, h):
	"""A divider leg's section: a flattened hexagon, w wide (along b), h thick."""
	pts = [(w / 2, 0.0), (w * 0.32, h / 2), (-w * 0.32, h / 2), (-w / 2, 0.0), (-w * 0.32, -h / 2), (w * 0.32, -h / 2)]
	return [tuple(c + b * u + Vector((0, 0, zc + v))) for u, v in pts]


# ------------------------------------------------------------------ 4. the spool of silk
def spool():
	P = "Spool"
	S = Vector(SPOOL_AT + (0.0,))
	z = OAK_TOP
	with piece(P):
		with tag(K.BRASS, 0.7, colour=BRASS):
			lathe([(0, z), (0.0225, z), (0.026, z + 0.0022), (0.026, z + 0.0048), (0.0235, z + 0.0072), (0.0105, z + 0.0075),
				(0.0105, z + 0.0445), (0.0235, z + 0.0448), (0.026, z + 0.0472), (0.026, z + 0.0498), (0.0225, z + 0.052),
				(0.0062, z + 0.0525), (0.0069, z + 0.0565), (0.0043, z + 0.0602), (0, z + 0.0612)], S, seg=16, name="spool_lathe", sharp=35.0)
	with piece(P):
		with tag(K.LIVING, 0.5, colour=SILK):
			silk = lathe([(0, z + 0.0076), (0.0182, z + 0.0076), (0.0199, z + 0.0135), (0.0207, z + 0.026), (0.0199, z + 0.0385), (0.0182, z + 0.0444), (0, z + 0.0444)],
				S, seg=16, name="silk_lathe", sharp=60.0)
			rr = random.Random(31)
			for v in silk.data.vertices:
				r = math.hypot(v.co.x, v.co.y)
				if r > 0.01:
					k = 1 + 0.02 * noise.noise(Vector((v.co.x * 300, v.co.y * 300, v.co.z * 900)))
					v.co.x *= k
					v.co.y *= k
			# the loose end: off the bobbin, down, and lying out across the oak
			t0 = math.radians(-78)
			d = Vector((math.cos(t0), math.sin(t0), 0))
			tg = Vector((-d.y, d.x, 0))
			p0 = S + d * 0.0203 + Vector((0, 0, z + 0.024))
			pts = [p0, p0 + d * 0.0035 - tg * 0.002 + Vector((0, 0, -0.008)), p0 + d * 0.008 - tg * 0.003 + Vector((0, 0, -0.018)),
				S + d * 0.034 + Vector((0, 0, z + 0.0012))]
			last = pts[-1]
			for k, (dx, dy) in enumerate(((0.012, -0.012), (0.02, -0.026), (0.022, -0.042), (0.016, -0.056), (0.019, -0.068))):
				pts.append(Vector((last.x + dx * 0.9, last.y + dy, z + 0.0009)))
			tube(pts, 0.0009, seg=3, name="silk_end")
	anchor(P, "Base", (S.x, S.y, z))
	anchor(P, "ThreadEnd", tuple(pts[-1]))


# ------------------------------------------------------------------ 5. the dish of nails
def nail_dish():
	P = "NailDish"
	D = Vector(DISH_AT + (0.0,))
	z = OAK_TOP
	floor = z + 0.0038
	with piece(P):
		with tag(K.BRASS, 0.7, colour=PEWTER):
			lathe([(0, z), (0.030, z), (0.0335, z + 0.0012), (0.0345, z + 0.0035), (0.042, z + 0.0105), (0.054, z + 0.0128), (0.057, z + 0.0138),
				(0.0572, z + 0.0158), (0.0545, z + 0.0162), (0.0425, z + 0.0138), (0.0335, z + 0.0052), (0.031, z + 0.0042), (0, floor)],
				D, seg=16, name="dish_lathe", sharp=35.0)
		with tag(K.BRASS, 0.8, colour=SILVER):
			# (dx, dy) of the nail's middle, its heading, how far it is lifted (lying across another)
			heap = [(-0.012, 0.004, 0.3, 0.0), (0.009, -0.01, 2.1, 0.0), (0.011, 0.011, 4.0, 0.0), (-0.004, -0.015, 5.3, 0.0),
				(-0.016, -0.008, 1.25, 0.0), (0.001, 0.003, 2.75, 0.0031), (0.005, -0.003, 0.85, 0.0062)]
			for dx, dy, yaw, lift in heap:
				dirv = Vector((math.cos(yaw), math.sin(yaw), 0))
				mid = D + Vector((dx, dy, 0))
				head_c = mid - dirv * 0.0085
				tip = mid + dirv * 0.0085
				zhead = floor + 0.0045 + lift
				ztip = floor + 0.0006 + lift * 0.6
				hc = Vector((head_c.x, head_c.y, zhead))
				tp = Vector((tip.x, tip.y, ztip))
				ax = (tp - hc).normalized()
				# a round head, then a square shank tapering to the point
				lathe_on([(0, -0.0024), (0.0045, -0.0024), (0.0045, -0.0005), (0, 0.0)], hc, ax, seg=8, name="nailhead", sharp=30.0)
				sq = []
				for frac, r in ((0.0, 0.0016), (1.0, 0.0004)):
					c = hc + (tp - hc) * frac
					side = ax.cross(Vector((0, 0, 1))).normalized()
					up = side.cross(ax).normalized()
					sq.append([tuple(c + (side * math.cos(t) + up * math.sin(t)) * r * 1.3) for t in (0.785, 2.356, 3.927, 5.498)])
				loft(sq, name="nailshank")
	anchor(P, "Centre", (D.x, D.y, floor))


# ------------------------------------------------------------------ 6. dressing on the left
def dressing():
	P = "TableDressing"
	z = OAK_TOP
	with piece(P):
		# a box of chalk, near the player's left hand; three sticks in it and a stub on the oak
		C = Vector((-0.626, -0.598, 0.0))
		yaw = 0.13
		R = Matrix.Rotation(yaw, 4, "Z")
		def at(x, y, zz):
			return C + (R @ Vector((x, y, 0))) + Vector((0, 0, zz))
		with tag(K.WOOD, 0.52, grain=(1, 0, 0)):
			w, d, h, t = 0.096, 0.058, 0.03, 0.006
			for size, loc in (((w, d, t), (0, 0, t / 2)), ((w, t, h), (0, -d / 2 + t / 2, h / 2)), ((w, t, h), (0, d / 2 - t / 2, h / 2)),
					((t, d - 2 * t, h), (-w / 2 + t / 2, 0, h / 2)), ((t, d - 2 * t, h), (w / 2 - t / 2, 0, h / 2))):
				o = box(size, at(loc[0], loc[1], z + loc[2]), name="chalkbox", chamfer=0.0012, rotz=yaw)
			# its lid, slid off and lying against the box's far side
			box((w + 0.004, d - 0.008, 0.005), at(0.006, d / 2 + 0.031, z + 0.0025), name="chalklid", chamfer=0.0012, rotz=yaw + 0.05)
		with tag(K.PLASTER, 0.95, grain=(1, 0, 0)):
			for (y, ln, x0, rot) in ((-0.012, 0.072, -0.004, 0.03), (0.0, 0.066, 0.002, -0.05), (0.012, 0.05, -0.008, 0.02)):
				p0 = at(x0 - ln / 2, y, z + t + 0.0056)
				p1 = at(x0 + ln / 2, y + rot * ln, z + t + 0.0056 + (0.002 if ln < 0.06 else 0.0))
				tube([p0, p1], 0.0054, seg=7, name="chalk")
			# the stub on the oak, worn to a slant at one end
			s0 = Vector((-0.598, -0.665, z + 0.0053))
			sd = Vector((math.cos(2.4), math.sin(2.4), 0))
			tube([s0, s0 + sd * 0.016, s0 + sd * 0.023 + Vector((0, 0, -0.0012))], 0.0053, r_end=0.0032, seg=7, name="chalkstub")
		anchor(P, "Chalk", tuple(s0 + sd * 0.011))

		# a turned box of incense cones on the far left, its lid set down beside it
		B = Vector((-0.642, 0.505, 0.0))
		with tag(K.WOOD, 0.46, grain=(0, 0, 1)):
			lathe([(0, z), (0.031, z), (0.0335, z + 0.003), (0.0342, z + 0.012), (0.0338, z + 0.031), (0.0326, z + 0.0336), (0.0292, z + 0.0336), (0.0286, z + 0.031),
				(0.0286, z + 0.0065), (0, z + 0.0065)], B, seg=14, name="pyx_lathe", sharp=35.0)
			Lc = Vector((-0.733, 0.432, 0.0))
			lathe([(0, z), (0.0352, z), (0.0362, z + 0.0035), (0.0362, z + 0.0105), (0.032, z + 0.0135), (0.0145, z + 0.0158), (0.0085, z + 0.0192),
				(0.0105, z + 0.0238), (0.0066, z + 0.0275), (0, z + 0.028)], Lc, seg=14, name="pyxlid_lathe", sharp=35.0)
		with tag(K.DEFAULT, 0.24, grain=(0, 0, 1)):
			cones = [(0.0, 0.0, 0.0, 0.0), (0.0128, 0.004, 0.0, 0.0), (-0.009, 0.0105, 0.0, 0.0), (-0.0075, -0.012, 0.0, 0.0), (0.006, -0.0135, 0.0, 0.0),
				(0.004, 0.013, 0.006, 0.55)]
			for dx, dy, lift, tilt in cones:
				o = lathe([(0, 0), (0.0072, 0), (0.0068, 0.003), (0, 0.0205)], (0, 0, 0), seg=8, name="cone_lathe")
				o.matrix_basis = Matrix.Translation(B + Vector((dx, dy, z + 0.0065 + lift))) @ Matrix.Rotation(tilt, 4, Vector((1, 0.4, 0)).normalized())
			# two fallen out on the oak, on their sides
			tilt = math.pi / 2 + math.atan2(0.0068, 0.0205 - 0.003)      # the line from shoulder to tip lies on the oak
			lift = 0.0068 * math.sin(tilt) - 0.003 * math.cos(tilt)
			for p, yaw2 in ((Vector((-0.6, 0.455, 0)), 0.6), (Vector((-0.588, 0.468, 0)), 2.5)):
				o = lathe([(0, 0), (0.0072, 0), (0.0068, 0.003), (0, 0.0205)], (0, 0, 0), seg=8, name="cone_lathe")
				o.matrix_basis = Matrix.Translation(p + Vector((0, 0, z + lift))) @ Matrix.Rotation(yaw2, 4, "Z") @ Matrix.Rotation(tilt, 4, "Y")
		anchor(P, "Incense", (B.x, B.y, z + 0.0065))

		# a wax tablet with its stylus, between them, on the breadboard end
		T = Vector((-0.728, 0.168, 0.0))
		yaw = 0.07
		R2 = Matrix.Rotation(yaw, 4, "Z")
		def at2(x, y, zz):
			return T + (R2 @ Vector((x, y, 0))) + Vector((0, 0, zz))
		tw, td, th, fr = 0.074, 0.104, 0.008, 0.009
		with tag(K.WOOD, 0.48, grain=(0, 1, 0)):
			box((tw, td, th - 0.002), at2(0, 0, z + (th - 0.002) / 2), name="tablet", chamfer=0.001, rotz=yaw)
			for size, loc in (((tw, fr, 0.002), (0, -td / 2 + fr / 2)), ((tw, fr, 0.002), (0, td / 2 - fr / 2)),
					((fr, td - 2 * fr, 0.002), (-tw / 2 + fr / 2, 0)), ((fr, td - 2 * fr, 0.002), (tw / 2 - fr / 2, 0))):
				box(size, at2(loc[0], loc[1], z + th - 0.001), name="tabletframe", chamfer=0.0006, rotz=yaw)
		with tag(K.DEFAULT, 0.13, grain=(1, 0, 0)):
			box((tw - 2 * fr, td - 2 * fr, 0.0008), at2(0, 0, z + th - 0.0016), name="wax", rotz=yaw)
		with tag(K.DEFAULT, 0.86, grain=(1, 0, 0)):
			s0 = at2(-0.02, -0.06, z + th + 0.0024)
			s1 = at2(0.028, 0.05, z + th + 0.0024)
			tube([s0, s0 + (s1 - s0) * 0.1, s1], 0.0011, r_end=0.0024, seg=6, name="stylus")
			o = L.sphere(0.0042, s1 + (s1 - s0).normalized() * 0.004, None, scale=(1.0, 1.0, 0.35), sub=1, name="stylus_end")


# ------------------------------------------------------------------ the hand-made wobble
NOFF = (Vector((0.0, 0.0, 0.0)), Vector((31.7, 7.3, 13.1)), Vector((-11.9, 23.3, -5.7)))


def nvec(p):
	"""A smooth noise vector. (mathutils.noise.noise_vector is not the same from one Blender run to
	the next; noise.noise is, so the vector is made of three of those, far apart.)"""
	return Vector([noise.noise(p + o) for o in NOFF])


def oak_wobble(objs, seed=7):
	"""Nothing is quite straight: the legs splay and lean a little, the edges wander. A smooth
	noise field moves every vertex of the stand (so joints stay joined), but on the top's
	face and what stands on it nothing moves up or down except at the far corners."""
	s = Vector((seed * 1.37, seed * 0.71, seed * 2.13))
	rr = random.Random(seed)
	spl = {}
	for sx in (-1, 1):
		for sy in (-1, 1):
			spl[(sx, sy)] = Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), 0)) * 0.007 + Vector((sx, sy, 0)) * 0.004

	def splay(p):
		u = min(1.0, max(0.0, (p.x / LEG + 1) / 2))
		v = min(1.0, max(0.0, (p.y / LEG + 1) / 2))
		d = spl[(-1, -1)] * (1 - u) * (1 - v) + spl[(1, -1)] * u * (1 - v) + spl[(-1, 1)] * (1 - u) * v + spl[(1, 1)] * u * v
		return d * max(0.0, (UNDER - p.z) / UNDER) ** 1.3

	def f(p):
		return nvec(p * 1.3 + s) * 0.0042 + nvec(p * 4.6 + s * 1.9 + Vector((3.1, 1.7, 7.3))) * 0.0013

	for o in objs:
		if o.get("true"):
			continue
		if not o.get("nosub") and max(o.dimensions) > 0.3:
			U._subdivide(o, 0.2)
		mw = o.matrix_basis
		inv = mw.inverted()
		for v in o.data.vertices:
			p = mw @ v.co
			d = f(p) + splay(p)
			if p.z > OAK_TOP - 0.006:
				d.z *= smoothstep(0.96, 1.12, math.hypot(p.x, p.y))
			if p.z < 0.004:
				d.z = 0.0
			v.co = inv @ (p + d)


# ------------------------------------------------------------------ checks
def bvh_of(objs):
	verts, polys = [], []
	for o in objs:
		mw = o.matrix_basis
		base = len(verts)
		verts += [mw @ v.co for v in o.data.vertices]
		polys += [[base + i for i in p.vertices] for p in o.data.polygons]
	return BVHTree.FromPolygons(verts, polys)


def checks():
	"""The top flat where the field and the tray sit; the tray's floor where the tokens lie;
	the instruments clear of the field and the tray. Prints what it finds; returns problems."""
	problems = []
	meshes = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece")]
	tops = bvh_of([o for o in meshes if o.get("topboard")])
	trayb = bvh_of([o for o in meshes if o.get("tray")])
	down = Vector((0, 0, -1))
	def hit(t, x, y):
		h = t.ray_cast(Vector((x, y, 1.2)), down)
		return h[0].z if h[0] is not None else None
	# under the field's rim, and a little inside it (the joints' grooves, 2 mm deep, are dips, not bumps)
	up = dip = groove = 0.0
	for r in (0.6, 0.64, 0.655, 0.66, 0.665):
		for k in range(720):
			a = math.radians(k * 0.5)
			x, y = r * math.cos(a), r * math.sin(a)
			z = hit(tops, x, y)
			if z is None:
				continue
			up = max(up, z - OAK_TOP)
			near_joint = min(abs(y - e) for e in BOARD_EDGES) < 0.004 or abs(abs(x) - END_IN) < 0.004
			if near_joint:
				groove = max(groove, OAK_TOP - z)
			else:
				dip = max(dip, OAK_TOP - z)
	print("CHECK top under the field's rim: highest +%.5f, lowest -%.5f m from %.3f (the joints' grooves -%.4f)" % (up, dip, OAK_TOP, groove))
	if up > 0.002 or dip > 0.002:
		problems.append("top not flat under the field: +%.4f -%.4f" % (up, dip))
	# under the tray, and under the instruments
	worst = 0.0
	for k in range(-46, 47):
		for y in (-0.782, -0.77, -0.75, -0.72, -0.69, -0.67, -0.658):
			z = hit(tops, k * 0.01, y)
			if z is not None:
				worst = max(worst, abs(z - OAK_TOP))
	print("CHECK top under the tray: worst %.5f m" % worst)
	if worst > 0.002:
		problems.append("top not flat under the tray: %.4f" % worst)
	worst = 0.0
	for cx, cy, rad in (COMPASS_HINGE + (0.03,), COMPASS_TIPS + (0.01,), SPOOL_AT + (0.028,), DISH_AT + (0.058,),
			(-0.626, -0.598, 0.06), (-0.642, 0.505, 0.036), (-0.733, 0.432, 0.037), (-0.728, 0.168, 0.065)):
		for k in range(24):
			a = 2 * math.pi * k / 24
			for f in (0.0, 0.5, 1.0):
				z = hit(tops, cx + rad * f * math.cos(a), cy + rad * f * math.sin(a))
				if z is not None and z > OAK_TOP - 0.0015:      # (ignore the joints' small grooves)
					worst = max(worst, abs(z - OAK_TOP))
	print("CHECK top under the instruments and dressing: worst %.5f m" % worst)
	if worst > 0.0015:
		problems.append("top not flat under the instruments: %.4f" % worst)
	# the tray's floor between the cups, and the cups under the tokens
	worst, cupz = 0.0, []
	for x in SLOTS:
		for dy in (-0.03, 0.0, 0.03):
			z = hit(trayb, x + 0.0325, TRAY_Y + dy)
			if z is not None and abs(x + 0.0325) < 0.43:
				worst = max(worst, abs(z - TRAY_FLOOR))
			z = hit(trayb, x + 0.02, TRAY_Y + dy * 0.5)
			if z is not None:
				worst = max(worst, abs(z - TRAY_FLOOR))
		z = hit(trayb, x, TRAY_Y)
		cupz.append(z)
	print("CHECK tray floor between the cups: worst %.5f m from %.3f; cups' bottoms %.4f..%.4f" % (worst, TRAY_FLOOR, min(cupz), max(cupz)))
	if worst > 0.0005:
		problems.append("tray floor off: %.4f" % worst)
	# a token at each slot must not touch the tray's walls (they rise above the floor only at the rims)
	for x in SLOTS:
		for k in range(16):
			a = 2 * math.pi * k / 16
			z = hit(trayb, x + TOKEN_R * 1.05 * math.cos(a), TRAY_Y + TOKEN_R * 1.05 * math.sin(a))
			if z is None or z > TRAY_FLOOR + 0.0004:
				problems.append("a token at x %.3f would sit on something at z %s" % (x, z))
				break
	# the instruments and dressing clear of the brass field, the tray and the edge
	for o in meshes:
		if o["piece"] in ("CompassResting", "Spool", "NailDish", "TableDressing"):
			mw = o.matrix_basis
			for v in o.data.vertices:
				p = mw @ v.co
				if p.z < DISK_TOP + 0.01 and math.hypot(p.x, p.y) < DISK_R + 0.004:
					problems.append("%s/%s on the field at %s" % (o["piece"], o.name, tuple(round(c, 3) for c in p)))
					break
				if abs(p.x) < 0.46 and -0.79 < p.y < -0.65:
					problems.append("%s/%s in the tray" % (o["piece"], o.name))
					break
				if abs(p.x) > 0.8 or abs(p.y) > 0.8:
					problems.append("%s/%s off the edge" % (o["piece"], o.name))
					break
				if p.z < OAK_TOP - 0.0002:
					problems.append("%s/%s below the oak at %.4f" % (o["piece"], o.name, p.z))
					break
	lowest = min((o.matrix_basis @ v.co).z for o in meshes if o["piece"] == "TableOak" for v in o.data.vertices)
	print("CHECK the oak's lowest point: %.4f" % lowest)
	if abs(lowest) > 1e-4:
		problems.append("the feet are not on the floor: %.4f" % lowest)
	for p in problems:
		print("CHECK PROBLEM", p)
	return problems


# ------------------------------------------------------------------ previews
def preview_colour(o):
	if o.get("ghost"):
		return (1.0, 0.42, 0.12, 1)
	if o.get("marker"):
		return (0.9, 0.05, 0.6, 1)
	if o.get("context"):
		return (0.62, 0.6, 0.56, 1)
	if o.get("colour"):
		return tuple(L.lin(o["colour"]))
	if o.get("flame"):
		return (1.0, 0.55, 0.12, 1)
	if o.get("glass"):
		return (0.75, 0.85, 0.88, 0.3)
	v = float(o.get("val", 0.7))
	if int(o.get("cls", 0)) == K.WOOD:
		return tuple(L.lin((min(1, v * 1.62), min(1, v * 1.3), v * 0.92)))
	return tuple(L.lin((v, v * 0.97, v * 0.9)))


def ghosts():
	"""The code's own parts: the brass field and the plate, a few tokens on the tray and the
	plate (orange); the floor, the rug and the beam (grey); the light (magenta)."""
	made = []
	with grab() as g:
		L.cyl(DISK_R, DISK_TOP - OAK_TOP, (0, 0, OAK_TOP), None, seg=96, name="g")
		L.box((PLATE, PLATE, PLATE_TOP - DISK_TOP), (0, 0, (DISK_TOP + PLATE_TOP) / 2), None, name="g")
		for k in (0, 1, 2, 3, 4, 7):
			L.cyl(TOKEN_R, TOKEN_H, (SLOTS[k], TRAY_Y, TRAY_FLOOR), None, seg=20, name="g")
		for x, y in ((-0.09, 0.21), (0.12, 0.15), (0.03, -0.12)):
			L.cyl(TOKEN_R, TOKEN_H, (x, y, PLATE_TOP), None, seg=20, name="g")
	mark(g.objs, ghost=True)
	made += g.objs
	with grab() as g:
		L.box((4.0, 4.0, 0.02), (0, 0, -0.01), None, name="ctx")
		o = L.box((2.4, 2.2, 0.015), (0, 0, 0.0075), None, name="ctx")
		o.rotation_euler.z = 0.04
		L.box((0.26, 3.0, 0.3), (-0.06, 0.0, BEAM_UNDER + 0.15), None, name="ctx")
	mark(g.objs, context=True)
	made += g.objs
	with grab() as g:
		L.sphere(0.006, LIGHT, None, sub=1, name="mark")
	mark(g.objs, marker=True)
	made += g.objs
	return made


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
	sh.show_object_outline = True
	sh.object_outline_color = (0.06, 0.04, 0.03)
	sh.show_specular_highlight = True
	s.display.light_direction = (-0.4, -0.55, 0.73)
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
	cam.data.clip_start = 0.01
	return cam


def shot(cam, name, w, h, loc, look, fov_y):
	s = bpy.context.scene
	s.render.resolution_x, s.render.resolution_y = w, h
	cam.location = loc
	L.look(cam, Vector(look))
	cam.data.sensor_fit = "VERTICAL"
	cam.data.angle_y = math.radians(fov_y)
	s.render.filepath = os.path.join(PREVIEWS, name)
	bpy.ops.render.render(write_still=True)
	print("PREVIEW", s.render.filepath)


def render_previews():
	os.makedirs(PREVIEWS, exist_ok=True)
	cam = setup_preview()
	extra = ghosts()
	for o in bpy.data.objects:
		if o.type == "MESH":
			o.color = preview_colour(o)
	# the player's view at the Table (TableView: eye, look point, 56 degrees, the game's 16:10 test screen)
	shot(cam, "player_view.png", 960, 600, EYE, LOOK, 56.0)
	# walking up to it, from the front left
	shot(cam, "three_quarter.png", 1000, 720, (-1.72, -2.02, 1.62), (0.0, -0.05, 0.6), 42.0)
	# across the room at eye height, the lamp over it
	shot(cam, "room_view.png", 800, 900, (1.25, -3.1, 1.6), (0.0, 0.0, 1.45), 62.0)
	# low, from the front right: the drawer, the apron, the legs and stretchers
	shot(cam, "front_low.png", 1000, 640, (0.75, -2.15, 0.62), (0.0, 0.0, 0.5), 36.0)
	# the lamp from below, as someone standing by the table sees it
	shot(cam, "lamp.png", 640, 800, (0.75, -0.95, 1.6), (0.0, 0.05, 2.4), 48.0)
	shot(cam, "lamp_side.png", 640, 800, (0.62, -1.05, 2.12), (0.0, 0.05, 2.5), 46.0)
	# the instruments on the right, and the dressing on the left, close
	shot(cam, "instruments.png", 900, 620, (0.34, -0.8, 1.12), (0.7, -0.1, OAK_TOP + 0.01), 40.0)
	shot(cam, "dressing_chalk.png", 800, 560, (-0.33, -0.98, 1.18), (-0.63, -0.6, OAK_TOP + 0.01), 30.0)
	shot(cam, "dressing_incense.png", 800, 560, (-0.32, 0.0, 1.2), (-0.69, 0.36, OAK_TOP + 0.01), 36.0)
	for o in extra:
		bpy.data.objects.remove(o, do_unlink=True)
	bpy.data.objects.remove(cam, do_unlink=True)


# ------------------------------------------------------------------ joining and export
def triangulate(o):
	bm = bmesh.new()
	bm.from_mesh(o.data)
	bmesh.ops.triangulate(bm, faces=bm.faces[:], quad_method="BEAUTY", ngon_method="BEAUTY")
	bm.to_mesh(o.data)
	bm.free()


def to_unity(v):
	"""The modelling frame -> Unity's Table frame (after the half turn)."""
	return (round(v[0], 4), round(v[2], 4), round(v[1], 4))


def finish():
	stats = {}
	for pname, P in PIECES.items():
		objs = [o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == pname]
		groups = {}
		for o in objs:
			k = o.get("kind", "Ink")
			if pname == "Spool" and o.get("colour") == SILK:
				k = "Silk"
			groups.setdefault(k, []).append(o)
		root = bpy.data.objects.new(pname, None)
		bpy.context.scene.collection.objects.link(root)
		root.empty_display_size = 0.1
		st = dict(objects={}, anchors={})
		lo = Vector((1e9, 1e9, 1e9))
		hi = -lo
		for kind, lst in sorted(groups.items()):
			if len(lst) > 1:
				with bpy.context.temp_override(active_object=lst[0], selected_editable_objects=lst, selected_objects=lst):
					bpy.ops.object.join()
			o = lst[0]
			o.name = "%s__%s" % (pname, kind)
			o.data.name = o.name
			o.data.transform(o.matrix_basis)
			o.matrix_basis = Matrix.Identity(4)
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
		st["budget"] = BUDGET.get(pname)
		stats[pname] = st
	return stats


def main():
	L.reset()
	for o in list(bpy.data.objects):
		bpy.data.objects.remove(o, do_unlink=True)
	table_oak()
	links = table_lamp()
	compass_resting()
	spool()
	nail_dish()
	dressing()
	bpy.context.view_layer.update()
	K.finish_tags()
	U.apply_modifiers()
	oak_wobble([o for o in bpy.data.objects if o.type == "MESH" and o.get("piece") == "TableOak"])
	bpy.context.view_layer.update()
	problems = checks()
	U.bake()
	if PREVIEWS:
		render_previews()
	stats = finish()
	for k, v in stats.items():
		flag = "" if v["tris"] <= v["budget"] else "   OVER BUDGET"
		print("PIECE %-15s tris %5d / %5d  size %s  %s%s" % (k, v["tris"], v["budget"], v["size_unity"],
			" ".join("%s=%d" % (a.split("__")[1], b) for a, b in v["objects"].items()), flag))
	print("CHAIN LINKS", links)
	print("TOTAL TRIS", sum(v["tris"] for v in stats.values()), "PROBLEMS", len(problems))
	if STATS:
		os.makedirs(os.path.dirname(os.path.abspath(STATS)), exist_ok=True)
		json.dump(stats, open(STATS, "w"), indent=1)
	os.makedirs(os.path.dirname(os.path.abspath(OUT)), exist_ok=True)
	U.export(OUT)


main()
