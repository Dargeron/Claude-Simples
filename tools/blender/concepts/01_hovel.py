"""Concept 01: creepy swamp hovel.

Inside a crooked hut on stilts: warped plank walls, a sagging ceiling, roots
pushing through the boards, a cracked round window with a sick green moon.
Lit by one candle (on a skull) and the poison-green glow of the cauldron,
with cold green-blue fog in the air. Cycles, physically lit.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/01_hovel.py -- out.png 1600 [samples]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import lib as L

SAMPLES = int(L.ARGS[2]) if len(L.ARGS) > 2 else 96
PREVIEW = os.environ.get("HOVEL_WB") == "1"
L.reset()
rnd = random.Random(11)
V = Vector

# ------------------------------------------------------------------ helpers
def rbeam_bm(bm, pts, w, h, up=(0, 0, 1)):
	"""Rectangular-section beam along a polyline, into bm."""
	pts = [V(p) for p in pts]
	n = len(pts)
	up = V(up)
	rings = []
	for k, p in enumerate(pts):
		t = (pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized()
		side = t.cross(up)
		if side.length < 1e-4:
			side = t.cross(V((1, 0, 0)))
		side.normalize()
		u = side.cross(t).normalized()
		rings.append([bm.verts.new(p + side * sx * w / 2 + u * sy * h / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
	for a, b in zip(rings, rings[1:]):
		for i in range(4):
			j = (i + 1) % 4
			bm.faces.new((a[i], a[j], b[j], b[i]))
	bm.faces.new(list(reversed(rings[0])))
	bm.faces.new(rings[-1])


def mesh_from(bm, mat, name):
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	me = bpy.data.meshes.new(name)
	bm.to_mesh(me)
	bm.free()
	o = bpy.data.objects.new(name, me)
	o.data.materials.append(mat)
	bpy.context.collection.objects.link(o)
	return o


def rbeam(pts, w, h, mat, up=(0, 0, 1), name="beam"):
	bm = bmesh.new()
	rbeam_bm(bm, pts, w, h, up)
	return mesh_from(bm, mat, name)


def wobbly(a, b, n=6, jit=0.012, bow=0.0, bow_dir=(0, 0, -1)):
	a, b = V(a), V(b)
	out = []
	for i in range(n + 1):
		t = i / n
		j = V((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1))) * jit * math.sin(math.pi * t)
		out.append(a.lerp(b, t) + j + V(bow_dir) * bow * math.sin(math.pi * t))
	return out


def warp(v):
	"""The whole hut leans and sags."""
	x, y, z = v
	return V((x + 0.075 * z + 0.025 * math.sin(2.1 * y + 0.3 * z),
			y - 0.035 * z * (x / 2.8),
			z + 0.03 * x - 0.02 * y + 0.03 * math.sin(1.3 * x + 0.9 * y)))


def floor_z(x, y):
	return warp((x, y, 0.0)).z


def warp_obj(o):
	mw = o.matrix_basis.copy()
	for v in o.data.vertices:
		v.co = warp(mw @ v.co)
	o.location = (0, 0, 0)
	o.rotation_euler = (0, 0, 0)
	o.scale = (1, 1, 1)


def group(objs, loc, rot=(0, 0, 0), scale=1.0):
	e = bpy.data.objects.new("grp", None)
	bpy.context.collection.objects.link(e)
	for o in objs:
		o.parent = e
	e.location = loc
	e.rotation_euler = rot
	e.scale = (scale, scale, scale)
	return e


class Track:
	"""Collect every object created inside a with-block."""
	def __enter__(self):
		self.before = set(bpy.data.objects)
		return self

	def __exit__(self, *a):
		self.objs = [o for o in bpy.data.objects if o not in self.before]


def vol_mat(density, col, aniso=0.0, noise=0.0, emission=0.0, ecol="ffffff", name="vol"):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	v = nt.nodes.new("ShaderNodeVolumePrincipled")
	v.inputs["Color"].default_value = L.lin(col)
	v.inputs["Density"].default_value = density
	v.inputs["Anisotropy"].default_value = aniso
	if emission > 0:
		v.inputs["Emission Strength"].default_value = emission
		v.inputs["Emission Color"].default_value = L.lin(ecol)
	if noise > 0:
		nz = nt.nodes.new("ShaderNodeTexNoise")
		nz.inputs["Scale"].default_value = 0.9
		nz.inputs["Detail"].default_value = 3.0
		mr = nt.nodes.new("ShaderNodeMapRange")
		mr.inputs["From Min"].default_value = 0.35
		mr.inputs["From Max"].default_value = 0.7
		mr.inputs["To Min"].default_value = density * (1 - noise)
		mr.inputs["To Max"].default_value = density * (1 + noise)
		nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
		nt.links.new(mr.outputs["Result"], v.inputs["Density"])
	nt.links.new(v.outputs[0], out.inputs["Volume"])
	return m


def plume_mat():
	"""Poison vapour: noisy density that fades out to the sphere's edge."""
	m = bpy.data.materials.new("plume")
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	tc = nt.nodes.new("ShaderNodeTexCoord")
	gr = nt.nodes.new("ShaderNodeTexGradient")
	gr.gradient_type = "SPHERICAL"
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 2.5
	nz.inputs["Detail"].default_value = 4.0
	mul = nt.nodes.new("ShaderNodeMath")
	mul.operation = "MULTIPLY"
	pw = nt.nodes.new("ShaderNodeMath")
	pw.operation = "POWER"
	pw.inputs[1].default_value = 3.0
	sc = nt.nodes.new("ShaderNodeMath")
	sc.operation = "MULTIPLY"
	sc.inputs[1].default_value = 2.4
	v = nt.nodes.new("ShaderNodeVolumePrincipled")
	v.inputs["Color"].default_value = L.lin("8aff70")
	v.inputs["Emission Strength"].default_value = 0.0
	nt.links.new(tc.outputs["Object"], gr.inputs["Vector"])
	nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
	nt.links.new(gr.outputs["Fac"], pw.inputs[0])
	nt.links.new(pw.outputs[0], mul.inputs[0])
	nt.links.new(nz.outputs["Fac"], mul.inputs[1])
	nt.links.new(mul.outputs[0], sc.inputs[0])
	nt.links.new(sc.outputs[0], v.inputs["Density"])
	nt.links.new(v.outputs[0], out.inputs["Volume"])
	return m


