"""Concept 03: the workshop inside a giant hollow tree.

A tall round room: ridged bark walls narrowing upward, stairs and shelves
spiralling up the inside, a knot-hole high above that drops one shaft of
sunlight through dusty air onto the worktable and a copper cauldron. Low
camera looking up. EEVEE with volumetric fog, then a Kuwahara + bloom
compositor pass for a painted, picture-book finish.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/03_hollowtree.py -- out.png 1600 [preview]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix, noise
import lib as L

PREVIEW = "preview" in L.ARGS
WB = "wb" in L.ARGS
RR = random.Random(3)
L.reset()


# ------------------------------------------------------------------ helpers
class grab:
	"""Collects the objects created inside a with-block (to join them)."""
	def __enter__(self):
		self.before = set(bpy.data.objects)
		self.objs = []
		return self

	def __exit__(self, *a):
		self.objs = [o for o in bpy.data.objects if o not in self.before]


def join(objs, name="joined"):
	objs = [o for o in objs if o.type == "MESH"]
	if not objs:
		return None
	if len(objs) == 1:
		objs[0].name = name
		return objs[0]
	with bpy.context.temp_override(active_object=objs[0], object=objs[0], selected_objects=objs, selected_editable_objects=objs):
		bpy.ops.object.join()
	objs[0].name = name
	return objs[0]


def node_mat(name):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	return m, nt, nt.nodes.new("ShaderNodeOutputMaterial")


def ramp_set(ramp, stops):
	els = ramp.color_ramp.elements
	while len(els) > 1:
		els.remove(els[-1])
	els[0].position = stops[0][0]
	els[0].color = L.lin(stops[0][1])
	for p, c in stops[1:]:
		e = els.new(p)
		e.color = L.lin(c)


def grain_mat(name, stops, scale=(3, 3, 0.35), bump=0.5, rough=0.8, fine=(18, 18, 1.2), coords="Object"):
	"""Wood / bark: stretched noise through a colour ramp, with fibrous bump."""
	m, nt, out = node_mat(name)
	tc = nt.nodes.new("ShaderNodeTexCoord")
	mp = nt.nodes.new("ShaderNodeMapping")
	mp.inputs["Scale"].default_value = scale
	nt.links.new(tc.outputs[coords], mp.inputs["Vector"])
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 4.0
	nz.inputs["Detail"].default_value = 10.0
	nz.inputs["Distortion"].default_value = 0.5
	nt.links.new(mp.outputs[0], nz.inputs["Vector"])
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp_set(ramp, stops)
	nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"])
	mp2 = nt.nodes.new("ShaderNodeMapping")
	mp2.inputs["Scale"].default_value = fine
	nt.links.new(tc.outputs[coords], mp2.inputs["Vector"])
	nz2 = nt.nodes.new("ShaderNodeTexNoise")
	nz2.inputs["Scale"].default_value = 6.0
	nz2.inputs["Detail"].default_value = 4.0
	nt.links.new(mp2.outputs[0], nz2.inputs["Vector"])
	mx = nt.nodes.new("ShaderNodeMath")
	mx.operation = "ADD"
	nt.links.new(nz.outputs["Fac"], mx.inputs[0])
	nt.links.new(nz2.outputs["Fac"], mx.inputs[1])
	bp = nt.nodes.new("ShaderNodeBump")
	bp.inputs["Strength"].default_value = bump
	bp.inputs["Distance"].default_value = 0.05
	nt.links.new(mx.outputs[0], bp.inputs["Height"])
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Roughness"].default_value = rough
	nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
	nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	return m


def volume_mat(name, col, density=0.5, emission=0.0, noise_scale=3.0):
	m, nt, out = node_mat(name)
	v = nt.nodes.new("ShaderNodeVolumePrincipled")
	v.inputs["Color"].default_value = L.lin(col)
	tc = nt.nodes.new("ShaderNodeTexCoord")
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = noise_scale
	nz.inputs["Detail"].default_value = 3.0
	nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
	# density falls off from the centre of the object
	ln = nt.nodes.new("ShaderNodeVectorMath")
	ln.operation = "LENGTH"
	nt.links.new(tc.outputs["Object"], ln.inputs[0])
	fall = nt.nodes.new("ShaderNodeMapRange")
	fall.inputs["From Min"].default_value = 0.2
	fall.inputs["From Max"].default_value = 1.0
	fall.inputs["To Min"].default_value = 1.0
	fall.inputs["To Max"].default_value = 0.0
	nt.links.new(ln.outputs["Value"], fall.inputs["Value"])
	m1 = nt.nodes.new("ShaderNodeMath")
	m1.operation = "MULTIPLY"
	nt.links.new(nz.outputs["Fac"], m1.inputs[0])
	nt.links.new(fall.outputs["Result"], m1.inputs[1])
	m2 = nt.nodes.new("ShaderNodeMath")
	m2.operation = "MULTIPLY"
	m2.inputs[1].default_value = density
	nt.links.new(m1.outputs[0], m2.inputs[0])
	nt.links.new(m2.outputs[0], v.inputs["Density"])
	if emission > 0:
		v.inputs["Emission Color"].default_value = L.lin(col)
		nt.links.new(m2.outputs[0], v.inputs["Emission Strength"])
	nt.links.new(v.outputs[0], out.inputs["Volume"])
	return m


def frame_at(p, d):
	"""Rotation euler that turns local +X toward direction d (Z kept up)."""
	return Vector(d).to_track_quat("X", "Z").to_euler()


# ------------------------------------------------------------------ palette
M = {
	"bark": grain_mat("bark", [(0.0, "24140c"), (0.35, "4a2c18"), (0.6, "7a4a28"), (0.85, "a8703e"), (1.0, "c48a50")], scale=(2.2, 2.2, 0.22), bump=0.9, fine=(22, 22, 0.9)),
	"barkout": L.lit("3a2416", rough=0.9),
	"wood": grain_mat("wood", [(0.0, "4a2a16"), (0.5, "7c4e2c"), (1.0, "a87444")], scale=(1, 1, 12), bump=0.3, fine=(3, 3, 40)),
	"plank": grain_mat("plank", [(0.0, "5a3820"), (0.5, "8a5a32"), (1.0, "b4844e")], scale=(14, 1, 1), bump=0.25, fine=(40, 3, 3)),
	"root": grain_mat("root", [(0.0, "2a180e"), (0.5, "4e3020"), (1.0, "6e4a30")], scale=(4, 4, 4), bump=0.6),
	"earth": grain_mat("earth", [(0.0, "1e130b"), (0.5, "33221a"), (1.0, "4a3324")], scale=(3, 3, 3), bump=0.5),
	"moss": L.lit("4f6a24", rough=1.0, noise_bump=0.6, sss=0.1, name="moss"),
	"moss2": L.lit("6f8a2e", rough=1.0, noise_bump=0.6, name="moss2"),
	"fern": L.lit("4e7a2a", rough=0.7, sss=0.25, name="fern"),
	"fern2": L.lit("6e9a34", rough=0.7, sss=0.25, name="fern2"),
	"leaf": L.lit("3f6a2a", rough=0.6, sss=0.2, name="leaf"),
	"leafl": L.lit("8aab3c", rough=0.6, sss=0.3, name="leafl"),
	"stem": L.lit("4a5a22", rough=0.7, name="stem"),
	"dry": L.lit("8a7a3c", rough=0.9, name="dry"),
	"dry2": L.lit("a0683a", rough=0.9, name="dry2"),
	"copper": L.lit("c46a3a", rough=0.28, metal=1.0, name="copper"),
	"copperd": L.lit("8a4a2a", rough=0.4, metal=1.0, name="copperd"),
	"iron": L.lit("2a2420", rough=0.5, metal=0.7, name="iron"),
	"brass": L.lit("c89a4a", rough=0.3, metal=1.0, name="brass"),
	"brew": L.emit("3ee89a", 4.5, name="brew"),
	"glass": L.glass("f2e6c8", opacity=0.12, name="glass"),
	"glassg": L.glass("cfe6c0", opacity=0.18, name="glassg"),
	"cork": L.lit("a07850", rough=0.9, name="cork"),
	"paper": L.lit("efe0bc", rough=0.9, name="paper"),
	"label": L.lit("e2d2a8", rough=0.9, name="label"),
	"ember": L.emit("ff6a1a", 6.0, name="ember"),
	"fl_out": L.emit("ff8a2a", 8.0, name="fl_out"),
	"fl_in": L.emit("ffe08a", 12.0, name="fl_in"),
	"candle": L.lit("efe2c4", rough=0.5, sss=0.3, name="wax"),
	"cflame": L.emit("ffd27a", 14.0, name="cflame"),
	"stone": L.lit("5a5048", rough=0.9, noise_bump=0.4, name="stone"),
	"stone2": L.lit("7a6c5c", rough=0.9, noise_bump=0.4, name="stone2"),
	"rope": L.lit("b08a56", rough=1.0, name="rope"),
	"wicker": grain_mat("wicker", [(0.0, "6a4422"), (0.5, "a07040"), (1.0, "c8965a")], scale=(30, 30, 3), bump=0.8),
	"dust": L.emit("ffd890", 6.0, name="dust"),
	"glowshroom": L.emit("8ae8ff", 2.6, name="glowshroom"),
	"shroomcap": L.lit("b8482a", rough=0.5, name="shroomcap"),
	"shroomcap2": L.lit("d8a860", rough=0.6, name="shroomcap2"),
	"shroomstem": L.lit("e8dcc0", rough=0.7, sss=0.2, name="shroomstem"),
	"bracket": L.lit("8a5228", rough=0.7, name="bracket"),
	"bracket2": L.lit("b8803e", rough=0.7, name="bracket2"),
	"cat": L.lit("2e2a2a", rough=0.9, name="cat"),
	"catl": L.lit("4a4240", rough=0.9, name="catl"),
	"outside": L.emit("b8e06a", 4.0, name="outside"),
	"outside2": L.emit("6aa83a", 2.2, name="outside2"),
	"cloth": L.lit("8a3a2a", rough=0.95, name="cloth"),
	"sack": L.lit("b09a6e", rough=1.0, noise_bump=0.3, name="sack"),
	"flower": L.lit("e8b84a", rough=0.6, name="flower"),
	"flower2": L.lit("c8607a", rough=0.6, name="flower2"),
	"flower3": L.lit("9a8ad8", rough=0.6, name="flower3"),
	"pot": L.lit("a8583a", rough=0.8, name="pot"),
	"soil": L.lit("2a1a10", rough=1.0, name="soil"),
	"lantern": L.emit("ffb860", 8.0, name="lanternglow"),
	"steam": volume_mat("steam", "e6fff0", density=0.7),
}
BOOKS = [L.lit(c, rough=0.8, name="book") for c in ("6e2a20", "8a6a2e", "3e5a34", "4a3020", "2e3a4a", "7a4a3a", "a0763a")]
POTIONS = [L.emit(c, s, name="potion") for c, s in (("e0602a", 1.2), ("c83a5a", 1.0), ("6ad08a", 1.4), ("8a6ae0", 1.2), ("e8b03a", 1.4))]
FILLS = [L.lit(c, rough=0.8, name="fill") for c in ("6a4a2a", "8a8a3a", "a04a2a", "4a5a2a", "c8a060", "3a2a1a", "7a6a9a")]


# ------------------------------------------------------------------ the trunk
TOP = 11.4


def Rz(z):
	return 3.45 - 0.165 * z + 0.45 * math.exp(-max(z, 0.0) / 0.45)


def disp(th, z):
	c, s = math.cos(th), math.sin(th)
	big = noise.noise(Vector((c * 1.6, s * 1.6, z * 0.18)))
	groove = noise.noise(Vector((c * 7.0 + 11, s * 7.0, z * 0.32)))
	ridge = abs(math.sin(th * 21 + 1.3 * noise.noise(Vector((c * 2, s * 2, z * 0.25 + 5)))))
	return 0.28 * big + 0.11 * groove + 0.07 * ridge


def wall_pt(th, z, inset=0.0):
	r = Rz(z) + disp(th, z) - inset
	return Vector((r * math.cos(th), r * math.sin(th), z))


def wall_normal(th):
	return Vector((-math.cos(th), -math.sin(th), 0.0))


DOOR = (math.radians(32), 0.74, 0.74)   # theta, centre z, radius
HOLE = (math.radians(146), 5.7, 0.74, 0.56)


def in_hole(th, z, scale=1.0, dz=0.0, rag=True):
	tc, zc, hw, hh = HOLE
	ds = ((th - tc + math.pi) % (2 * math.pi) - math.pi) * Rz(z)
	n = 0.3 * noise.noise(Vector((math.cos(th) * 5, math.sin(th) * 5, z * 2))) if rag else 0
	if (ds / (hw * scale)) ** 2 + ((z - zc - dz) / (hh * scale)) ** 2 < 1.0 + n:
		return True
	return False


def in_door(th, z, grow=0.0):
	tc, zc, r = DOOR
	ds = ((th - tc + math.pi) % (2 * math.pi) - math.pi) * Rz(z)
	return ds * ds + (z - zc) ** 2 < (r + grow) ** 2


def shell(name, mat, nt, nz, radius_fn, inward, skip):
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	z0 = -0.4
	grid = []
	for j in range(nz + 1):
		z = z0 + (TOP - z0) * j / nz
		grid.append([bm.verts.new(radius_fn(2 * math.pi * i / nt, z)) for i in range(nt)])
	for j in range(nz):
		zc = z0 + (TOP - z0) * (j + 0.5) / nz
		for i in range(nt):
			thc = 2 * math.pi * (i + 0.5) / nt
			if skip(thc, zc):
				continue
			a, b, c, d = grid[j][i], grid[j][(i + 1) % nt], grid[j + 1][(i + 1) % nt], grid[j + 1][i]
			bm.faces.new((d, c, b, a) if inward else (a, b, c, d))
	# dome / cap
	top = grid[-1]
	cv = bm.verts.new((0, 0, TOP + 0.25))
	for i in range(nt):
		a, b = top[i], top[(i + 1) % nt]
		bm.faces.new((a, b, cv) if inward else (b, a, cv))
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, mat, smooth=True)


NT, NZ = (120, 80) if PREVIEW else (220, 150)
inner = shell("wall_in", M["bark"], NT, NZ, lambda th, z: wall_pt(th, z), True,
	lambda th, z: in_hole(th, z) or in_door(th, z))
outer = shell("wall_out", M["barkout"], 72, 40, lambda th, z: wall_pt(th, z, -0.55), False,
	lambda th, z: in_hole(th, z, 2.3, 0.9, False) or in_door(th, z, 0.15))

# knot-hole lip: a rough ring of bark round the hole, so it reads as thickness
tc, zc, hw, hh = HOLE
pts = []
for k in range(25):
	a = 2 * math.pi * k / 24
	z = zc + hh * 1.05 * math.sin(a)
	th = tc + hw * 1.08 * math.cos(a) / Rz(z)
	pts.append(wall_pt(th, z, 0.02))
L.tube(pts, 0.09, M["bark"], seg=8, name="holelip")

# floor
floor = L.cyl(4.2, 0.2, (0, 0, -0.2), M["earth"], seg=64, name="floor")
L.cyl(30, 0.1, (0, 0, -0.32), M["outside2"], seg=24, name="ground_out")

# roots running from the wall base across the floor
for k in range(16):
	th = 2 * math.pi * k / 16 + RR.uniform(-0.12, 0.12)
	n = wall_normal(th)
	p0 = wall_pt(th, 0.45 + RR.uniform(-0.1, 0.25), -0.05)
	reach = RR.uniform(0.9, 1.7)
	pts = []
	for t in range(7):
		f = t / 6
		q = p0 + n * reach * f
		q.z = p0.z * (1 - f) ** 2.2 + 0.02
		side = Vector((-n.y, n.x, 0)) * 0.18 * math.sin(f * 3 + k)
		pts.append(q + side)
	L.tube(pts, RR.uniform(0.14, 0.24), M["root"], r_end=0.025, seg=10, name="root")

# moss patches on roots and floor: clusters of small lumps
def moss_patch(c, n, size, flat_axis_rot=None, wall=False):
	for k in range(n):
		off = Vector((RR.gauss(0, size), RR.gauss(0, size), RR.gauss(0, size * 0.5)))
		if wall:
			th = flat_axis_rot
			off = Vector((-math.sin(th), math.cos(th), 0)) * RR.gauss(0, size) + Vector((0, 0, RR.gauss(0, size * 1.3)))
		r = RR.uniform(0.03, 0.08)
		o = L.sphere(r, c + off, M["moss" if RR.random() < 0.6 else "moss2"], scale=(0.45, 1, 1) if wall else (1, 1, 0.45), sub=1, name="moss")
		if wall:
			o.rotation_euler = (0, 0, th)


for k in range(22):
	th = RR.uniform(0, 2 * math.pi)
	rr = RR.uniform(1.8, 3.2)
	moss_patch(Vector((rr * math.cos(th), rr * math.sin(th), 0.0)), 14, 0.12)
for k in range(24):
	th = RR.uniform(-0.3, math.pi + 0.3)
	z = RR.uniform(0.1, 2.2) ** 1.3
	moss_patch(wall_pt(th, z, 0.0), 10, 0.09, th, wall=True)


# ------------------------------------------------------------------ door and the green outside
tcd, zcd, rd = DOOR
cpt = wall_pt(tcd, zcd, 0.0)
nin = wall_normal(tcd)
tan = Vector((-math.sin(tcd), math.cos(tcd), 0))
ring = []
for k in range(33):
	a = 2 * math.pi * k / 32
	z = zcd + (rd + 0.06) * math.sin(a)
	if z < -0.05:
		z = -0.05
	th = tcd + (rd + 0.06) * math.cos(a) / Rz(zcd)
	ring.append(wall_pt(th, z, 0.06))
L.tube(ring, 0.09, M["wood"], seg=10, name="doorframe")
# the door itself, swung open inward on its left hinge
hinge = cpt + tan * rd - Vector((0, 0, 0))
ang = math.radians(100)
u = (tan * -1)
u_open = (u * math.cos(ang) + nin * math.sin(ang)).normalized()
me = bpy.data.meshes.new("door")
bm = bmesh.new()
front, back = [], []
for k in range(32):
	a = 2 * math.pi * k / 32
	lx = rd * 0.96 * (1 + math.cos(a))   # 0 at hinge side
	lz = zcd + rd * 0.96 * math.sin(a)
	lz = max(lz, 0.02)
	p = hinge + u_open * lx + Vector((0, 0, lz))
	front.append(bm.verts.new(p))
	back.append(bm.verts.new(p + Vector((u_open.y, -u_open.x, 0)) * 0.07))
bm.faces.new(front)
bm.faces.new(list(reversed(back)))
for k in range(32):
	j = (k + 1) % 32
	bm.faces.new((front[k], front[j], back[j], back[k]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me)
bm.free()
L._obj("door", me, M["plank"])
for hz in (zcd - 0.4, zcd + 0.4):
	L.box((0.7, 0.02, 0.06), hinge + u_open * 0.35 + Vector((0, 0, hz)) + Vector((-u_open.y, u_open.x, 0)) * 0.04, M["iron"], rot=(0, 0, math.atan2(u_open.y, u_open.x)), name="strap")
# the green world beyond: bright foliage glow, hazy grass, a sapling
out_c = cpt - nin * 4.0
bd = L.box((7, 0.1, 6), out_c - nin * 2.0 + Vector((0, 0, 1.5)), M["outside"], rot=(0, 0, tcd + math.pi / 2), name="backdrop")
for k in range(14):
	p = cpt - nin * RR.uniform(1.2, 4.0) + tan * RR.uniform(-2.5, 2.5)
	p.z = 0
	L.sphere(RR.uniform(0.4, 1.1), p, M["outside2"], scale=(1, 1, RR.uniform(0.5, 1.4)), sub=2, name="bush")
area_out = L.area(cpt - nin * 1.2 + Vector((0, 0, 1.2)), cpt + nin * 2.5 + Vector((0, 0, -0.3)), size=1.4, energy=260, color="c8f090")


# ------------------------------------------------------------------ spiral stair and shelves
PITCH = 6.0
TH0 = math.radians(52)


def helix_z(th):
	return 0.18 + (th - TH0) / (2 * math.pi) * PITCH


def visible(th):
	t = th % (2 * math.pi)
	return t < math.radians(200) or t > math.radians(345)


STEP = math.radians(9)
rail = []
th = TH0
treads = []
while helix_z(th) < 10.2:
	z = helix_z(th)
	if not in_hole(th, z + 0.3, 1.6) and not in_door(th, z, 0.3):
		n = wall_normal(th)
		p = wall_pt(th, z, 0.0)
		inner_end = p + n * 0.95
		mid = p + n * 0.42
		L.box((0.95, 0.3, 0.07), (mid.x, mid.y, z), M["plank"], rot=(0, RR.uniform(-0.03, 0.03), th + RR.uniform(-0.04, 0.04)), name="tread")
		treads.append((th, z))
		if len(treads) % 3 == 0:
			L.cyl(0.025, 0.85, (inner_end.x, inner_end.y, z), M["wood"], seg=8, name="post")
		rail.append(Vector((inner_end.x, inner_end.y, z + 0.82)))
	else:
		if len(rail) > 1:
			L.tube(rail, 0.018, M["rope"], seg=6, name="rail")
		rail = []
	th += STEP
if len(rail) > 1:
	L.tube(rail, 0.018, M["rope"], seg=6, name="rail")

# shelves follow the stair, 1.75 m above it; jars, bottles and books on them
SH_OFF = 1.75
shelf_spots = []
th = TH0 + math.radians(10)
SSTEP = math.radians(6)
while helix_z(th) + SH_OFF < 10.6:
	z = helix_z(th) + SH_OFF
	if visible(th) and not in_hole(th, z, 1.5) and not in_hole(th, z + 0.5, 1.5):
		p = wall_pt(th, z, 0.0)
		n = wall_normal(th)
		mid = p + n * 0.2
		L.box((0.42, Rz(z) * SSTEP * 1.08, 0.05), (mid.x, mid.y, z), M["wood"], rot=(0, 0, th), name="shelf")
		shelf_spots.append((th, z + 0.025, p + n * 0.22))
	th += SSTEP


def shelf_item(th, z, p, kind):
	n = wall_normal(th)
	if kind == "jar":
		L.jar((p.x, p.y, z), M["glass"], RR.choice(FILLS), M["cork"], M["label"] if RR.random() < 0.6 else None, r=RR.uniform(0.07, 0.1), h=RR.uniform(0.2, 0.32))
	elif kind == "bottle":
		L.bottle((p.x, p.y, z), M["glass"], RR.choice(POTIONS), M["cork"], s=RR.uniform(0.38, 0.55))
	elif kind == "books":
		t = Vector((-n.y, n.x, 0))
		x = -0.12
		for b in range(RR.randint(3, 6)):
			h = RR.uniform(0.18, 0.3)
			w = RR.uniform(0.035, 0.07)
			q = p + t * x
			lean = 0.25 if b == 0 and RR.random() < 0.5 else 0
			L.box((0.17, w, h), (q.x, q.y, z + h / 2), RR.choice(BOOKS), rot=(lean, 0, th), name="book")
			x += w + 0.008
	elif kind == "pot":
		top = L.pot((p.x, p.y, z), M["pot"], r=0.08, h=0.12, soil_mat=M["soil"])
		L.plant(top, M["leaf"], M["stem"], RR.choice([M["flower"], M["flower2"], M["flower3"], None]), height=0.32, stems=3, leaf_len=0.09, seed=RR.randint(0, 999), spread=0.12, flower=RR.choice(["spike", "ball"]))
	elif kind == "skull":
		L.sphere(0.07, (p.x, p.y, z + 0.07), M["shroomstem"], scale=(1, 1.1, 0.9), sub=2, name="bonething")


kinds = ["jar", "jar", "bottle", "books", "books", "jar", "pot", "bottle", None]
for idx, (th, z, p) in enumerate(shelf_spots):
	k = kinds[(idx * 7 + idx // 3) % len(kinds)] if idx % 2 == 0 else None
	if k:
		shelf_item(th, z, p, k)


# ------------------------------------------------------------------ the knot-hole light
SUNDIR = (Vector((0.3, 0.97, 0.9)) - wall_pt(HOLE[0], HOLE[1])).normalized()
sun = L.sun(tuple(SUNDIR), strength=20.0, color="ffcf86", angle=1.2, loc=(0, 0, 20))
sun.data.volume_factor = 1.0
# the light itself, seen through the hole: a bright warm sky patch beyond it,
# along the camera's line of sight (kept out of the sun's path)
hp = wall_pt(HOLE[0], HOLE[1])
CAM_LOC = Vector((-0.25, -2.35, 1.1))
ray = (hp - CAM_LOC).normalized()
sky = L.cyl(1.4, 0.02, tuple(hp + ray * 3.0), L.emit("fff0c0", 10.0, name="skyhole"), seg=24, name="skyhole")
sky.rotation_euler = ray.to_track_quat("Z", "Y").to_euler()
sky.visible_shadow = False
sky.visible_diffuse = False
# a column of denser dusty air around the beam, so the shaft reads
SH_T = Vector((0.3, 0.97, 0.9))
foot = SH_T + SUNDIR * (SH_T.z / -SUNDIR.z)
shaft_len = (hp - foot).length - 0.3
vm, vnt, vout = node_mat("shaftair")
pv = vnt.nodes.new("ShaderNodeVolumePrincipled")
pv.inputs["Color"].default_value = L.lin("ffe6bc")
pv.inputs["Density"].default_value = 0.2
pv.inputs["Anisotropy"].default_value = 0.45
vnt.links.new(pv.outputs[0], vout.inputs["Volume"])
shaft = L.cyl(0.85, shaft_len, tuple(foot), vm, seg=24, name="shaftair")
shaft.rotation_euler = (-SUNDIR).to_track_quat("Z", "Y").to_euler()
shaft.visible_shadow = False
# dust motes inside the beam
with grab() as g:
	a = hp + SUNDIR * 0.5
	b = Vector((0.3, 0.97, 0.9))
	for k in range(260 if not PREVIEW else 80):
		t = RR.random()
		c = a.lerp(b, t)
		off = Vector((RR.gauss(0, 0.28), RR.gauss(0, 0.28), RR.gauss(0, 0.2)))
		L.sphere(RR.uniform(0.006, 0.014), c + off, M["dust"], sub=1, name="mote")
	# a few drifting outside the beam, catching lantern light
	for k in range(60 if not PREVIEW else 20):
		th = RR.uniform(0, math.pi)
		p = Vector((math.cos(th) * RR.uniform(0.3, 2.0), math.sin(th) * RR.uniform(0.3, 2.0), RR.uniform(1.0, 7.0)))
		L.sphere(RR.uniform(0.005, 0.01), p, M["dust"], sub=1, name="mote")
join(g.objs, "dust")


# ------------------------------------------------------------------ worktable
TBL = Vector((0.95, 0.85, 0.0))
TROT = math.radians(-12)
TH_ = 0.78


def T(lx, ly, lz=0.0):
	c, s = math.cos(TROT), math.sin(TROT)
	return Vector((TBL.x + lx * c - ly * s, TBL.y + lx * s + ly * c, TH_ + lz))


L.box((2.0, 0.9, 0.09), T(0, 0, -0.045), M["plank"], rot=(0, 0, TROT), round_=0.01, name="tabletop")
for lx in (-0.88, 0.88):
	for ly in (-0.36, 0.36):
		p = T(lx, ly, 0)
		L.box((0.09, 0.09, TH_ - 0.09), (p.x, p.y, (TH_ - 0.09) / 2), M["wood"], rot=(0, 0, TROT), name="leg")
p = T(0, 0, 0)
L.box((1.8, 0.06, 0.06), (p.x, p.y, 0.22), M["wood"], rot=(0, 0, TROT), name="stretcher")

# the open herbal on a slanted reading stand, tipped toward the viewer and the light
RX = 0.55
nrm = (0.0, -math.sin(RX), math.cos(RX))
sc0 = (-0.5, 0.0, 0.16)
L.box((0.12, 0.3, 0.2), T(sc0[0], 0.1, 0.1), M["wood"], rot=(0, 0, TROT), name="standblock")
L.box((0.62, 0.42, 0.03), T(sc0[0], sc0[1], sc0[2]), M["wood"], rot=(RX, 0, TROT), name="stand")
L.box((0.6, 0.04, 0.05), T(sc0[0], sc0[1] - 0.2, sc0[2] - 0.12), M["wood"], rot=(0, 0, TROT), name="standlip")
for side in (-1, 1):
	q = T(sc0[0] + side * 0.145, sc0[1] + nrm[1] * 0.035, sc0[2] + nrm[2] * 0.035 + 0.006)
	L.box((0.28, 0.38, 0.025), q, M["paper"], rot=(RX, side * -0.1, TROT), name="page")
q = T(sc0[0], sc0[1] + nrm[1] * 0.02, sc0[2] + nrm[2] * 0.02)
L.box((0.64, 0.42, 0.015), q, BOOKS[0], rot=(RX, 0, TROT), name="bookcover")
# a pressed leaf on the page
L.leaf(0.14, 0.05, T(sc0[0] + 0.12, sc0[1] + nrm[1] * 0.05, sc0[2] + nrm[2] * 0.05 + 0.01), (RX, 0, TROT + 0.6), M["leafl"], curl=0.02, name="pressed")
# mortar and pestle
mp_ = T(-0.05, 0.22)
L.lathe([(0, 0), (0.1, 0), (0.12, 0.05), (0.12, 0.12), (0.1, 0.13), (0.08, 0.05), (0, 0.05)], mp_, M["stone2"], seg=32, name="mortar")
L.tube([mp_ + Vector((0, 0, 0.06)), mp_ + Vector((0.08, 0.05, 0.24))], 0.022, M["stone2"], r_end=0.016, name="pestle")
# chopping board with chopped herbs and a knife
cb = T(0.3, -0.12)
L.box((0.42, 0.26, 0.03), cb + Vector((0, 0, 0.015)), M["wood"], rot=(0, 0, TROT + 0.2), round_=0.008, name="board")
for k in range(28):
	L.sphere(0.012, cb + Vector((RR.uniform(-0.12, 0.08), RR.uniform(-0.07, 0.07), 0.035)), M["leaf"] if k % 3 else M["leafl"], scale=(1.4, 1, 0.4), sub=1, name="chop")
L.box((0.22, 0.03, 0.006), cb + Vector((0.1, 0.06, 0.035)), M["iron"], rot=(0, 0, TROT + 0.5), name="blade")
L.box((0.1, 0.022, 0.02), cb + Vector((0.24, 0.12, 0.04)), M["wood"], rot=(0, 0, TROT + 0.5), name="handle")
# scales
sc = T(0.62, 0.25)
L.cyl(0.08, 0.03, sc, M["brass"], seg=24, name="scalebase")
L.cyl(0.012, 0.32, sc, M["brass"], seg=10, name="scalepost")
L.box((0.36, 0.015, 0.015), sc + Vector((0, 0, 0.32)), M["brass"], rot=(0, 0.08, TROT), name="beam")
for side in (-1, 1):
	e = sc + Vector((side * 0.17 * math.cos(TROT), side * 0.17 * math.sin(TROT), 0.32 - side * 0.014))
	for a in range(3):
		ang = a * 2.1
		L.tube([e, e + Vector((0.05 * math.cos(ang), 0.05 * math.sin(ang), -0.16))], 0.002, M["brass"], seg=4, name="chain")
	L.lathe([(0, 0), (0.06, 0.0), (0.065, 0.02), (0, 0.01)], e + Vector((0, 0, -0.17)), M["brass"], seg=24, name="pan")
# bottles and jars
for k, (lx, ly) in enumerate([(0.85, -0.25), (0.75, -0.3), (0.92, 0.05), (0.1, 0.32), (-0.9, 0.3)]):
	L.bottle(T(lx, ly), M["glass"], POTIONS[k % len(POTIONS)], M["cork"], s=RR.uniform(0.4, 0.6))
for lx, ly in [(-0.3, 0.33), (0.45, 0.35)]:
	L.jar(T(lx, ly), M["glass"], RR.choice(FILLS), M["cork"], M["label"], r=0.09, h=0.26)
# candle
L.candle(T(-0.85, -0.25), M["candle"], M["cflame"], h=0.18, r=0.035)
L.point(T(-0.85, -0.25, 0.28), energy=8, color="ffb060", radius=0.05)
# potted herb at the end of the table
top = L.pot(T(0.86, 0.3), M["pot"], r=0.11, h=0.16, soil_mat=M["soil"])
L.plant(top, M["leaf"], M["stem"], M["flower3"], height=0.5, stems=5, leaf_len=0.12, seed=4, spread=0.2)
# fresh-cut sprigs lying on the table
for k in range(5):
	a = T(0.1 + k * 0.04, -0.32, 0.01)
	b = a + Vector((0.28, 0.06 * (k - 2), 0.0))
	L.tube([a, b], 0.006, M["stem"], seg=5, name="sprig")
	for f in range(4):
		L.leaf(0.06, 0.02, a.lerp(b, 0.25 + f * 0.2) + Vector((0, 0, 0.01)), (0, 0, TROT + 0.7 + f), M["leaf"], name="sprigleaf")


# ------------------------------------------------------------------ cauldron on its fire
CP = Vector((-0.7, 1.25, 0.0))
for k in range(11):
	a = 2 * math.pi * k / 11
	L.sphere(RR.uniform(0.11, 0.15), CP + Vector((0.62 * math.cos(a), 0.62 * math.sin(a), 0.06)), M["stone" if k % 2 else "stone2"], scale=(1.2, 1, 0.7), sub=2, name="firestone")
for k in range(9):
	a = RR.uniform(0, 2 * math.pi)
	L.sphere(RR.uniform(0.05, 0.09), CP + Vector((0.25 * math.cos(a), 0.25 * math.sin(a), 0.03)), M["ember"], scale=(1.3, 1, 0.5), sub=1, name="ember")
for k in range(4):
	a = 2 * math.pi * k / 4 + 0.3
	L.tube([CP + Vector((0.35 * math.cos(a), 0.35 * math.sin(a), 0.05)), CP + Vector((-0.2 * math.cos(a), -0.2 * math.sin(a), 0.12))], 0.04, M["root"], seg=8, name="log")
for k in range(3):
	L.flame(CP + Vector((RR.uniform(-0.12, 0.12), RR.uniform(-0.12, 0.12), 0.06)), M["fl_out"], M["fl_in"], s=RR.uniform(0.5, 0.75), seed=k)
L.point(CP + Vector((0, -0.2, 0.35)), energy=120, color="ff8a3a", radius=0.25).name = "firelight"
# iron trivet ring holding the pot low over the fire, so the brew shows
TRZ = 0.2
L.lathe([(0.4, TRZ - 0.02), (0.44, TRZ - 0.02), (0.44, TRZ + 0.02), (0.4, TRZ + 0.02)], (CP.x, CP.y, 0), M["iron"], seg=32, name="trivet")
for k in range(3):
	a_ = 2 * math.pi * k / 3 + 0.5
	L.tube([CP + Vector((0.42 * math.cos(a_), 0.42 * math.sin(a_), TRZ)), CP + Vector((0.5 * math.cos(a_), 0.5 * math.sin(a_), 0.0))], 0.025, M["iron"], seg=6, name="trivetleg")
brew_c = L.cauldron((CP.x, CP.y, TRZ - 0.05), M["copper"], M["brew"], s=0.72, legs=False)
# a copper band and handles
L.lathe([(0.48, 0), (0.48, 0.035), (0, 0.035), (0, 0)], (CP.x, CP.y, TRZ - 0.05 + 0.5 * 0.72), M["copperd"], seg=48, name="band")
L.cyl(0.535 * 0.72, 0.012, (CP.x, CP.y, brew_c[2] + 0.06), M["brew"], seg=48, name="brewtop")
L.point(Vector(brew_c) + Vector((0, 0, 0.25)), energy=25, color="7af0b8", radius=0.3)
# bubbles on the brew
for k in range(9):
	a = RR.uniform(0, 2 * math.pi)
	r = RR.uniform(0, 0.3)
	L.sphere(RR.uniform(0.02, 0.05), Vector(brew_c) + Vector((r * math.cos(a), r * math.sin(a), 0.0)), L.emit("c8ffe0", 3.0, name="bubble"), scale=(1, 1, 0.6), sub=2, name="bubble")
# steam rising out of the pot, caught in the shaft
st = L.sphere(0.7, Vector(brew_c) + Vector((0.1, 0, 0.75)), M["steam"], scale=(0.7, 0.7, 1.3), sub=2, name="steam")
st.visible_shadow = False
# ladle hanging on the rim
L.tube([Vector(brew_c) + Vector((0.3, -0.25, -0.1)), Vector(brew_c) + Vector((0.55, -0.45, 0.45))], 0.015, M["wood"], seg=6, name="ladle")


# ------------------------------------------------------------------ plants on the walls and floor
def fern(base, n, size, seed, mat):
	rr = random.Random(seed)
	NP = 16
	with grab() as g:
		for f in range(rr.randint(7, 10)):
			yaw = rr.uniform(-1.1, 1.1)
			d = Vector((n.x * math.cos(yaw) - n.y * math.sin(yaw), n.x * math.sin(yaw) + n.y * math.cos(yaw), 0))
			up = rr.uniform(0.3, 1.0)
			Lf = size * rr.uniform(0.7, 1.0)
			pts = []
			for t in range(NP + 1):
				u = t / NP
				pts.append(base + d * Lf * u + Vector((0, 0, Lf * (up * u - (0.4 + up * 0.6) * u * u))))
			L.tube(pts, 0.012 * size, M["stem"], r_end=0.004, seg=5, name="rachis")
			side = Vector((-d.y, d.x, 0))
			for t in range(1, NP + 1):
				u = t / NP
				ln = Lf * 0.14 * math.sin(math.pi * (0.12 + 0.88 * u)) + 0.012
				tang = (pts[min(t + 1, NP)] - pts[t - 1]).normalized()
				for sgn in (-1, 1):
					dd = (side * sgn + tang * 0.5).normalized()
					L.leaf(ln, ln * 0.3, pts[t], frame_at(pts[t], dd), mat, curl=0.12, name="pinna")
	return join(g.objs, "fern")


for k, (thd, z, sz) in enumerate([(12, 2.6, 0.7), (60, 3.1, 0.6), (100, 4.2, 0.55), (165, 3.4, 0.7), (128, 6.2, 0.45), (178, 0.9, 0.9), (2, 0.5, 0.9), (35, 5.2, 0.45), (75, 1.6, 0.5), (150, 1.2, 0.6)]):
	th = math.radians(thd)
	fern(wall_pt(th, z, 0.05), wall_normal(th), sz * 1.45, k, M["fern" if k % 2 else "fern2"])

# bracket fungi stacked on the wall
for k, (thd, z) in enumerate([(70, 2.2), (95, 2.7), (155, 4.4), (20, 3.6), (125, 3.2), (60, 5.8)]):
	th = math.radians(thd)
	for j in range(3):
		p = wall_pt(th + j * 0.06, z + j * 0.13, -0.05)
		o = L.sphere(0.15 - j * 0.03, p, M["bracket" if j % 2 else "bracket2"], scale=(1, 1, 0.25), sub=2, name="bracket")


def mushroom(p, h, r, cap, stem, tilt=(0, 0)):
	L.lathe([(0, 0), (r * 0.35, 0), (r * 0.25, h * 0.6), (r * 0.22, h), (0, h)], p, stem, seg=12, rot=(tilt[0], tilt[1], 0), name="mstem")
	q = Vector(p) + Vector((math.sin(tilt[1]) * h, -math.sin(tilt[0]) * h, h * math.cos(tilt[0]) * math.cos(tilt[1])))
	L.lathe([(0, -0.01), (r, 0.0), (r * 0.9, r * 0.35), (r * 0.5, r * 0.6), (0, r * 0.66)], q, cap, seg=20, rot=(tilt[0], tilt[1], 0), name="mcap")


for k in range(14):
	th = math.radians(RR.uniform(-10, 190))
	rr = Rz(0) - RR.uniform(0.4, 1.0)
	p = Vector((rr * math.cos(th), rr * math.sin(th), 0.0))
	glow = k % 3 == 0
	for j in range(RR.randint(2, 4)):
		q = p + Vector((RR.uniform(-0.15, 0.15), RR.uniform(-0.15, 0.15), 0))
		mushroom(q, RR.uniform(0.08, 0.2), RR.uniform(0.04, 0.09), M["glowshroom"] if glow else RR.choice([M["shroomcap"], M["shroomcap2"]]), M["shroomstem"], (RR.uniform(-0.2, 0.2), RR.uniform(-0.2, 0.2)))


def vine(top, length, seed):
	rr = random.Random(seed)
	with grab() as g:
		pts = []
		n = int(length / 0.08)
		for k in range(n):
			pts.append(top + Vector((0.04 * math.sin(k * 0.4 + seed), 0.04 * math.cos(k * 0.3 + seed), -k * 0.08)))
		L.tube(pts, 0.006, M["stem"], seg=5, name="vinestem")
		for k in range(1, n):
			yaw = rr.uniform(0, 2 * math.pi)
			L.leaf(rr.uniform(0.06, 0.1), 0.035, pts[k], (rr.uniform(-0.3, 0.3), 0.7, yaw), M["leaf"] if k % 3 else M["leafl"], curl=0.2, name="vleaf")
	return join(g.objs, "vine")


for idx in range(4, len(shelf_spots), 9):
	th, z, p = shelf_spots[idx]
	n = wall_normal(th)
	vine(p + n * 0.15 + Vector((0, 0, -0.02)), RR.uniform(0.8, 2.0), idx)


def herb_bundle(top, seed, mat):
	rr = random.Random(seed)
	with grab() as g:
		L.tube([top, top + Vector((0, 0, -0.2))], 0.005, M["rope"], seg=4, name="string")
		b = top + Vector((0, 0, -0.2))
		for k in range(9):
			d = Vector((rr.uniform(-0.12, 0.12), rr.uniform(-0.12, 0.12), -rr.uniform(0.3, 0.45)))
			L.tube([b, b + d * 0.5, b + d], 0.006, M["dry"], seg=4, name="dstem")
			for f in range(4):
				L.leaf(0.06, 0.02, b + d * (0.35 + 0.18 * f), (0, 1.0, rr.uniform(0, 6.28)), mat, name="dleaf")
		L.cyl(0.025, 0.04, b + Vector((0, 0, -0.03)), M["rope"], seg=8, name="tie")
	return join(g.objs, "bundle")


# ------------------------------------------------------------------ rope, pulley and basket
pa = wall_pt(math.radians(215), 6.8, -0.1)
pb = wall_pt(math.radians(35), 6.8, -0.1)
beam = L.tube([pa, pa.lerp(pb, 0.5) + Vector((0, 0, 0.08)), pb], 0.09, M["root"], seg=10, name="beam")
for k, f in enumerate((0.2, 0.3, 0.68, 0.78, 0.86)):
	herb_bundle(pa.lerp(pb, f) + Vector((0, 0, 0.0)), k, M["dry" if k % 2 else "dry2"])
pul = pa.lerp(pb, 0.58)
L.cyl(0.1, 0.04, pul + Vector((0, 0.02, -0.25)), M["wood"], seg=20, rot=(math.pi / 2, 0, math.radians(35)), name="pulley")
L.tube([pul, pul + Vector((0, 0, -0.18))], 0.015, M["iron"], seg=6, name="hook")
bk = Vector((pul.x - 0.08, pul.y, 3.35))
L.tube([pul + Vector((-0.09, 0, -0.25)), bk + Vector((0, 0, 0.45))], 0.012, M["rope"], seg=6, name="rope1")
for a in range(3):
	ang = a * 2.1
	L.tube([bk + Vector((0, 0, 0.45)), bk + Vector((0.2 * math.cos(ang), 0.2 * math.sin(ang), 0.12))], 0.008, M["rope"], seg=5, name="sling")
L.lathe([(0, 0), (0.15, 0), (0.22, 0.05), (0.24, 0.16), (0.22, 0.16), (0.2, 0.06), (0, 0.04)], bk - Vector((0, 0, 0.05)), M["wicker"], seg=24, name="basket")
for k in range(6):
	d = Vector((RR.uniform(-0.12, 0.12), RR.uniform(-0.12, 0.12), RR.uniform(0.1, 0.25)))
	L.tube([bk, bk + d], 0.006, M["stem"], seg=4, name="bstem")
	L.sphere(0.03, bk + d, RR.choice([M["flower"], M["flower2"], M["flower3"]]), sub=1, name="bflower")
# the other rope end runs down to a cleat by the stair
cleat = wall_pt(math.radians(118), 2.3, 0.05)
L.tube([pul + Vector((0.09, 0, -0.25)), cleat], 0.012, M["rope"], seg=6, name="rope2")
L.box((0.05, 0.16, 0.04), cleat, M["wood"], rot=(0, 0, math.radians(118)), name="cleat")


# ------------------------------------------------------------------ lanterns along the stair
for thd, z in ((105, 2.05), (170, 3.1), (60, 1.6), (84, 3.3), (22, 2.4), (132, 4.6)):
	th = math.radians(thd)
	p = wall_pt(th, z, 0.35)
	L.box((0.13, 0.13, 0.02), p + Vector((0, 0, 0.11)), M["iron"], name="lanterntop")
	L.box((0.13, 0.13, 0.02), p + Vector((0, 0, -0.11)), M["iron"], name="lanternbase")
	L.box((0.1, 0.1, 0.2), p, M["glass"], name="lanternglass")
	L.sphere(0.03, p + Vector((0, 0, -0.03)), M["lantern"], scale=(1, 1, 1.5), sub=2, name="lflame")
	L.tube([p + Vector((0, 0, 0.12)), p + Vector((0, 0, 0.2)), wall_pt(th, z + 0.25, 0.0)], 0.008, M["iron"], seg=5, name="lhook")
	L.point(p, energy=26, color="ffa850", radius=0.06)


# ------------------------------------------------------------------ floor dressing
# potted herbs in the right foreground
for k, (x, y, r, h, s) in enumerate([(2.15, -0.35, 0.2, 0.3, 0.9), (2.45, 0.1, 0.16, 0.24, 0.7), (1.85, -0.75, 0.14, 0.2, 0.55)]):
	top = L.pot((x, y, 0), M["pot"], r=r, h=h, soil_mat=M["soil"])
	L.plant(top, M["leaf" if k % 2 else "leafl"], M["stem"], [M["flower"], M["flower2"], None][k], height=s, stems=6, leaf_len=0.16 * s / 0.7, seed=10 + k, spread=0.35)
# sacks and a crate by the table
L.sphere(0.32, (1.9, 1.45, 0.3), M["sack"], scale=(1, 0.85, 1.05), sub=3, name="sack")
L.cyl(0.08, 0.1, (1.9, 1.45, 0.6), M["rope"], seg=10, name="sacktie")
L.sphere(0.26, (2.2, 1.05, 0.24), M["sack"], scale=(1, 0.9, 0.95), sub=3, name="sack")
L.box((0.5, 0.5, 0.42), (-1.8, 2.15, 0.21), M["plank"], rot=(0, 0, 0.5), name="crate")
for k in range(5):
	L.sphere(0.07, Vector((-1.8, 2.15, 0.45)) + Vector((RR.uniform(-0.15, 0.15), RR.uniform(-0.15, 0.15), 0)), M["dry2"], sub=2, name="root_veg")
# firewood stack
for k in range(7):
	row = k // 3
	L.cyl(0.07, 0.6, (-1.65 + (k % 3) * 0.15 + row * 0.07, 0.55, 0.07 + row * 0.13), M["root"], seg=10, rot=(math.pi / 2, 0, 0.9), name="firewood")
# broom leaning on the wall
bp = wall_pt(math.radians(8), 0.0, 0.1)
L.tube([bp + Vector((0, 0, 0.05)), bp + Vector((-0.15, -0.05, 1.6))], 0.022, M["wood"], seg=8, name="broom")
L.lathe([(0, 0), (0.14, 0), (0.05, 0.4), (0, 0.42)], bp + Vector((0.01, 0, 0.0)), M["dry"], seg=16, name="bristles")
# watering can
L.lathe([(0, 0), (0.12, 0), (0.12, 0.2), (0.1, 0.22), (0, 0.22)], (1.5, -0.6, 0), M["copperd"], seg=20, name="can")
L.tube([(1.6, -0.6, 0.05), (1.82, -0.62, 0.3)], 0.02, M["copperd"], r_end=0.012, seg=6, name="spout")

# the cat, asleep on a stair tread in the lamplight
cat_t = [t for t in treads if math.radians(118) < t[0] < math.radians(130)]
if cat_t:
	th, z = cat_t[0]
	p = wall_pt(th, z, 0.48)
	p.z = z + 0.035
	L.sphere(0.16, p + Vector((0, 0, 0.09)), M["cat"], scale=(1.2, 0.85, 0.65), sub=3, name="catbody")
	hd = p + Vector((0.13 * math.cos(th + 1.57), 0.13 * math.sin(th + 1.57), 0.1))
	L.sphere(0.075, hd, M["cat"], scale=(1, 1, 0.85), sub=3, name="cathead")
	for sgn in (-1, 1):
		e = hd + Vector((0.04 * sgn * math.cos(th), 0.04 * sgn * math.sin(th), 0.055))
		L.cyl(0.025, 0.05, e, M["cat"], seg=6, r2=0.0, name="ear")
	tail = [p + Vector((0.14 * math.cos(th - 1.3 + a * 0.5), 0.14 * math.sin(th - 1.3 + a * 0.5), 0.03)) for a in range(6)]
	L.tube(tail, 0.03, M["cat"], r_end=0.02, seg=8, name="tail")


# ------------------------------------------------------------------ camera, light, render
# soft warm fill from behind the camera, so the far wall's shelves read
L.area((0.0, -2.6, 1.6), (0.3, 2.5, 2.6), size=2.5, energy=60, color="ffb070")
cam = L.camera((-0.25, -2.35, 1.1), (0.05, 1.6, 2.4), lens=15)
L.world("3a2214", strength=0.2)
if not (WB or "novol" in L.ARGS):
	# haze fills the room only (a world volume would swallow the sun in Cycles)
	hm, hnt, hout = node_mat("roomair")
	hv = hnt.nodes.new("ShaderNodeVolumePrincipled")
	hv.inputs["Color"].default_value = L.lin("f0d0a0")
	hv.inputs["Density"].default_value = 0.022
	hv.inputs["Anisotropy"].default_value = 0.3
	hnt.links.new(hv.outputs[0], hout.inputs["Volume"])
	air = L.cyl(3.3, 10.5, (0, 0, 0.0), hm, seg=32, r2=1.6, name="roomair")
	air.visible_shadow = False

CYC = "cycles" in L.ARGS
if WB:
	L.engine_workbench()
elif CYC:
	L.engine_cycles(samples=24 if PREVIEW else 56, transform="AgX", look_="AgX - Medium High Contrast", exposure=0.45)
	c = bpy.context.scene.cycles
	c.use_adaptive_sampling = True
	c.max_bounces = 4
	c.diffuse_bounces = 2
	c.glossy_bounces = 2
	c.transmission_bounces = 4
	c.volume_bounces = 0
	c.transparent_max_bounces = 12
	c.volume_step_rate = 4.0
	c.threads_mode = "FIXED"
	c.threads = 4
	bpy.context.scene.render.threads_mode = "FIXED"
	bpy.context.scene.render.threads = 4
else:
	L.engine_eevee(samples=24 if PREVIEW else 96, transform="AgX", look_="AgX - Medium High Contrast", exposure=0.2)
	e = bpy.context.scene.eevee
	e.volumetric_start = 0.1
	e.volumetric_end = 16.0
	e.volumetric_tile_size = "8" if PREVIEW else "2"
	e.volumetric_samples = 64 if PREVIEW else 128
	e.use_volumetric_shadows = True
	e.volumetric_shadow_samples = 16
	try:
		e.use_raytracing = "nort" not in L.ARGS
		e.ray_tracing_options.trace_max_roughness = 0.5
		e.fast_gi_method = "GLOBAL_ILLUMINATION"
	except Exception as ex:
		print("raytrace opts", ex)

if not WB and "nopost" not in L.ARGS:
	if True:  # painted finish: Kuwahara smoothing and a soft bloom
		s = bpy.context.scene
		s.use_nodes = True
		nt = s.node_tree
		for n in list(nt.nodes):
			nt.nodes.remove(n)
		rl = nt.nodes.new("CompositorNodeRLayers")
		kw = nt.nodes.new("CompositorNodeKuwahara")
		kw.variation = "ANISOTROPIC"
		try:
			kw.inputs["Size"].default_value = 4 if L.WIDTH < 1000 else 6
		except Exception:
			kw.size = 4 if L.WIDTH < 1000 else 7
		gl = nt.nodes.new("CompositorNodeGlare")
		gl.glare_type = "BLOOM"
		try:
			gl.inputs["Threshold"].default_value = 0.8
			gl.inputs["Strength"].default_value = 0.45
			gl.inputs["Size"].default_value = 0.6
		except Exception:
			gl.threshold = 0.8
			gl.mix = -0.55
			gl.size = 8
		comp = nt.nodes.new("CompositorNodeComposite")
		nt.links.new(rl.outputs["Image"], kw.inputs["Image"])
		nt.links.new(kw.outputs["Image"], gl.inputs["Image"])
		nt.links.new(gl.outputs["Image"], comp.inputs["Image"])

if "raycheck" in L.ARGS:
	dg = bpy.context.evaluated_depsgraph_get()
	for tgt in [Vector((0.15, 1.0, 0.92)), Vector((0.5, 0.9, 0.92)), Vector((-0.3, 1.1, 1.2))]:
		o = tgt + Vector((0, 0, 0.01))
		hits = []
		for _ in range(6):
			ok, loc, nrm, idx, ob, mtx = bpy.context.scene.ray_cast(dg, o, -SUNDIR)
			if not ok:
				break
			hits.append((ob.name, round((loc - tgt).length, 2)))
			o = loc - SUNDIR * 0.002
		print("RAY", tuple(round(x, 2) for x in tgt), hits)
	sys.exit(0)

# only the sun and the fire cast shadows; the small lamps just glow (cheap)
for o in bpy.data.objects:
	if o.type == "LIGHT" and o.data.type in ("POINT", "AREA") and o.name != "firelight":
		o.data.use_shadow = False
if not WB and not CYC:
	bpy.context.scene.eevee.shadow_resolution_scale = 0.5 if PREVIEW else 1.0

L.render()