def gradient_emit(col_lo, col_hi, strength, z0, z1, name="sky"):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	tc = nt.nodes.new("ShaderNodeTexCoord")
	sep = nt.nodes.new("ShaderNodeSeparateXYZ")
	mr = nt.nodes.new("ShaderNodeMapRange")
	mr.inputs["From Min"].default_value = z0
	mr.inputs["From Max"].default_value = z1
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.elements[0].color = L.lin(col_lo)
	ramp.color_ramp.elements[1].color = L.lin(col_hi)
	e = nt.nodes.new("ShaderNodeEmission")
	e.inputs["Strength"].default_value = strength
	nt.links.new(tc.outputs["Object"], sep.inputs[0])
	nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
	nt.links.new(mr.outputs["Result"], ramp.inputs["Fac"])
	nt.links.new(ramp.outputs["Color"], e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


# ------------------------------------------------------------------ materials
woods = [L.lit(c, rough=0.85, noise_bump=0.35, name="wood") for c in ("2c281b", "252a1c", "342c20", "2a2318", "30301f")]
beam_m = L.lit("221d14", rough=0.9, noise_bump=0.4, name="beam")
moss = L.lit("2c3a1c", rough=1.0, noise_bump=0.6, name="moss")
root_m = L.lit("2e2619", rough=0.8, noise_bump=0.8, name="root")
root_m2 = L.lit("3a3020", rough=0.8, noise_bump=0.8, name="root2")
iron = L.lit("19191b", rough=0.45, metal=0.7, name="iron")
brew = L.lit("74ff3a", rough=0.15, emission=9.0, name="brew")
bubble = L.lit("b6ff6a", rough=0.1, emission=14.0, name="bubble")
stone = L.lit("37372f", rough=0.9, noise_bump=0.5, name="stone")
ember = L.emit("ff4a14", 3.0, name="ember")
ash = L.lit("1c1a18", rough=1.0, name="ash")
bone = L.lit("a59a80", rough=0.65, name="bone")
socket = L.lit("060505", rough=1.0, name="socket")
glassm = L.glass("b5c4a2", opacity=0.18, name="glass")
murk = [L.lit(c, rough=0.35, name="murk") for c in ("3c4a1c", "4a2650", "55351a", "264438", "5d5223", "36203f", "6a2a2a")]
glow_vial = L.lit("8dff5a", rough=0.2, emission=2.5, name="vialglow")
cork = L.lit("54432c", rough=0.9, name="cork")
wax = L.lit("c7b78f", rough=0.5, sss=0.3, name="wax")
flame_o = L.emit("ff9a2e", 25.0, name="flame")
flame_i = L.emit("fff0c0", 50.0, name="flame_in")
crow_m = L.lit("0b0b0e", rough=0.35, coat=0.3, name="crow")
crow_beak = L.lit("1a1814", rough=0.4, name="beak")
eye_m = L.lit("d08a1a", rough=0.05, coat=1.0, name="eye")
cloth = L.lit("3a2240", rough=0.95, noise_bump=0.2, name="cloth")
paper = L.lit("9a8e6c", rough=0.9, name="paper")
cover = L.lit("2e1a2a", rough=0.7, name="cover")
ink = L.lit("15100c", rough=0.6, name="ink")
leaf_m = L.lit("56662c", rough=0.6, sss=0.2, name="leaf")
leaf_dark = L.lit("2f3d1c", rough=0.6, sss=0.2, name="leafd")
stem_m = L.lit("3b4220", rough=0.7, name="stem")
flower_p = L.lit("6a2f7a", rough=0.5, name="flowerp")
dry1 = L.lit("5a5532", rough=0.9, name="dry1")
dry2 = L.lit("4a3550", rough=0.9, name="dry2")
dry3 = L.lit("6a4a2c", rough=0.9, name="dry3")
string_m = L.lit("6b5c40", rough=1.0, name="string")
web = L.lit("8a8c84", rough=0.6, name="web")
cap_p = L.lit("4e2c5c", rough=0.6, name="capp")
cap_pale = L.lit("b2a88c", rough=0.6, sss=0.2, name="cappale")
cap_glow = L.lit("9aff7a", rough=0.6, emission=1.5, name="capglow")
clay = L.lit("4a3426", rough=0.9, name="clay")
soil = L.lit("15110c", rough=1.0, name="soil")
water = L.lit("0b140e", rough=0.04, name="water")
black = L.emit("020403", 1.0, name="black")
moon_m = L.emit("d8ee8e", 30.0, name="moon")
sky = gradient_emit("3c7058", "0a1814", 1.3, -1.0, 7.0, name="sky")
metal_d = L.lit("4a4030", rough=0.35, metal=0.9, name="brass")

# ------------------------------------------------------------------ the hut
X0, X1, Y0, Y1 = -2.8, 2.8, -3.2, 2.6


def ceil_z(x, y):
	return 2.16 - 0.34 * (1 - (x / 2.9) ** 2) - 0.08 * (y - Y0) / (Y1 - Y0)


structure = []
# floor planks along y, with a broken patch at front left
bm_f = [bmesh.new() for _ in woods]
x = X0
k = 0
while x < X1:
	w = rnd.uniform(0.17, 0.25)
	cx = x + w / 2
	segs = [(Y0, Y1)]
	if -0.25 < cx < 0.5:
		segs = [(Y0, -1.6 + rnd.uniform(-0.15, 0.1)), (-0.75 + rnd.uniform(-0.15, 0.1), Y1)]
	for ya, yb in segs:
		pts = wobbly((cx, ya, -0.03), (cx, yb, -0.03), n=8, jit=0.008)
		rbeam_bm(bm_f[k % len(woods)], pts, w - 0.018, 0.05)
	x += w
	k += 1
for i, b in enumerate(bm_f):
	structure.append(mesh_from(b, woods[i], "floor"))
# joists and stilts under the floor
for xj in (-2.2, -0.9, 0.5, 1.9):
	structure.append(rbeam([(xj, Y0, -0.14), (xj, Y1, -0.14)], 0.14, 0.18, beam_m, name="joist"))
for xs, ys in ((-2.5, -2.4), (-0.6, -1.0), (-1.3, 0.8), (2.3, -1.6), (0.9, 1.9)):
	structure.append(L.cyl(0.13, 2.0, (xs, ys, -2.2), beam_m, seg=10, name="stilt"))
L.box((40, 40, 0.02), (0, 0, -1.1), water, name="water")

# walls: vertical planks
def wall(fixed, along, side, skip=None):
	bms = [bmesh.new() for _ in woods]
	t = along[0]
	k = 0
	while t < along[1]:
		w = rnd.uniform(0.18, 0.28)
		c = t + w / 2
		if side == "back":
			x, y = c, fixed
			top = ceil_z(x, y) + 0.1
			up = (0, 1, 0)
		else:
			x, y = fixed, c
			top = ceil_z(x, y) + 0.1
			up = (1, 0, 0)
		pts = wobbly((x, y, -0.05), (x, y, top), n=7, jit=0.01)
		rbeam_bm(bms[k % len(woods)], pts, w - 0.012, 0.06, up=up)
		t += w
		k += 1
	return [mesh_from(b, woods[i], "wall") for i, b in enumerate(bms)]

back = wall(Y1 + 0.03, (X0 - 0.1, X1 + 0.1), "back")
structure += back
structure += wall(X0 - 0.03, (Y0, Y1 + 0.1), "left")
structure += wall(X1 + 0.03, (Y0, Y1 + 0.1), "right")
structure.append(L.box((6.4, 0.08, 3.0), (0, Y0 - 0.05, 1.2), woods[0], name="front"))
# dark backing behind the side walls and roof (the back wall's gaps glow)
for sz, lc in (((0.05, 7, 3.2), (X0 - 0.15, 0, 1.2)), ((0.05, 7, 3.2), (X1 + 0.2, 0, 1.2)), ((7, 7, 0.05), (0, 0, 2.45))):
	L.box(sz, lc, woods[1], name="backing")
# horizontal battens on the walls
for z in (0.55, 1.45):
	structure.append(rbeam(wobbly((X0 + 0.02, Y1 - 0.02, z), (X1 - 0.02, Y1 - 0.02, z + 0.05), n=8, jit=0.01), 0.08, 0.05, beam_m, up=(0, 1, 0), name="batten"))
	structure.append(rbeam(wobbly((X0 + 0.03, Y0, z), (X0 + 0.03, Y1, z - 0.06), n=8, jit=0.01), 0.05, 0.08, beam_m, up=(0, 0, 1), name="batten"))
	structure.append(rbeam(wobbly((X1 - 0.03, Y0, z + 0.04), (X1 - 0.03, Y1, z), n=8, jit=0.01), 0.05, 0.08, beam_m, up=(0, 0, 1), name="batten"))
# corner posts
for px, py in ((X0 + 0.07, Y1 - 0.07), (X1 - 0.07, Y1 - 0.07)):
	structure.append(rbeam(wobbly((px, py, -0.05), (px, py, ceil_z(px, py)), n=5, jit=0.02), 0.15, 0.15, beam_m, name="post"))

# sagging ceiling planks along x
bms = [bmesh.new() for _ in woods]
y = Y0
k = 0
while y < Y1 + 0.1:
	w = rnd.uniform(0.18, 0.26)
	c = y + w / 2
	pts = [V((xx, c, ceil_z(xx, c) + rnd.uniform(-0.012, 0.012))) for xx in [X0 - 0.1 + i * (X1 - X0 + 0.2) / 10 for i in range(11)]]
	rbeam_bm(bms[k % len(woods)], pts, w - 0.015, 0.05, up=(0, 0, 1))
	y += w
	k += 1
structure += [mesh_from(b, woods[i], "ceiling") for i, b in enumerate(bms)]
# heavy beams across
BEAMS = (-1.4, 0.35, 1.9)
for yb in BEAMS:
	pts = [V((xx, yb + 0.04 * math.sin(xx * 1.7), ceil_z(xx, yb) - 0.11 - 0.03 * math.sin(xx * 2.3 + yb))) for xx in [X0 + i * (X1 - X0) / 10 for i in range(11)]]
	structure.append(rbeam(pts, 0.15, 0.17, beam_m, name="beam"))
# a crooked brace
structure.append(rbeam(wobbly((X1 - 0.1, 0.35, 1.0), (X1 - 0.75, 0.35, ceil_z(2.0, 0.35) - 0.15), n=4, jit=0.02), 0.09, 0.09, beam_m, name="brace"))

# the round window
WIN0 = V((0.95, Y1, 1.15))
WR = 0.49
for o in structure:
	warp_obj(o)
WC = warp(WIN0)
for o in back:
	cutter = L.cyl(WR, 0.6, (WC.x, WC.y + 0.3, WC.z), None, seg=48, rot=(math.pi / 2, 0, 0), name="wcut")
	cutter.hide_render = cutter.hide_viewport = True
	md = o.modifiers.new("win", "BOOLEAN")
	md.operation = "DIFFERENCE"
	md.object = cutter
# frame: a thick ring of wood plus cross bars
ring = [V((WC.x + (WR + 0.02) * math.cos(a), WC.y - 0.05, WC.z + (WR + 0.02) * math.sin(a))) for a in [2 * math.pi * i / 40 for i in range(41)]]
L.tube(ring, 0.055, beam_m, seg=8, name="frame")
rbeam([WC + V((-WR, -0.04, 0.01)), WC + V((WR, -0.04, -0.01))], 0.035, 0.035, beam_m, name="mullion")
rbeam([WC + V((0.01, -0.04, -WR)), WC + V((-0.01, -0.04, WR))], 0.035, 0.035, beam_m, name="mullion")
L.cyl(WR, 0.006, (WC.x, WC.y - 0.03, WC.z), L.glass("9fb894", opacity=0.08, rough=0.15, name="pane"), seg=48, rot=(math.pi / 2, 0, 0), name="pane")
# cracks radiating from a strike in the lower right pane
hit = WC + V((0.2, -0.045, -0.17))
crack_m = L.lit("0d120e", rough=0.5, name="crack")
for i in range(9):
	a = i * 2 * math.pi / 9 + rnd.uniform(-0.3, 0.3)
	ln = rnd.uniform(0.1, 0.3)
	pts = [hit]
	p = V(hit)
	for s in range(4):
		a += rnd.uniform(-0.4, 0.4)
		p = p + V((math.cos(a), 0, math.sin(a))) * ln / 4
		pts.append(V(p))
	L.tube(pts, 0.0035, crack_m, r_end=0.001, seg=4, name="crack")
for r in (0.05, 0.11):
	pts = [hit + V((r * math.cos(a), 0, r * math.sin(a))) * rnd.uniform(0.85, 1.1) for a in [2 * math.pi * i / 9 for i in range(10)]]
	L.tube(pts, 0.0025, crack_m, seg=4, name="crack")
# the sill
rbeam([WC + V((-0.55, -0.12, -WR - 0.08)), WC + V((0.6, -0.12, -WR - 0.1))], 0.24, 0.05, beam_m, name="sill")
SILL_Z = WC.z - WR - 0.08 + 0.025

# outside: dead trees, sick moon, sky
L.box((30, 0.1, 14), (0, 16, 3), sky, name="skyplane")
L.sphere(0.62, (2.55, 14.0, 2.45), moon_m, sub=4, name="moon")
dark_tree = L.lit("040706", rough=1.0, name="tree")
for tx, ty, th, seed in ((-0.6, 7.0, 5.0, 1), (2.1, 9.0, 6.0, 2), (3.8, 6.0, 4.0, 3), (0.4, 10.0, 5.0, 4)):
	rr = random.Random(seed)
	pts = [V((tx + rr.uniform(-0.2, 0.2) * i, ty, -1 + th * i / 6)) for i in range(7)]
	L.tube(pts, 0.18, dark_tree, r_end=0.03, seg=8, name="tree")
	for b in range(5):
		s = pts[rr.randint(2, 5)]
		d = V((rr.uniform(-1, 1), 0, rr.uniform(0.2, 0.9))).normalized()
		L.tube([s, s + d * 0.7, s + d * 1.4 + V((rr.uniform(-0.3, 0.3), 0, rr.uniform(-0.3, 0.2)))], 0.05, dark_tree, r_end=0.008, seg=6, name="branch")
mist_out = L.box((14, 6, 2.0), (1, 9, -0.2), vol_mat(0.06, "6f9a86", name="mistout"), name="mistout")

# ------------------------------------------------------------------ roots
def gnarl(start, dirs, r0, r1, seed, mat=root_m, step=0.18):
	rr = random.Random(seed)
	p = V(start)
	pts = [V(p)]
	for d in dirs:
		d = V(d)
		for s in range(3):
			p = p + (d.normalized() + V((rr.uniform(-0.5, 0.5), rr.uniform(-0.5, 0.5), rr.uniform(-0.35, 0.35)))) .normalized() * step
			pts.append(V(p))
	L.tube(pts, r0, mat, r_end=r1, seg=10, name="root")
	return pts

# big root bursting from the back wall, over the floor, down through the boards
fz = floor_z
r1 = gnarl((-2.1, Y1 + 0.2, 1.1), [(0.2, -1, -0.3), (0.3, -1, -1.2), (0.5, -1, -0.6), (0.6, -1, -0.05), (0.7, -1, 0.0), (0.3, -1, -0.9)], 0.11, 0.02, 3)
for i in (4, 7, 10, 12):
	p = r1[i]
	gnarl(p, [(rnd.uniform(-1, 1), rnd.uniform(-1, 0.3), -0.4), (rnd.uniform(-1, 1), rnd.uniform(-1, 1), -0.3)], 0.035, 0.006, 20 + i, mat=root_m2, step=0.12)
# root up through the hole in the floor, climbing the left wall
gnarl((0.05, -1.1, -0.9), [(0, 0, 1), (0, 0.1, 1), (0.3, -0.4, 0.6), (0.6, -0.5, -0.1), (0.5, -0.2, -0.7), (0.3, 0.1, -0.4)], 0.09, 0.015, 5)
gnarl((0.2, -1.0, -0.8), [(-0.3, 0, 1), (-0.8, 0.3, 0.3), (-1, 0.5, -0.1), (-1, 0.6, -0.2)], 0.05, 0.01, 6, mat=root_m2)
# root through the right corner of the ceiling hanging down the wall
gnarl((2.6, 2.4, 2.3), [(-0.2, -0.4, -1), (-0.3, -0.3, -1), (0.1, -0.5, -1), (-0.2, -0.3, -0.6)], 0.07, 0.012, 7)
gnarl((-2.4, 2.0, 2.2), [(0.4, -0.3, -0.5), (0.6, -0.5, -0.4), (0.5, -0.2, -0.9)], 0.05, 0.01, 8, mat=root_m2)
# moss along the floor edge and on the big root
for i in range(26):
	x = rnd.uniform(X0, X0 + 0.5) if i % 2 else rnd.uniform(-2.4, 0.4)
	y = rnd.uniform(0.5, Y1 - 0.1) if i % 2 else rnd.uniform(Y1 - 0.5, Y1 - 0.1)
	L.sphere(rnd.uniform(0.05, 0.12), (x, y, fz(x, y)), moss, scale=(1.4, 1.0, 0.35), sub=2, name="moss")

# ------------------------------------------------------------------ cauldron and fire
CX, CY = -0.55, 0.85
CZ = fz(CX, CY)
for i in range(11):
	a = 2 * math.pi * i / 11
	L.sphere(0.11, (CX + 0.62 * math.cos(a), CY + 0.62 * math.sin(a), CZ + 0.04), stone, scale=(1.2, 1, 0.7), sub=2, name="hearthstone")
L.cyl(0.6, 0.03, (CX, CY, CZ), ash, seg=24, name="ash")
for i in range(16):
	a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.45)
	L.sphere(rnd.uniform(0.025, 0.05), (CX + r * math.cos(a), CY + r * math.sin(a), CZ + 0.04), ember, sub=1, name="ember")
for i in range(4):
	a = i * 1.6
	L.cyl(0.05, 0.8, (CX + 0.35 * math.cos(a), CY + 0.35 * math.sin(a), CZ + 0.08), ash, seg=8, rot=(math.pi / 2, 0, a + 1.3), name="log")
top = L.cauldron((CX, CY, CZ + 0.16), iron, brew, s=0.92, legs=False)
for i in range(3):
	a = 2 * math.pi * i / 3 + 0.5
	L.sphere(0.13, (CX + 0.35 * math.cos(a), CY + 0.35 * math.sin(a), CZ + 0.08), stone, scale=(1, 1, 0.8), sub=2, name="propstone")
# brew brimming to the lip, foam heaped in the middle
L.cyl(0.555, 0.03, (CX, CY, top[2] + 0.02), brew, seg=64, name="brew_hi")
top = (top[0], top[1], top[2] + 0.05)
for i in range(22):
	a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.42)
	L.sphere(rnd.uniform(0.03, 0.08) * (1.2 - r), (top[0] + r * math.cos(a), top[1] + r * math.sin(a), top[2] + rnd.uniform(0.0, 0.05) * (1 - r)), bubble, sub=2, name="foam")
for i in range(14):
	a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.36)
	L.sphere(rnd.uniform(0.02, 0.06), (top[0] + r * math.cos(a), top[1] + r * math.sin(a), top[2] - 0.01), bubble, scale=(1, 1, 0.6), sub=2, name="bubble")
# drips of brew over the lip
for a in (0.4, 2.2, 4.0):
	p0 = V((CX + 0.5 * math.cos(a), CY + 0.5 * math.sin(a), top[2] + 0.04))
	L.tube([p0, p0 + V((0.03 * math.cos(a), 0.03 * math.sin(a), -0.08)), p0 + V((0.05 * math.cos(a), 0.05 * math.sin(a), -0.2))], 0.014, brew, r_end=0.006, seg=6, name="drip")
# ladle stuck in the brew
L.tube([(top[0] + 0.15, top[1] - 0.05, top[2] - 0.1), (top[0] + 0.32, top[1] - 0.12, top[2] + 0.35), (top[0] + 0.45, top[1] - 0.16, top[2] + 0.62)], 0.02, beam_m, seg=8, name="ladle")
# a pot-hook chain from the beam above
for i in range(int((ceil_z(CX, CY - 0.25) - top[2] - 0.35) / 0.07)):
	z = top[2] + 0.25 + i * 0.07
	L.sphere(0.022, (CX, CY - 0.25 + 0.0, z), iron, scale=(1, 0.4, 1.6), sub=1, name="chain")
# poison vapour above the cauldron
plume = L.sphere(1.0, (CX, CY, top[2] + 0.45), plume_mat(), scale=(0.75, 0.75, 0.75), sub=3, name="plume")

# ------------------------------------------------------------------ worktable (right)
TX, TY = 1.95, 0.45
TZ = fz(TX, TY) + 0.82
top_m = woods[2]
rbeam(wobbly((TX - 0.55, TY - 1.15, TZ - 0.03), (TX - 0.5, TY + 1.15, TZ - 0.02), n=6, jit=0.008), 1.1, 0.07, top_m, name="tabletop")
for lx, ly in ((-0.45, -1.0), (0.4, -1.0), (-0.45, 1.0), (0.4, 1.0)):
	x, y = TX + lx, TY + ly
	rbeam(wobbly((x, y, fz(x, y) - 0.02), (x + 0.01, y, TZ - 0.06), n=3, jit=0.015), 0.08, 0.08, beam_m, name="tleg")
rbeam([(TX - 0.45, TY - 1.0, TZ - 0.6), (TX - 0.45, TY + 1.0, TZ - 0.62)], 0.05, 0.05, beam_m, name="stretcher")
# purple cloth over the near end, hanging down the front
rbeam(wobbly((TX - 0.95, TY - 0.92, TZ + 0.005), (TX - 0.05, TY - 0.9, TZ + 0.01), n=6, jit=0.01), 0.45, 0.012, cloth, up=(0, 0, 1), name="cloth")
rbeam(wobbly((TX - 0.97, TY - 0.92, TZ + 0.0), (TX - 1.02, TY - 0.95, TZ - 0.42), n=5, jit=0.02), 0.45, 0.012, cloth, up=(1, 0, 0), name="clothhang")

# skull with the candle on it
with Track() as t:
	L.sphere(0.1, (0, 0, 0.1), bone, scale=(0.85, 1.0, 0.92), sub=3)
	L.sphere(0.07, (0, -0.07, 0.04), bone, scale=(0.95, 0.8, 0.75), sub=3)
	for sx in (-1, 1):
		L.sphere(0.026, (sx * 0.035, -0.115, 0.07), socket, scale=(1, 0.6, 1.1), sub=2)
		L.sphere(0.03, (sx * 0.075, -0.03, 0.035), bone, scale=(0.6, 1.2, 0.6), sub=2)
	L.sphere(0.014, (0, -0.135, 0.035), socket, scale=(0.8, 0.5, 1.2), sub=1)
	L.box((0.085, 0.03, 0.018), (0, -0.12, 0.0), bone)
	for i in range(6):
		L.box((0.009, 0.006, 0.016), (-0.03 + i * 0.012, -0.135, 0.0), socket)
	L.cyl(0.03, 0.14, (0, 0, 0.18), wax, seg=16)
	for i in range(6):
		a = i * 1.05
		L.tube([(0.032 * math.cos(a), 0.032 * math.sin(a), 0.3), (0.05 * math.cos(a), 0.05 * math.sin(a), 0.21), (0.07 * math.cos(a), 0.07 * math.sin(a), 0.16 - 0.02 * i)], 0.009, wax, r_end=0.006, seg=6)
	L.flame((0, 0, 0.33), flame_o, flame_i, s=0.13, seed=3)
	L.cyl(0.003, 0.02, (0, 0, 0.32), ink, seg=4)
SKX, SKY = TX - 0.3, TY - 0.15
group(t.objs, (SKX, SKY, TZ), (0, 0, 0.5))
CANDLE = V((SKX, SKY, TZ + 0.39))

# open herbal
with Track() as t:
	L.box((0.42, 0.3, 0.025), (0, 0, 0.012), cover)
	for s in (-1, 1):
		L.box((0.2, 0.28, 0.025), (s * 0.105, 0, 0.035), paper, rot=(0, s * -0.08, 0))
	for i in range(5):
		L.box((0.13, 0.004, 0.002), (-0.12, -0.08 + i * 0.035, 0.052), ink, rot=(0, 0.08, 0))
	L.sphere(0.04, (0.1, 0.02, 0.06), ink, scale=(1.2, 1, 0.08), sub=2)
group(t.objs, (TX - 0.1, TY + 0.35, TZ), (0, 0, 0.35))

# mortar, bottles, jars, mushrooms, a pot plant on the table
L.lathe([(0, 0), (0.1, 0), (0.12, 0.05), (0.12, 0.12), (0.1, 0.13), (0.08, 0.06), (0, 0.06)], (TX - 0.1, TY - 0.55, TZ), stone, name="mortar")
L.tube([(TX - 0.1, TY - 0.55, TZ + 0.07), (TX + 0.0, TY - 0.6, TZ + 0.25)], 0.02, bone, r_end=0.015, name="pestle")
for i, (dx, dy, s, m) in enumerate(((0.25, -0.75, 0.55, murk[1]), (0.33, -0.4, 0.75, murk[0]), (0.15, 0.85, 0.6, murk[5]), (0.32, 0.7, 0.45, glow_vial), (-0.4, 0.6, 0.4, murk[6]))):
	L.bottle((TX + dx, TY + dy, TZ), glassm, m, cork, s=s)
L.jar((TX + 0.28, TY + 0.15, TZ), glassm, murk[3], cork, r=0.09, h=0.3)
# an eye in a jar
L.sphere(0.03, (TX + 0.28, TY + 0.15, TZ + 0.12), bone, sub=2)
L.sphere(0.012, (TX + 0.26, TY + 0.125, TZ + 0.125), socket, sub=1)
L.jar((TX + 0.3, TY - 0.08, TZ), glassm, murk[4], cork, r=0.07, h=0.22)
# scattered leaves and a knife
for i in range(8):
	L.leaf(0.08, 0.03, (TX - 0.35 + rnd.uniform(-0.15, 0.15), TY - 0.5 + rnd.uniform(-0.2, 0.25), TZ + 0.005), (0, 0, rnd.uniform(0, 6.28)), dry1 if i % 2 else leaf_dark, curl=0.05)
L.box((0.2, 0.02, 0.004), (TX - 0.45, TY - 0.3, TZ + 0.004), metal_d, rot=(0, 0, 0.6), name="blade")
L.box((0.09, 0.025, 0.02), (TX - 0.55, TY - 0.38, TZ + 0.01), beam_m, rot=(0, 0, 0.6), name="handle")


def mushroom(base, h, r, cap, seed, lean=0.15):
	rr = random.Random(seed)
	b = V(base)
	tipv = b + V((rr.uniform(-lean, lean), rr.uniform(-lean, lean), h))
	L.tube([b, b.lerp(tipv, 0.5) + V((0.01, 0, 0)), tipv], r * 0.22, cap_pale, r_end=r * 0.16, seg=8, name="mstem")
	L.lathe([(0, -0.02 * r), (r, -0.1 * r), (r * 0.95, 0.15 * r), (r * 0.6, 0.55 * r), (0, 0.7 * r)], tipv, cap, seg=20, name="mcap")


for i in range(5):
	mushroom((TX + 0.05 + rnd.uniform(-0.1, 0.1), TY - 0.2 + rnd.uniform(-0.08, 0.08), TZ), rnd.uniform(0.05, 0.12), rnd.uniform(0.025, 0.05), cap_p, 30 + i)
# pot of a sickly herb at the back of the table
pt = L.pot((TX + 0.15, TY + 1.0, TZ), clay, r=0.12, h=0.16, soil_mat=soil)
L.plant(pt, leaf_m, stem_m, flower_p, height=0.45, stems=4, leaf_len=0.12, seed=4, spread=0.35, flower="ball")

# ------------------------------------------------------------------ left wall shelves
SX = X0 + 0.22
for zsh, y0, y1 in ((1.05, -1.3, 1.4), (1.55, -0.9, 1.8)):
	z0 = warp((SX, y0, zsh)).z
	z1 = warp((SX, y1, zsh)).z - 0.06
	xs0 = warp((SX, y0, zsh)).x
	xs1 = warp((SX, y1, zsh)).x
	rbeam(wobbly((xs0, y0, z0), (xs1, y1, z1), n=5, jit=0.006), 0.32, 0.04, beam_m, name="shelf")
	for yb in (y0 + 0.3, y1 - 0.3):
		t = (yb - y0) / (y1 - y0)
		xb = xs0 + (xs1 - xs0) * t
		zb = z0 + (z1 - z0) * t
		rbeam([(xb - 0.12, yb, zb - 0.02), (xb - 0.16, yb, zb - 0.3)], 0.04, 0.04, beam_m, name="bracket")
	# bottles along it
	n = 9
	for i in range(n):
		t = (i + 0.5) / n + rnd.uniform(-0.02, 0.02)
		yb = y0 + (y1 - y0) * t
		xb = xs0 + (xs1 - xs0) * t + rnd.uniform(-0.04, 0.04)
		zb = z0 + (z1 - z0) * t + 0.02
		r = rnd.random()
		if zsh > 1.3 and i in (5, 6):
			continue
		if r < 0.55:
			L.bottle((xb, yb, zb), glassm, murk[rnd.randrange(len(murk))], cork if rnd.random() < 0.7 else None, s=rnd.uniform(0.4, 0.7))
		else:
			L.jar((xb, yb, zb), glassm, murk[rnd.randrange(len(murk))], cork, r=rnd.uniform(0.06, 0.09), h=rnd.uniform(0.18, 0.3))
SHELF2 = (SX, 1.55)
# the stuffed crow on the top shelf
with Track() as t:
	L.sphere(1.0, (0, 0, 0.12), crow_m, scale=(0.14, 0.07, 0.08), sub=3)
	L.sphere(0.05, (0.12, 0, 0.21), crow_m, scale=(1.1, 0.9, 0.95), sub=3)
	L.cyl(0.02, 0.08, (0.155, 0, 0.205), crow_beak, seg=10, r2=0.0, rot=(0, math.pi / 2 - 0.15, 0))
	for sy in (-1, 1):
		L.sphere(0.011, (0.145, sy * 0.032, 0.225), eye_m, sub=2)
		L.sphere(1.0, (-0.02, sy * 0.055, 0.13), crow_m, scale=(0.14, 0.02, 0.06), sub=2)
		L.tube([(0.0, sy * 0.02, 0.06), (0.01, sy * 0.022, 0.0)], 0.007, crow_beak, seg=5)
	L.box((0.16, 0.06, 0.012), (-0.18, 0, 0.085), crow_m, rot=(0, -0.35, 0))
	L.box((0.22, 0.1, 0.04), (0, 0, -0.02), beam_m)
crow_base = warp((SX, 1.25, 1.55))
group(t.objs, (crow_base.x + 0.02, 1.25, crow_base.z + 0.05), (0, 0, -1.9))
# skull of something with horns on the low shelf end
with Track() as t:
	L.sphere(0.06, (0, 0, 0.06), bone, scale=(0.9, 1.1, 0.8), sub=3)
	L.sphere(0.04, (0, -0.07, 0.03), bone, scale=(0.7, 1.4, 0.6), sub=2)
	for sx in (-1, 1):
		L.sphere(0.017, (sx * 0.03, -0.055, 0.07), socket, sub=2)
		L.tube([(sx * 0.03, 0.02, 0.1), (sx * 0.08, 0.06, 0.16), (sx * 0.12, 0.02, 0.2), (sx * 0.13, -0.04, 0.19)], 0.016, bone, r_end=0.003, seg=8)
low = warp((SX, -1.0, 1.05))
group(t.objs, (low.x + 0.03, -1.05, low.z + 0.04), (0, 0, -1.2))

# ------------------------------------------------------------------ hanging things
def bundle(top, length, mat, seed, n=12):
	rr = random.Random(seed)
	top = V(top)
	tie = top - V((0, 0, rr.uniform(0.05, 0.12)))
	L.tube([top, tie], 0.004, string_m, seg=4, name="string")
	L.cyl(0.025, 0.04, tie - V((0, 0, 0.02)), string_m, seg=10, name="tie")
	for i in range(n):
		a = rr.uniform(0, 6.28)
		sp = rr.uniform(0.03, 0.12)
		ln = length * rr.uniform(0.6, 1.0)
		mid = tie + V((sp * 0.4 * math.cos(a), sp * 0.4 * math.sin(a), -ln * 0.45))
		end = tie + V((sp * math.cos(a), sp * math.sin(a), -ln))
		L.tube([tie, mid, end], 0.005, mat, r_end=0.002, seg=5, name="sprig")
		for j in range(3):
			p = tie.lerp(end, 0.4 + 0.2 * j)
			L.leaf(0.05, 0.016, p, (rr.uniform(-0.3, 0.3), math.pi / 2 + rr.uniform(-0.5, 0.2), a + rr.uniform(-1, 1)), mat, curl=0.2, name="dleaf")


def beam_z(x, yb):
	return warp((x, yb, ceil_z(x, yb) - 0.11 - 0.03 * math.sin(x * 2.3 + yb) - 0.085)).z


hangs = [(-2.0, BEAMS[0], 0.45, dry1, "b"), (-1.4, BEAMS[0], 0.35, dry2, "b"), (0.6, BEAMS[0], 0.4, dry3, "b"),
		(1.3, BEAMS[0], 0.3, None, "s"),
		(-2.1, BEAMS[1], 0.4, dry2, "b"), (-1.55, BEAMS[1], 0.3, None, "s"), (0.5, BEAMS[1], 0.45, dry1, "b"), (1.8, BEAMS[1], 0.3, None, "s"),
		(-1.8, BEAMS[2], 0.4, dry1, "b"), (-0.2, BEAMS[2], 0.4, dry3, "b"), (0.15, BEAMS[2], 0.25, None, "s"), (2.0, BEAMS[2], 0.35, dry2, "b")]
for i, (hx, hy, ln, m, kind) in enumerate(hangs):
	ln *= 0.75
	wx = warp((hx, hy, 1.8)).x
	tz = beam_z(hx, hy)
	if kind == "b":
		bundle((wx, hy, tz), ln, m, 50 + i)
	else:
		drop = ln
		L.tube([(wx, hy, tz), (wx, hy, tz - drop)], 0.003, string_m, seg=4, name="string")
		with Track() as t:
			L.sphere(0.035, (0, 0, 0), bone, scale=(0.8, 1.1, 0.8), sub=2)
			L.sphere(0.024, (0, -0.045, -0.018), bone, scale=(0.6, 1.6, 0.5), sub=2)
			for sx in (-1, 1):
				L.sphere(0.01, (sx * 0.017, -0.035, 0.005), socket, sub=1)
			L.tube([(0, -0.08, -0.03), (0, -0.04, -0.04)], 0.006, bone, seg=5)
		group(t.objs, (wx, hy, tz - drop - 0.03), (rnd.uniform(-0.4, 0.4), 0.3, rnd.uniform(-0.8, 0.8)))
# a string of dried bulbs and a bunch of feathers
for i in range(7):
	L.sphere(0.035, (warp((-0.9, BEAMS[0], 1.8)).x + 0.01 * i, BEAMS[0] + 0.01 * math.sin(i), beam_z(-0.9, BEAMS[0]) - 0.15 - i * 0.06), dry1, scale=(1, 1, 1.2), sub=2, name="bulb")
L.tube([(warp((-0.9, BEAMS[0], 1.8)).x, BEAMS[0], beam_z(-0.9, BEAMS[0])), (warp((-0.9, BEAMS[0], 1.8)).x + 0.06, BEAMS[0], beam_z(-0.9, BEAMS[0]) - 0.55)], 0.004, string_m, seg=4)

# ------------------------------------------------------------------ cobwebs
def cobweb(corner, e1, e2, n=7, rings=5, sag=0.03):
	c = V(corner)
	spokes = []
	for i in range(n):
		t = i / (n - 1)
		d = (V(e1) * (1 - t) + V(e2) * t)
		d = d * (0.8 + 0.3 * math.sin(i * 1.7))
		spokes.append(d)
		L.tube([c, c + d * 0.5 + V((0, 0, -sag)), c + d], 0.0018, web, seg=3, name="web")
	for r in range(1, rings + 1):
		f = r / (rings + 0.5)
		pts = []
		for i, d in enumerate(spokes):
			p = c + d * f
			if i:
				pts.append(pts[-1].lerp(p, 0.5) + V((0, 0, -sag * f)))
			pts.append(p)
		L.tube(pts, 0.0014, web, seg=3, name="web")

lc = warp((X0 + 0.02, Y1 - 0.02, ceil_z(X0, Y1) - 0.02))
cobweb(lc, (0.75, 0, 0), (0, 0, -0.75), sag=0.04)
cobweb(lc + V((0.02, -0.02, 0)), (0, -0.7, 0), (0.6, 0, -0.1), sag=0.03)
rc = warp((X1 - 0.03, Y1 - 0.03, ceil_z(X1, Y1) - 0.02))
cobweb(rc, (-0.6, 0, -0.05), (0, 0, -0.6), sag=0.03)
# web strung between the frame and the beam above the window
cobweb(WC + V((-WR * 0.7, -0.07, WR * 0.7)), (0.0, 0, 0.42), (-0.4, 0, 0.25), n=6, rings=4, sag=0.02)
cobweb(warp((-0.6, BEAMS[1], beam_z(-0.6, BEAMS[1]) - 0.02)), (0.35, 0, -0.15), (0.0, -0.05, -0.38), n=6, rings=4, sag=0.02)

# ------------------------------------------------------------------ plants and mushrooms
# a pot on the window sill and ivy creeping in round the frame
p2 = L.pot((WC.x - 0.32, WC.y - 0.12, SILL_Z), clay, r=0.09, h=0.13, soil_mat=soil)
L.plant(p2, leaf_dark, stem_m, None, height=0.35, stems=3, leaf_len=0.1, seed=8, spread=0.25)
p3 = L.pot((WC.x + 0.36, WC.y - 0.12, SILL_Z), clay, r=0.08, h=0.12, soil_mat=soil)
L.plant(p3, leaf_m, stem_m, flower_p, height=0.28, stems=3, leaf_len=0.08, seed=9, spread=0.2, flower="spike")
ivy = [WC + V((WR * 1.05 * math.cos(a), -0.08 + 0.02 * math.sin(5 * a), WR * 1.05 * math.sin(a))) for a in [0.2 + i * 0.13 for i in range(18)]]
L.tube(ivy, 0.008, stem_m, r_end=0.003, seg=5, name="ivy")
for i, p in enumerate(ivy[::2]):
	L.leaf(0.07, 0.035, p, (0.3, -1.2 + rnd.uniform(-0.4, 0.4), rnd.uniform(0, 6.28)), leaf_dark if i % 2 else leaf_m, name="ivyleaf")
# a pale plant in a cracked crock on the floor by the hearth, and mushrooms on the root
cx2, cy2 = -1.75, 1.75
p4 = L.pot((cx2, cy2, fz(cx2, cy2)), clay, r=0.2, h=0.3, soil_mat=soil)
L.plant(p4, leaf_m, stem_m, flower_p, height=0.75, stems=5, leaf_len=0.2, seed=12, spread=0.4, flower="spike")
for i, idx in enumerate((5, 6, 8, 9, 11, 12, 12, 13)):
	p = r1[min(idx, len(r1) - 1)] + V((rnd.uniform(-0.05, 0.05), rnd.uniform(-0.05, 0.05), 0.05))
	mushroom(p, rnd.uniform(0.04, 0.12), rnd.uniform(0.02, 0.05), cap_glow if i % 3 == 0 else (cap_p if i % 3 == 1 else cap_pale), 70 + i)
for i in range(6):
	x, y = -2.55 + rnd.uniform(-0.1, 0.15), 0.3 + rnd.uniform(-0.4, 0.4)
	mushroom((x, y, fz(x, y)), rnd.uniform(0.06, 0.14), rnd.uniform(0.03, 0.06), cap_pale if i % 2 else cap_p, 90 + i)
# a basket and a stool in the foreground
bx, by = -0.75, -1.25
L.lathe([(0, 0), (0.2, 0), (0.26, 0.18), (0.24, 0.18), (0.18, 0.02), (0, 0.02)], (bx, by, fz(bx, by)), dry3, seg=24, name="basket")
for i in range(6):
	mushroom((bx + rnd.uniform(-0.12, 0.12), by + rnd.uniform(-0.12, 0.12), fz(bx, by) + 0.12), 0.03, rnd.uniform(0.04, 0.06), cap_p if i % 2 else cap_pale, 110 + i, lean=0.05)
# a big earthen jar on the floor near the window wall
gx, gy = 0.4, 2.2
L.lathe([(0, 0), (0.18, 0), (0.28, 0.25), (0.25, 0.5), (0.14, 0.58), (0.15, 0.62), (0, 0.62)], (gx, gy, fz(gx, gy)), clay, name="crock")
L.cyl(0.13, 0.03, (gx, gy, fz(gx, gy) + 0.62), woods[1], seg=16, name="lid")

# ------------------------------------------------------------------ fog, light, camera
fog = L.box((X1 - X0 - 0.1, Y1 - Y0 - 0.1, 2.5), (0, (Y0 + Y1) / 2, 1.15), vol_mat(0.085, "8eaba6", aniso=0.35, noise=0.6, name="fog"), name="fog")

L.world("150f1a", strength=0.04)
L.point((top[0], top[1], top[2] + 0.25), energy=140, color="62ff3a", radius=0.35)
L.point((top[0], top[1], top[2] - 0.02), energy=40, color="62ff3a", radius=0.5)
L.point((CX, CY, CZ + 0.15), energy=8, color="ff4a1a", radius=0.3)
L.point(tuple(CANDLE), energy=30, color="ffa646", radius=0.03)
L.spot((2.3, 6.0, 2.8), tuple(V((0.0, 0.2, 0.0))), energy=90000, color="c4e890", angle=9, blend=0.4, radius=0.3)
# faint bruised-purple bounce from the left
pur = L.area((-2.45, -1.6, 0.55), (-2.8, 1.2, 1.3), size=1.0, energy=110, color="6c4a94")
pur.visible_camera = False

L.camera((0.45, -2.95, 1.15), (-0.1, 1.6, 0.95), lens=21, roll=math.radians(-10))
from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()
for nm, pt in (("window", WC), ("moon", V((2.55, 14.0, 2.45))), ("candle", CANDLE), ("brew", V(top))):
	print("PROJ", nm, tuple(round(c, 3) for c in world_to_camera_view(bpy.context.scene, bpy.context.scene.camera, pt)))
if PREVIEW:
	L.engine_workbench()
	for o in (fog, plume, mist_out, bpy.data.objects["skyplane"]):
		o.hide_render = True
else:
	L.engine_cycles(samples=SAMPLES, transform="AgX", look_="AgX - Medium High Contrast", exposure=1.0)
	c = bpy.context.scene.cycles
	c.max_bounces = 5
	c.diffuse_bounces = 2
	c.glossy_bounces = 2
	c.transmission_bounces = 4
	c.transparent_max_bounces = 8
	c.volume_bounces = 0
	c.volume_step_rate = 2.0
	c.sample_clamp_indirect = 4.0
	c.use_light_tree = True
	bpy.context.scene.render.threads_mode = "FIXED"
	bpy.context.scene.render.threads = 3
# grade: sink the shadows toward bruised purple
sc = bpy.context.scene
sc.use_nodes = True
nt = sc.node_tree
for n in list(nt.nodes):
	nt.nodes.remove(n)
rl = nt.nodes.new("CompositorNodeRLayers")
cb = nt.nodes.new("CompositorNodeColorBalance")
cb.correction_method = "LIFT_GAMMA_GAIN"
cb.lift = (1.03, 0.98, 1.06)
cb.gamma = (1.02, 0.99, 1.04)
vg = nt.nodes.new("CompositorNodeEllipseMask")
vg.width, vg.height = 0.95, 0.95
bl = nt.nodes.new("CompositorNodeBlur")
bl.size_x = bl.size_y = 200
bl.use_relative = True
bl.factor_x = bl.factor_y = 25
mx = nt.nodes.new("CompositorNodeMixRGB")
mx.blend_type = "MULTIPLY"
mx.inputs[0].default_value = 0.55
comp = nt.nodes.new("CompositorNodeComposite")
nt.links.new(rl.outputs["Image"], cb.inputs["Image"])
nt.links.new(vg.outputs["Mask"], bl.inputs["Image"])
nt.links.new(cb.outputs["Image"], mx.inputs[1])
nt.links.new(bl.outputs["Image"], mx.inputs[2])
nt.links.new(mx.outputs["Image"], comp.inputs["Image"])
L.render()
