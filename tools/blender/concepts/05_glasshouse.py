"""Concept 05: Victorian glasshouse.

An iron-and-glass conservatory turned into the herbalist's home, seen from the
doorway down the central aisle: white cast-iron ribs, a diagonal encaustic tile
floor, tiered staging of potted herbs, palms, ferns, vines on the ribs, and at
the end of the aisle a little iron stove with a cauldron of rose-coloured brew.
Late-morning sun through the roof throws the rib grid across everything.

Cycles, AgX, slatted roof blinds for sun stripes, a numpy bloom and vignette.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/05_glasshouse.py -- out.png 1600 [samples] [workbench]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
import lib as L

SAMPLES = int(L.ARGS[2]) if len(L.ARGS) > 2 else 96
WORKBENCH = len(L.ARGS) > 3 and L.ARGS[3] == "workbench"
RR = random.Random(5)
L.reset()

# ------------------------------------------------------------------ batching
# Thousands of leaves go into one mesh per material, so the scene stays light.
BAT = {}


def bm_for(mat):
	if mat.name not in BAT:
		BAT[mat.name] = (mat, bmesh.new())
	return BAT[mat.name][1]


def flush():
	for name, (mat, bm) in BAT.items():
		me = bpy.data.meshes.new("b_" + name)
		bm.to_mesh(me)
		bm.free()
		L._obj("b_" + name, me, mat, smooth=True)
	BAT.clear()


def frame(d, up=Vector((0, 0, 1))):
	d = Vector(d).normalized()
	s = d.cross(up)
	if s.length < 1e-4:
		s = d.cross(Vector((1, 0, 0)))
	s.normalize()
	n = s.cross(d).normalized()
	return d, s, n


def bleaf(mat, p, d, length, width, curl=0.1, droop=0.0, roll=0.0, rows=7, shape=0.8):
	"""Leaf from p along direction d; droop bends it down, roll tilts the blade."""
	bm = bm_for(mat)
	d, s, n = frame(d)
	if roll:
		s, n = s * math.cos(roll) + n * math.sin(roll), n * math.cos(roll) - s * math.sin(roll)
	p = Vector(p)
	rws = []
	for k in range(rows):
		t = k / (rows - 1)
		w = width * math.sin(math.pi * min(t * 1.05, 1.0)) ** shape * (1.0 - 0.2 * t)
		x = length * t
		z = curl * length * math.sin(math.pi * t) - droop * length * t * t
		c = p + d * x + Vector((0, 0, z))
		rws.append([bm.verts.new(c - s * w - n * 0.15 * w), bm.verts.new(c + n * 0.05 * width), bm.verts.new(c + s * w - n * 0.15 * w)])
	for a, b in zip(rws, rws[1:]):
		bm.faces.new((a[0], b[0], b[1], a[1]))
		bm.faces.new((a[1], b[1], b[2], a[2]))


def btube(mat, pts, r, r_end=None, seg=8):
	bm = bm_for(mat)
	r_end = r if r_end is None else r_end
	pts = [Vector(p) for p in pts]
	n = len(pts)
	rings = []
	for k, p in enumerate(pts):
		t = (pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized()
		_, s, u = frame(t)
		rad = r + (r_end - r) * k / max(1, n - 1)
		rings.append([bm.verts.new(p + (s * math.cos(2 * math.pi * i / seg) + u * math.sin(2 * math.pi * i / seg)) * rad) for i in range(seg)])
	for a, b in zip(rings, rings[1:]):
		for i in range(seg):
			j = (i + 1) % seg
			bm.faces.new((a[i], a[j], b[j], b[i]))


def bball(mat, p, r, sub=1, scale=(1, 1, 1)):
	bm = bm_for(mat)
	m = Matrix.Translation(Vector(p)) @ Matrix.Diagonal((scale[0] * r, scale[1] * r, scale[2] * r, 1))
	bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0, matrix=m)


def bbox(mat, size, loc):
	bm = bm_for(mat)
	m = Matrix.Translation(Vector(loc)) @ Matrix.Diagonal((size[0], size[1], size[2], 1))
	bmesh.ops.create_cube(bm, size=1.0, matrix=m)


def curve(p, d, length, steps, gravity, wiggle=0.0, rr=None):
	"""A drooping path: start p, direction d, bending down by gravity."""
	pts = [Vector(p)]
	d = Vector(d).normalized()
	seg = length / steps
	for i in range(steps):
		d = (d + Vector((0, 0, -gravity / steps))).normalized()
		if wiggle and rr:
			d = (d + Vector((rr.uniform(-wiggle, wiggle), rr.uniform(-wiggle, wiggle), 0))).normalized()
		pts.append(pts[-1] + d * seg)
	return pts


# ------------------------------------------------------------------ materials
def leafmat(col, name, trans=0.35, rough=0.45):
	m, nt, out = L._mat(name)
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Base Color"].default_value = L.lin(col)
	b.inputs["Roughness"].default_value = rough
	b.inputs["Specular IOR Level"].default_value = 0.35
	t = nt.nodes.new("ShaderNodeBsdfTranslucent")
	lc = L.lin(col)
	t.inputs["Color"].default_value = [min(1.0, c * 1.6 + 0.02) for c in lc[:3]] + [1]
	mx = nt.nodes.new("ShaderNodeMixShader")
	mx.inputs["Fac"].default_value = trans
	nt.links.new(b.outputs[0], mx.inputs[1])
	nt.links.new(t.outputs[0], mx.inputs[2])
	nt.links.new(mx.outputs[0], out.inputs["Surface"])
	return m


def tilemat():
	"""Diagonal encaustic checker for the aisle, with a darker border band."""
	m, nt, out = L._mat("tiles")
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Roughness"].default_value = 0.32
	tc = nt.nodes.new("ShaderNodeTexCoord")
	mp = nt.nodes.new("ShaderNodeMapping")
	mp.inputs["Rotation"].default_value = (0, 0, math.radians(45))
	mp.inputs["Scale"].default_value = (1, 1, 1)
	nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
	ck = nt.nodes.new("ShaderNodeTexChecker")
	ck.inputs["Scale"].default_value = 3.2
	ck.inputs["Color1"].default_value = L.lin("b9694b")
	ck.inputs["Color2"].default_value = L.lin("eadcc0")
	nt.links.new(mp.outputs[0], ck.inputs["Vector"])
	# grout: a fine darker brick-free grid by a second checker at high scale is
	# too busy; keep it clean but break the colour a touch with noise.
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 3.0
	mr = nt.nodes.new("ShaderNodeMapRange")
	mr.inputs["To Min"].default_value = 0.9
	mr.inputs["To Max"].default_value = 1.05
	nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
	mul = nt.nodes.new("ShaderNodeMix")
	mul.data_type = "RGBA"
	mul.blend_type = "MULTIPLY"
	mul.inputs["Factor"].default_value = 1.0
	nt.links.new(ck.outputs["Color"], mul.inputs[6])
	nt.links.new(mr.outputs["Result"], mul.inputs[7])
	nt.links.new(mul.outputs[2], b.inputs["Base Color"])
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	return m


def steam_mat():
	m, nt, out = L._mat("steam")
	v = nt.nodes.new("ShaderNodeVolumePrincipled")
	v.inputs["Color"].default_value = L.lin("ffffff")
	tc = nt.nodes.new("ShaderNodeTexCoord")
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 2.2
	nz.inputs["Detail"].default_value = 4.0
	nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
	# fade with height and towards the sides (object space, sphere r=1)
	sep = nt.nodes.new("ShaderNodeSeparateXYZ")
	nt.links.new(tc.outputs["Object"], sep.inputs[0])
	ln = nt.nodes.new("ShaderNodeVectorMath")
	ln.operation = "LENGTH"
	nt.links.new(tc.outputs["Object"], ln.inputs[0])
	fall = nt.nodes.new("ShaderNodeMapRange")
	fall.inputs["From Min"].default_value = 1.0
	fall.inputs["From Max"].default_value = 0.2
	nt.links.new(ln.outputs["Value"], fall.inputs["Value"])
	thr = nt.nodes.new("ShaderNodeMapRange")
	thr.inputs["From Min"].default_value = 0.45
	thr.inputs["From Max"].default_value = 0.75
	nt.links.new(nz.outputs["Fac"], thr.inputs["Value"])
	mu = nt.nodes.new("ShaderNodeMath")
	mu.operation = "MULTIPLY"
	nt.links.new(fall.outputs["Result"], mu.inputs[0])
	nt.links.new(thr.outputs["Result"], mu.inputs[1])
	mu2 = nt.nodes.new("ShaderNodeMath")
	mu2.operation = "MULTIPLY"
	mu2.inputs[1].default_value = 6.0
	nt.links.new(mu.outputs[0], mu2.inputs[0])
	nt.links.new(mu2.outputs[0], v.inputs["Density"])
	nt.links.new(v.outputs[0], out.inputs["Volume"])
	return m


IRON = L.lit("eef0ea", rough=0.35, name="iron_white")
IRON_DK = L.lit("23272a", rough=0.45, metal=0.3, name="iron_dark")
GLASS = L.glass("e8f4f0", rough=0.03, opacity=0.03, name="pane")
GLASS_SIDE = L.glass("f2f6f0", rough=0.05, opacity=0.32, name="pane_side")
CLOCHE = L.glass("eef8f2", rough=0.02, opacity=0.06, name="cloche")
JARGLASS = L.glass("d8ece2", rough=0.04, opacity=0.12, name="jarglass")
TERRA = L.lit("c46a43", rough=0.85, name="terracotta")
TERRA2 = L.lit("b25a38", rough=0.85, name="terracotta2")
TERRA_OLD = L.lit("c9957a", rough=0.9, name="terra_old")
SOIL = L.lit("3e2b20", rough=1.0, name="soil")
BRASS = L.lit("d0a64e", rough=0.28, metal=1.0, name="brass")
COPPER = L.lit("c8714a", rough=0.25, metal=1.0, name="copper")
MARBLE = L.lit("f3f0ea", rough=0.18, coat=0.3, name="marble")
WOOD_W = L.lit("e4e1d6", rough=0.6, name="paintwood")
WOOD = L.lit("8a6242", rough=0.7, name="wood")
WICKER = L.lit("c39a5f", rough=0.8, noise_bump=0.4, name="wicker")
BRICK = L.lit("a5573f", rough=0.9, noise_bump=0.3, name="brick")
FLOOR_SIDE = L.lit("a9654a", rough=0.7, name="floor_side")
BORDER = L.lit("2f4a3a", rough=0.35, name="border")
PAPER = L.lit("efe6cf", rough=0.8, name="paper")
LABEL = L.lit("f1e8d2", rough=0.8, name="label")
CORK = L.lit("a7825a", rough=0.9, name="cork")
LAWN = L.lit("a9c486", rough=0.9, name="lawn")
TREE_FAR = L.lit("c3d6bd", rough=1.0, name="tree_far")
TREE_MID = L.lit("a3bf94", rough=1.0, name="tree_mid")
TILES = tilemat()
BREW = L.lit("ff5d8f", rough=0.15, emission=4.0, name="brew")
POT_ROSE = L.lit("ff6f9a", rough=0.1, emission=0.6, name="potion_rose")
POT_AMBER = L.lit("e8a33c", rough=0.1, emission=0.4, name="potion_amber")
POT_GREEN = L.lit("9fd36a", rough=0.1, emission=0.4, name="potion_green")
POT_TEAL = L.lit("5fc6b8", rough=0.1, emission=0.4, name="potion_teal")
POTIONS = [POT_ROSE, POT_AMBER, POT_GREEN, POT_TEAL]
GLOW = L.emit("ff9a3c", 6.0, name="stove_glow")
CHINA = L.lit("f7f5f0", rough=0.15, name="china")

G_DEEP = leafmat("2f6a3c", "g_deep")
G_MID = leafmat("4f8c3e", "g_mid")
G_FRESH = leafmat("7db54f", "g_fresh")
G_PALM = leafmat("3f7a46", "g_palm", trans=0.4)
G_FERN = leafmat("5c9a3c", "g_fern", trans=0.45)
G_SAGE = leafmat("8aa58a", "g_sage", trans=0.2, rough=0.7)
G_IVY = leafmat("2c5a34", "g_ivy", trans=0.25, rough=0.3)
STEM = L.lit("5b6e3a", rough=0.7, name="stem")
TRUNK = L.lit("7a6046", rough=0.9, noise_bump=0.5, name="trunk")
FL_LAV = L.lit("9a84cc", rough=0.7, name="fl_lav")
FL_WHITE = L.lit("f6f1df", rough=0.7, name="fl_white")
FL_YEL = L.lit("f0c64a", rough=0.6, name="fl_yel")
FL_ROSE = L.lit("ee7f9c", rough=0.6, name="fl_rose")
LEMON = L.lit("f2cf3a", rough=0.4, name="lemon")
GREENS = [G_DEEP, G_MID, G_FRESH, G_SAGE]

# ------------------------------------------------------------------ dimensions
W = 3.6          # half width
SILL = 0.55      # dwarf wall height
WALLH = 2.75     # eaves
ARCH = 2.65      # arch rise above the eaves
LEN = 15.0
BAY = 1.25
AISLE = 1.05     # half width of the tiled aisle


def arch_xz(a, inset=0.0):
	"""a = 0 right eave, pi/2 apex, pi left eave."""
	return ((W - inset) * math.cos(a), WALLH + (ARCH - inset) * math.sin(a))


# ------------------------------------------------------------------ outside
L.box((120, 120, 0.1), (0, 40, -0.08), LAWN, name="lawn")
for i in range(26):
	x = RR.uniform(-40, 40)
	y = RR.uniform(24, 60)
	if abs(x) < 6 and y < 28:
		continue
	r = RR.uniform(2.5, 5.0)
	L.sphere(r, (x, y, r * 0.8), TREE_FAR if y > 35 else TREE_MID, scale=(1, 1, 1.25), sub=2, name="tree")
for side in (-1, 1):
	for i in range(8):
		y = RR.uniform(-4, 22)
		r = RR.uniform(1.6, 3.0)
		L.sphere(r, (side * RR.uniform(9, 16), y, r * 0.9), TREE_MID, scale=(1, 1, 1.2), sub=2, name="tree")

# ------------------------------------------------------------------ structure
# floor
L.box((2 * AISLE, LEN, 0.04), (0, LEN / 2, -0.02), TILES, name="aisle")
L.box((2 * W, LEN, 0.03), (0, LEN / 2, -0.03), FLOOR_SIDE, name="floor")
for s in (-1, 1):
	L.box((0.12, LEN, 0.045), (s * (AISLE + 0.06), LEN / 2, -0.015), BORDER, name="border")
# dwarf walls
for s in (-1, 1):
	L.box((0.3, LEN, SILL), (s * (W + 0.1), LEN / 2, SILL / 2), BRICK, name="dwarf")
	L.box((0.38, LEN, 0.06), (s * (W + 0.1), LEN / 2, SILL + 0.03), IRON, name="sill")
L.box((2 * W + 0.5, 0.3, SILL), (0, LEN + 0.15, SILL / 2), BRICK, name="dwarf_end")

# ribs
ribs_y = [i * BAY for i in range(int(LEN / BAY) + 1)]
for y in ribs_y:
	pts = [(W, y, SILL), (W, y, WALLH)]
	for k in range(1, 40):
		x, z = arch_xz(math.pi * k / 40)
		pts.append((x, y, z))
	pts += [(-W, y, WALLH), (-W, y, SILL)]
	btube(IRON, pts, 0.055, seg=8)
	# eave spandrels: a quarter-circle bracket and a ring
	for s in (-1, 1):
		br = []
		for k in range(9):
			a = math.pi / 2 * k / 8
			br.append((s * (W - 0.6 * (1 - math.cos(a))), y, WALLH - 0.6 + 0.6 * math.sin(a) + 0.25 * (1 - math.cos(a))))
		btube(IRON, br, 0.022, seg=6)
		ring = [(s * (W - 0.22) + 0.12 * math.cos(2 * math.pi * k / 16), y, WALLH - 0.05 + 0.12 * math.sin(2 * math.pi * k / 16)) for k in range(17)]
		btube(IRON, ring, 0.012, seg=5)
# slatted shading blinds laid over the left half of the roof (Victorian
# glasshouses had these): they stripe the aisle with sun and shade
BLIND = L.lit("e6e2d6", rough=0.7, name="blind")
for a0, a1, y0, y1 in [(math.pi - 0.15, math.pi - 1.05, 5.0, 13.75), (math.pi - 0.15, math.pi - 0.75, 1.25, 5.0)]:
	n = int(abs(a1 - a0) * W / 0.13)
	for k in range(n):
		a = a0 + (a1 - a0) * (k + 0.5) / n
		x, z = arch_xz(a, -0.07)
		ta = Vector((-math.sin(a) * W, 0, math.cos(a) * ARCH)).normalized()
		bm = bm_for(BLIND)
		c0 = Vector((x, y0, z))
		hw = ta * 0.035
		vs = [bm.verts.new(c0 - hw), bm.verts.new(c0 + hw), bm.verts.new(c0 + hw + Vector((0, y1 - y0, 0))), bm.verts.new(c0 - hw + Vector((0, y1 - y0, 0)))]
		bm.faces.new(vs)
	# the roller at the top edge
	x, z = arch_xz(a1 - 0.05 * (1 if a1 < a0 else -1), -0.12)
	btube(WOOD, [(x, y0, z), (x, y1, z)], 0.06, seg=10)
# curved glazing bars between the ribs
for y in ribs_y[:-1]:
	for f in (1 / 3, 2 / 3):
		gb = []
		for k in range(0, 41):
			x, z = arch_xz(math.pi * k / 40, 0.01)
			gb.append((x, y + BAY * f, z))
		btube(IRON, gb, 0.02, seg=5)
# purlins (along Y), side rails and the ridge
for a in [0.0, 0.28, 0.56, 0.84, 1.12, 1.4]:
	for s in (1, -1):
		aa = a if s > 0 else math.pi - a
		x, z = arch_xz(aa)
		btube(IRON, [(x, 0, z), (x, LEN, z)], 0.035 if a > 0 else 0.05, seg=6)
x, z = arch_xz(math.pi / 2)
btube(IRON, [(0, 0, z + 0.02), (0, LEN, z + 0.02)], 0.06, seg=8)
for s in (1, -1):
	for zz in (1.45, 2.1):
		btube(IRON, [(s * W, 0, zz), (s * W, LEN, zz)], 0.02, seg=6)
	for y in ribs_y[:-1]:
		for f in (1 / 3, 2 / 3):
			btube(IRON, [(s * W, y + BAY * f, SILL), (s * W, y + BAY * f, WALLH)], 0.014, seg=5)

# roof and wall glass (very faint, for sheen)
bm = bm_for(GLASS)
NA = 40
AP = [arch_xz(math.pi * k / NA, 0.01) for k in range(NA + 1)]
# (no roof glass: its reflections of the glowing brew read as blobs in the sky)
bm = bm_for(GLASS_SIDE)
for s in (1, -1):
	vs = [bm.verts.new((s * (W - 0.01), 0, SILL)), bm.verts.new((s * (W - 0.01), LEN, SILL)), bm.verts.new((s * (W - 0.01), LEN, WALLH)), bm.verts.new((s * (W - 0.01), 0, WALLH))]
	bm.faces.new(vs)
# end wall glass: eave rectangle + arch fan
bm = bm_for(GLASS)
ye = LEN - 0.01
vs = [bm.verts.new((-W, ye, SILL)), bm.verts.new((W, ye, SILL)), bm.verts.new((W, ye, WALLH)), bm.verts.new((-W, ye, WALLH))]
bm.faces.new(vs)
c = bm.verts.new((0, ye, WALLH))
arc = [bm.verts.new((arch_xz(math.pi * k / NA)[0], ye, arch_xz(math.pi * k / NA)[1])) for k in range(NA + 1)]
for k in range(NA):
	bm.faces.new((c, arc[k], arc[k + 1]))

# end wall frame: mullions, transom, fanlight
yE = LEN
for xm in (-2.4, -1.2, 1.2, 2.4):
	top = WALLH + ARCH * math.sin(math.acos(xm / W))
	btube(IRON, [(xm, yE, SILL), (xm, yE, top)], 0.03, seg=6)
btube(IRON, [(0, yE, SILL), (0, yE, WALLH)], 0.035, seg=6)
btube(IRON, [(-W, yE, WALLH), (W, yE, WALLH)], 0.035, seg=6)
btube(IRON, [(-W, yE, 1.5), (W, yE, 1.5)], 0.02, seg=6)
for k in range(1, 12):
	a = math.pi * k / 12
	x, z = arch_xz(a)
	btube(IRON, [(0.55 * math.cos(a), yE, WALLH + 0.55 * math.sin(a)), (x, yE, z)], 0.018, seg=5)
semi = [(0.55 * math.cos(math.pi * k / 20), yE, WALLH + 0.55 * math.sin(math.pi * k / 20)) for k in range(21)]
btube(IRON, semi, 0.025, seg=6)
semi2 = [(1.6 * math.cos(math.pi * k / 30), yE, WALLH + 1.45 * math.sin(math.pi * k / 30)) for k in range(31)]
btube(IRON, semi2, 0.02, seg=6)

# ------------------------------------------------------------------ plants


def herb(base, seed, height=0.4, kind=None):
	rr = random.Random(seed)
	kind = kind or rr.choice(["spike", "ball", "bush", "bush", "tall", "rosette"])
	base = Vector(base)
	lm = rr.choice(GREENS)
	if kind == "rosette":
		for i in range(14):
			yaw = i * 2.4 + rr.uniform(-0.2, 0.2)
			pitch = rr.uniform(0.25, 0.9)
			d = Vector((math.cos(yaw) * math.cos(pitch), math.sin(yaw) * math.cos(pitch), math.sin(pitch)))
			bleaf(lm, base, d, height * rr.uniform(0.5, 0.8), height * 0.16, curl=0.05, droop=0.35)
		return
	stems = rr.randint(4, 7) if kind != "tall" else rr.randint(2, 4)
	for si in range(stems):
		h = height * rr.uniform(0.6, 1.0) * (1.6 if kind == "tall" else 1.0)
		lean = Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), 0)) * 0.35 * height
		pts = [base + lean * (t / 6) ** 1.4 + Vector((0, 0, h * t / 6)) for t in range(7)]
		btube(STEM, pts, 0.008, 0.004, seg=5)
		ph = rr.uniform(0, 6.28)
		ll = height * (0.32 if kind != "tall" else 0.22)
		for n in range(1, 6):
			for sd in (0, 1):
				yaw = ph + n * 1.6 + sd * math.pi
				d = Vector((math.cos(yaw), math.sin(yaw), 0.35))
				bleaf(lm, pts[n], d, ll * (1.1 - 0.12 * n), ll * 0.32, curl=0.08, droop=0.25)
		top = pts[-1]
		if kind == "spike":
			fm = rr.choice([FL_LAV, FL_LAV, FL_WHITE])
			for f in range(8):
				bball(fm, top + Vector((0, 0, 0.016 * f)), 0.016 - f * 0.0012, sub=1)
		elif kind == "ball":
			fm = rr.choice([FL_YEL, FL_WHITE, FL_ROSE])
			bball(fm, top + Vector((0, 0, 0.015)), 0.03, sub=1, scale=(1, 1, 0.6))


def fern(base, seed, size=1.0, fronds=11, up=0.75):
	rr = random.Random(seed)
	base = Vector(base)
	for f in range(fronds):
		yaw = 2 * math.pi * f / fronds + rr.uniform(-0.25, 0.25)
		pitch = up + rr.uniform(-0.25, 0.2)
		d = Vector((math.cos(yaw) * math.cos(pitch), math.sin(yaw) * math.cos(pitch), math.sin(pitch)))
		ln = size * rr.uniform(0.75, 1.05)
		pts = curve(base, d, ln, 14, gravity=1.7)
		btube(STEM, pts, 0.008 * size, 0.002, seg=5)
		for k in range(1, 14):
			t = k / 14
			pl = ln * 0.2 * math.sin(math.pi * (0.15 + 0.85 * t)) * (1 - 0.4 * t)
			tan = (pts[k + 1] - pts[k - 1]).normalized()
			_, sd, nn = frame(tan)
			for sgn in (1, -1):
				dd = (sd * sgn + tan * 0.35).normalized()
				bleaf(G_FERN, pts[k], dd, pl, pl * 0.22, curl=0.05, droop=0.4, rows=5, shape=0.6)


def palm(base, seed, height=2.2, fronds=9, size=1.5):
	rr = random.Random(seed)
	base = Vector(base)
	tops = []
	for stem in range(3):
		off = Vector((rr.uniform(-0.12, 0.12), rr.uniform(-0.12, 0.12), 0))
		h = height * rr.uniform(0.7, 1.0)
		lean = Vector((rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), 0))
		pts = [base + off + lean * (t / 6) ** 2 + Vector((0, 0, h * t / 6)) for t in range(7)]
		btube(TRUNK, pts, 0.05, 0.03, seg=8)
		top = pts[-1]
		for f in range(fronds):
			yaw = 2 * math.pi * f / fronds + rr.uniform(-0.3, 0.3)
			pitch = rr.uniform(0.35, 1.1)
			d = Vector((math.cos(yaw) * math.cos(pitch), math.sin(yaw) * math.cos(pitch), math.sin(pitch)))
			ln = size * rr.uniform(0.75, 1.0)
			pts2 = curve(top, d, ln, 16, gravity=1.4)
			btube(STEM, pts2, 0.012, 0.003, seg=5)
			for k in range(2, 16):
				t = k / 16
				pl = ln * 0.32 * math.sin(math.pi * (0.1 + 0.9 * t)) ** 0.7
				tan = (pts2[k + 1] - pts2[k - 1]).normalized()
				_, sd, nn = frame(tan)
				for sgn in (1, -1):
					dd = (sd * sgn * 0.8 + tan * 0.5 + Vector((0, 0, -0.25))).normalized()
					bleaf(G_PALM, pts2[k], dd, pl, pl * 0.07, curl=0.0, droop=0.5, rows=5, shape=0.5)


def ivy_strand(start, rr, length=1.2, drop=True, mat=None):
	mat = mat or G_IVY
	d = Vector((rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), -1 if drop else 1))
	pts = curve(start, d, length, 10, gravity=0.0, wiggle=0.25, rr=rr)
	btube(STEM, pts, 0.004, 0.002, seg=4)
	for p in pts[1:]:
		for _ in range(2):
			yaw = rr.uniform(0, 6.28)
			bleaf(mat, p, (math.cos(yaw), math.sin(yaw), rr.uniform(-0.6, 0.3)), rr.uniform(0.05, 0.08), 0.035, curl=0.05, droop=0.2, rows=5, shape=0.5)


def vine_on_rib(y, side, t_end, seed):
	"""Leaves climbing a rib from the sill up the arch to angle t_end."""
	rr = random.Random(seed)
	path = [(side * (W - 0.06), y, z) for z in [SILL + i * 0.2 for i in range(int((WALLH - SILL) / 0.2) + 1)]]
	a0 = 0.0 if side > 0 else math.pi
	for k in range(1, 30):
		a = (a0 + (k / 30) * t_end * (1 if side > 0 else -1))
		x, z = arch_xz(a, 0.07)
		path.append((x, y, z))
	for i, p in enumerate(path):
		p = Vector(p)
		for _ in range(4):
			yaw = rr.uniform(0, 6.28)
			off = Vector((rr.uniform(-0.08, 0.08), rr.uniform(-0.12, 0.12), rr.uniform(-0.08, 0.08)))
			bleaf(G_IVY if rr.random() < 0.6 else G_MID, p + off, (math.cos(yaw), math.sin(yaw), rr.uniform(-0.8, 0.2)), rr.uniform(0.07, 0.12), 0.05, curl=0.06, droop=0.3, rows=5, shape=0.6)
		if rr.random() < 0.18 and p.z > WALLH:
			ivy_strand(p, rr, length=rr.uniform(0.4, 1.1))
	btube(STEM, path, 0.01, 0.005, seg=5)


def tpot(loc, r=0.1, h=0.12, mat=None):
	return L.pot(loc, mat or RR.choice([TERRA, TERRA, TERRA2, TERRA_OLD]), r=r, h=h, soil_mat=SOIL)


# ------------------------------------------------------------------ left: tiered staging
Y0, Y1 = 1.4, 10.0
steps = [(-1.6, 0.72, 0.5), (-2.2, 1.06, 0.5), (-2.8, 1.40, 0.5)]
for xc, z, dep in steps:
	for k in range(4):
		L.box((dep / 4 - 0.02, Y1 - Y0, 0.03), (xc - dep / 2 + dep / 8 + k * dep / 4, (Y0 + Y1) / 2, z - 0.015), WOOD_W, name="slat")
	for y in [Y0 + 0.05, Y0 + (Y1 - Y0) / 3, Y0 + 2 * (Y1 - Y0) / 3, Y1 - 0.05]:
		L.box((0.04, 0.04, z), (xc - dep / 2 + 0.03, y, z / 2), WOOD_W, name="leg")
	L.box((0.03, Y1 - Y0, 0.08), (xc - dep / 2 + 0.03 + 0.0, (Y0 + Y1) / 2, z - 0.06), WOOD_W, name="rail")
L.box((0.04, Y1 - Y0, 0.08), (-1.35, (Y0 + Y1) / 2, 0.66), WOOD_W, name="front")
pid = 0
for si, (xc, z, dep) in enumerate(steps):
	y = Y0 + 0.22
	while y < Y1 - 0.15:
		r = RR.uniform(0.085, 0.12)
		top = tpot((xc + RR.uniform(-0.05, 0.05), y, z), r=r, h=r * 1.15)
		herb(top, 100 + pid, height=RR.uniform(0.28, 0.45))
		pid += 1
		y += 2 * r + RR.uniform(0.04, 0.1)
# under the staging: stacked pots, a sack, a crate
for i, y in enumerate([2.2, 4.6, 7.4]):
	for k in range(5):
		L.pot((-2.2, y, k * 0.06), TERRA_OLD, r=0.13, h=0.16)
L.lathe([(0, 0), (0.25, 0), (0.3, 0.2), (0.24, 0.45), (0.12, 0.55), (0, 0.56)], (-2.6, 5.8, 0), WOOD_W, name="sack")
L.box((0.5, 0.4, 0.3), (-2.0, 8.6, 0.15), WOOD, round_=0.01, name="crate")
for k in range(6):
	L.sphere(0.07, (-2.1 + RR.uniform(-0.15, 0.15), 8.6 + RR.uniform(-0.12, 0.12), 0.33), FL_YEL, name="bulb")

# left far: potting bench with jar shelves against the end
PBX = -2.4
L.box((1.4, 0.8, 0.06), (PBX, 11.6, 0.92), WOOD, name="bench_top")
for dx in (-0.65, 0.65):
	for dy in (-0.35, 0.35):
		L.box((0.06, 0.06, 0.92), (PBX + dx, 11.6 + dy, 0.46), WOOD, name="bench_leg")
L.box((1.4, 0.8, 0.03), (PBX, 11.6, 0.25), WOOD, name="bench_shelf")
for zz in (1.45, 1.9):
	L.box((1.4, 0.3, 0.03), (PBX, 11.95, zz), WOOD, name="jar_shelf")
for dx in (-0.68, 0.68):
	L.box((0.04, 0.3, 1.1), (PBX + dx, 11.95, 1.5), WOOD, name="shelf_side")
for zz in (1.465, 1.915):
	x = PBX - 0.6
	while x < PBX + 0.62:
		r = RR.uniform(0.05, 0.075)
		h = RR.uniform(0.14, 0.26)
		L.jar((x, 11.95, zz), JARGLASS, fill_mat=RR.choice([SOIL, FL_YEL, G_SAGE, TERRA, FL_LAV, POT_AMBER, PAPER]), cork_mat=CORK, label_mat=LABEL, r=r, h=h, neck=0.85)
		x += 2 * r + 0.035
# seed trays on the bench
for k, dx in enumerate((-0.4, 0.15)):
	L.box((0.45, 0.32, 0.06), (PBX + dx, 11.5, 0.98), WOOD, name="tray")
	L.box((0.42, 0.29, 0.02), (PBX + dx, 11.5, 1.005), SOIL, name="tray_soil")
	for i in range(6):
		for j in range(4):
			p = Vector((PBX + dx - 0.18 + i * 0.072, 11.5 - 0.11 + j * 0.073, 1.015))
			for sgn in (1, -1):
				bleaf(G_FRESH, p + Vector((0, 0, 0.03)), (sgn, 0.2, 0.5), 0.03, 0.015, curl=0.1)
			btube(STEM, [p, p + Vector((0, 0, 0.03))], 0.002, seg=4)
# hanging drying herbs from a rail above the bench
btube(IRON, [(PBX - 0.7, 11.3, 2.45), (PBX + 0.7, 11.3, 2.45)], 0.015)
for k in range(6):
	x = PBX - 0.55 + k * 0.22
	rr = random.Random(400 + k)
	btube(STEM, [(x, 11.3, 2.45), (x, 11.3, 2.3)], 0.004, seg=4)
	for s_ in range(9):
		yaw = rr.uniform(0, 6.28)
		d = Vector((0.25 * math.cos(yaw), 0.25 * math.sin(yaw), -1))
		pts = curve((x, 11.3, 2.3), d, rr.uniform(0.25, 0.38), 5, gravity=0.0)
		btube(STEM, pts, 0.004, 0.002, seg=4)
		for p in pts[1:]:
			bleaf(rr.choice([G_SAGE, G_MID]), p, (math.cos(yaw), math.sin(yaw), -0.6), 0.05, 0.02, droop=0.2, rows=5)
	if k % 2 == 0:
		for s_ in range(5):
			bball(FL_LAV, (x + rr.uniform(-0.05, 0.05), 11.3 + rr.uniform(-0.05, 0.05), 1.95 + rr.uniform(0, 0.05)), 0.02)
# a watering can at the near end of the aisle (left)
WC = Vector((-0.75, 2.4, 0))
L.cyl(0.13, 0.26, tuple(WC), BRASS, seg=32, name="can")
L.cyl(0.135, 0.015, tuple(WC + Vector((0, 0, 0.255))), BRASS, seg=32, name="can_rim")
btube(BRASS, [WC + Vector((0.08, 0.05, 0.05)), WC + Vector((0.28, 0.25, 0.25)), WC + Vector((0.38, 0.35, 0.38))], 0.022, 0.014)
L.cyl(0.02, 0.06, tuple(WC + Vector((0.38, 0.35, 0.37))), BRASS, r2=0.05, rot=(-0.6, 0.6, 0), name="rose")
btube(BRASS, [WC + Vector((-0.1, -0.1, 0.12)), WC + Vector((-0.17, -0.17, 0.3)), WC + Vector((-0.05, -0.05, 0.42)), WC + Vector((0.06, 0.06, 0.3))], 0.012)

# ------------------------------------------------------------------ right: chair, table, still, bench
# peacock chair, front right, turned toward the aisle
CH = Vector((1.85, 2.5, 0))
chair = []
chair.append(L.lathe([(0, 0), (0.32, 0), (0.18, 0.12), (0.12, 0.25), (0.2, 0.36), (0.32, 0.42), (0, 0.42)], tuple(CH), WICKER, name="chair_base"))
chair.append(L.cyl(0.36, 0.06, tuple(CH + Vector((0, 0, 0.42))), WICKER, name="chair_seat"))
chair.append(L.cyl(0.33, 0.05, tuple(CH + Vector((0, 0, 0.48))), L.lit("e9dcc4", rough=0.9, name="cushion"), name="cushion"))
# fan back: radiating rods and two arcs, behind the seat (toward +x)
fan_c = CH + Vector((0.28, 0, 0.5))
for k in range(15):
	a = math.pi * (0.08 + 0.84 * k / 14)
	tip = fan_c + Vector((0.15, -0.85 * math.cos(a) * 0.9, 1.1 * math.sin(a)))
	btube(WICKER, [fan_c, tip], 0.014, 0.012, seg=5)
for rad in (0.45, 0.8, 1.0):
	arc = [fan_c + Vector((0.15 * rad, -rad * 0.85 * math.cos(math.pi * (0.06 + 0.88 * k / 24)) * 0.9, rad * 1.1 * math.sin(math.pi * (0.06 + 0.88 * k / 24)))) for k in range(25)]
	btube(WICKER, arc, 0.022 if rad == 1.0 else 0.012, seg=6)
for sgn in (1, -1):
	btube(WICKER, [CH + Vector((0.25, sgn * 0.35, 0.5)), CH + Vector((-0.05, sgn * 0.4, 0.72)), CH + Vector((-0.3, sgn * 0.3, 0.55))], 0.03, seg=8)
# side table with a teacup and a book
ST = Vector((1.55, 1.55, 0))
L.cyl(0.25, 0.03, tuple(ST + Vector((0, 0, 0.62))), MARBLE, seg=40, name="side_top")
btube(IRON, [ST, ST + Vector((0, 0, 0.62))], 0.025, seg=8)
for k in range(3):
	a = 2 * math.pi * k / 3 + 0.5
	btube(IRON, [ST + Vector((0, 0, 0.18)), ST + Vector((0.18 * math.cos(a), 0.18 * math.sin(a), 0.05)), ST + Vector((0.24 * math.cos(a), 0.24 * math.sin(a), 0))], 0.015, seg=6)
L.lathe([(0, 0), (0.03, 0), (0.045, 0.05), (0.05, 0.06), (0.04, 0.06), (0, 0.055)], tuple(ST + Vector((0.05, 0.05, 0.65))), CHINA, name="cup")
L.cyl(0.07, 0.008, tuple(ST + Vector((0.05, 0.05, 0.65))), CHINA, name="saucer")
L.box((0.22, 0.3, 0.05), tuple(ST + Vector((-0.08, -0.07, 0.675))), L.lit("5a3a2c", rough=0.6, name="book_brown"), rot=(0, 0, 0.3), name="book")
# fern on a pedestal behind the chair
L.lathe([(0, 0), (0.18, 0), (0.12, 0.08), (0.07, 0.15), (0.07, 0.8), (0.14, 0.88), (0.16, 0.92), (0, 0.92)], (2.95, 3.4, 0), IRON, name="pedestal")
top = L.pot((2.95, 3.4, 0.92), TERRA, r=0.2, h=0.24, soil_mat=SOIL)
fern(top, 51, size=0.85, fronds=13, up=0.7)

# worktable: wrought-iron frame, marble top
TX, TY0, TY1, TZ = 1.85, 4.2, 6.2, 0.9
L.box((0.85, TY1 - TY0, 0.05), (TX, (TY0 + TY1) / 2, TZ), MARBLE, round_=0.008, name="table_top")
for dx in (-0.36, 0.36):
	for yy in (TY0 + 0.08, TY1 - 0.08):
		btube(IRON_DK, [(TX + dx, yy, 0), (TX + dx * 0.95, yy, 0.45), (TX + dx, yy, TZ - 0.03)], 0.022, seg=8)
	btube(IRON_DK, [(TX + dx, TY0 + 0.08, 0.25), (TX + dx, TY1 - 0.08, 0.25)], 0.012, seg=6)
	# scrolls under the top
	for yy in (TY0 + 0.3, (TY0 + TY1) / 2, TY1 - 0.3):
		sc = [(TX + dx, yy + 0.12 * math.cos(2 * math.pi * k / 14) * (1 - k / 28), TZ - 0.15 + 0.1 * math.sin(2 * math.pi * k / 14) * (1 - k / 28)) for k in range(15)]
		btube(IRON_DK, sc, 0.008, seg=5)
# cloches over seedlings
for k, yy in enumerate((4.45, 4.85)):
	p = Vector((TX - 0.18 + 0.08 * k, yy, TZ + 0.025))
	L.cyl(0.08, 0.06, tuple(p), TERRA, r2=0.1, name="seedpot")
	herb(p + Vector((0, 0, 0.055)), 900 + k, height=0.12, kind="bush")
	L.lathe([(0, 0.0), (0.14, 0.0), (0.14, 0.02), (0.135, 0.15), (0.11, 0.24), (0.06, 0.28), (0.0, 0.29)], tuple(p), CLOCHE, name="cloche")
	L.sphere(0.02, tuple(p + Vector((0, 0, 0.305))), CLOCHE, name="cloche_knob")
p = Vector((TX + 0.18, 4.6, TZ + 0.025))
L.lathe([(0, 0.0), (0.12, 0.0), (0.12, 0.02), (0.115, 0.13), (0.09, 0.2), (0.0, 0.24)], tuple(p), CLOCHE, name="cloche")
herb(p, 905, height=0.1, kind="rosette")
# mortar and pestle
L.lathe([(0, 0), (0.08, 0), (0.1, 0.03), (0.11, 0.09), (0.09, 0.1), (0.07, 0.04), (0, 0.035)], (TX + 0.2, 5.15, TZ + 0.025), MARBLE, name="mortar")
btube(WOOD, [(TX + 0.2, 5.15, TZ + 0.08), (TX + 0.28, 5.1, TZ + 0.22)], 0.015, 0.02)
# brass scales
SC = Vector((TX - 0.15, 5.35, TZ + 0.025))
L.cyl(0.08, 0.02, tuple(SC), BRASS, name="scale_base")
btube(BRASS, [SC, SC + Vector((0, 0, 0.35))], 0.01)
btube(BRASS, [SC + Vector((0, -0.2, 0.33)), SC + Vector((0, 0.2, 0.33))], 0.007)
for sgn in (-1, 1):
	pan = SC + Vector((0, sgn * 0.2, 0.12))
	L.lathe([(0, 0), (0.07, 0.005), (0.075, 0.025), (0, 0.015)], tuple(pan), BRASS, name="pan")
	for a in range(3):
		ang = 2 * math.pi * a / 3
		btube(BRASS, [pan + Vector((0.065 * math.cos(ang), 0.065 * math.sin(ang), 0.02)), SC + Vector((0, sgn * 0.2, 0.33))], 0.002, seg=4)
for k in range(3):
	bball(FL_ROSE, SC + Vector((0.02 * k, -0.2, 0.15)), 0.018)
# open herbal
HB = Vector((TX + 0.12, 5.7, TZ + 0.03))
for sgn in (-1, 1):
	L.box((0.2, 0.28, 0.02), tuple(HB + Vector((0, sgn * 0.105, 0.0))), L.lit("6b3d2a", rough=0.6, name="book_cover"), rot=(sgn * 0.08, 0, 0.0), name="cover")
	L.box((0.18, 0.26, 0.03), tuple(HB + Vector((0, sgn * 0.1, 0.02))), PAPER, rot=(sgn * 0.12, 0, 0), name="pages")
# potion bottles and jars
for k in range(5):
	yy = 5.95 + 0.0 * k
	L.bottle((TX - 0.28 + k * 0.13, 6.02, TZ + 0.025), JARGLASS, POTIONS[k % 4], CORK, s=0.38)
L.jar((TX - 0.3, 5.75, TZ + 0.025), JARGLASS, fill_mat=G_SAGE, cork_mat=CORK, label_mat=LABEL, r=0.07, h=0.2)
L.jar((TX - 0.32, 5.55, TZ + 0.025), JARGLASS, fill_mat=FL_LAV, cork_mat=CORK, label_mat=LABEL, r=0.06, h=0.16)
# a bunch of cut herbs on the table
for k in range(7):
	rr = random.Random(700 + k)
	a = Vector((TX + 0.05, 4.95, TZ + 0.035))
	b = a + Vector((rr.uniform(-0.25, -0.15), rr.uniform(-0.1, 0.1), 0.0))
	btube(STEM, [a, b], 0.004, seg=4)
	for t in (0.3, 0.6, 0.9):
		bleaf(G_MID, a.lerp(b, t), (rr.uniform(-1, 0), rr.uniform(-1, 1), 0.2), 0.05, 0.02, rows=5)
# potted plants under the table
for k, yy in enumerate((4.5, 5.3, 5.9)):
	top = tpot((TX + 0.1 * (k - 1), yy, 0), r=0.13, h=0.15)
	herb(top, 950 + k, height=0.35, kind="bush")

# a lemon tree in a big pot against the right wall
def citrus(base, seed, r=0.55):
	rr = random.Random(seed)
	base = Vector(base)
	btube(TRUNK, [base, base + Vector((0.02, 0, 0.6)), base + Vector((0, 0.03, 0.95))], 0.03, 0.02)
	c = base + Vector((0, 0, 0.95 + r * 0.7))
	for i in range(240):
		u = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1) * 0.8)).normalized()
		p = c + u * r * rr.uniform(0.7, 1.0)
		d = (u + Vector((rr.uniform(-0.5, 0.5), rr.uniform(-0.5, 0.5), 0.2))).normalized()
		bleaf(G_DEEP if rr.random() < 0.6 else G_MID, p, d, 0.11, 0.045, curl=0.06, droop=0.2, rows=5)
	for i in range(14):
		u = Vector((rr.gauss(0, 1), rr.gauss(0, 1), rr.gauss(0, 1) * 0.6 - 0.3)).normalized()
		bball(LEMON, c + u * r * 0.95, 0.045, sub=2, scale=(1, 1, 1.2))


L.lathe([(0, 0), (0.22, 0), (0.28, 0.05), (0.33, 0.55), (0.38, 0.6), (0.38, 0.66), (0, 0.62)], (3.0, 5.2, 0), TERRA, name="urn")
L.cyl(0.33, 0.02, (3.0, 5.2, 0.6), SOIL, name="urn_soil")
citrus((3.0, 5.2, 0.6), 61)

# copper still on a brick furnace
SX, SY = 1.95, 8.4
L.box((0.8, 0.8, 0.62), (SX, SY, 0.31), BRICK, round_=0.01, name="furnace")
L.box((0.22, 0.02, 0.16), (SX - 0.2, SY - 0.41, 0.2), GLOW, name="furnace_mouth")
L.point((SX - 0.2, SY - 0.5, 0.22), energy=15, color="ff8a3a", radius=0.08)
L.lathe([(0, 0), (0.3, 0.02), (0.38, 0.15), (0.38, 0.35), (0.3, 0.5), (0.12, 0.58), (0.1, 0.62), (0, 0.62)], (SX, SY, 0.62), COPPER, name="still_pot")
L.lathe([(0, 0), (0.1, 0), (0.18, 0.1), (0.2, 0.22), (0.16, 0.34), (0.06, 0.4), (0, 0.41)], (SX, SY, 1.24), COPPER, name="still_helmet")
btube(BRASS, [(SX, SY, 1.22), (SX, SY, 1.26)], 0.11, seg=16)
neck = [(SX + 0.12, SY + 0.05, 1.55), (SX + 0.35, SY + 0.15, 1.6), (SX + 0.65, SY + 0.3, 1.45), (SX + 0.95, SY + 0.42, 1.2)]
btube(COPPER, neck, 0.05, 0.025, seg=10)
# condenser barrel with a coil peeking out
CB = Vector((SX + 1.05, SY + 0.45, 0))
L.cyl(0.26, 1.15, tuple(CB), WOOD, seg=32, name="barrel")
for zz in (0.15, 0.55, 1.0):
	L.cyl(0.265, 0.04, tuple(CB + Vector((0, 0, zz))), IRON_DK, seg=32, name="hoop")
coil = [CB + Vector((0.2 * math.cos(k * 0.5), 0.2 * math.sin(k * 0.5), 1.2 - k * 0.008)) for k in range(26)]
btube(COPPER, coil, 0.015, seg=6)
btube(COPPER, [CB + Vector((-0.2, -0.15, 0.25)), CB + Vector((-0.42, -0.35, 0.22)), CB + Vector((-0.5, -0.42, 0.12))], 0.012)
# receiver flask on the floor with rose distillate
RF = CB + Vector((-0.55, -0.48, 0))
L.lathe([(0, 0), (0.12, 0), (0.15, 0.08), (0.12, 0.18), (0.035, 0.24), (0.03, 0.34), (0, 0.34)], tuple(RF), JARGLASS, name="receiver")
L.lathe([(0, 0), (0.12, 0), (0.14, 0.08), (0.1, 0.13), (0, 0.13)], tuple(RF + Vector((0, 0, 0.01))), POT_ROSE, name="distillate")

# right far: bench with seed trays, pots, ferns under
RBX = 2.5
L.box((1.2, 3.6, 0.05), (RBX, 11.3, 0.85), WOOD_W, name="rbench")
for dy in (-1.7, 0, 1.7):
	for dx in (-0.55, 0.55):
		L.box((0.05, 0.05, 0.85), (RBX + dx, 11.3 + dy, 0.425), WOOD_W, name="rbleg")
for k in range(9):
	r = RR.uniform(0.09, 0.13)
	top = tpot((RBX + RR.uniform(-0.35, 0.35), 9.7 + k * 0.38, 0.875), r=r, h=r * 1.15)
	herb(top, 300 + k, height=RR.uniform(0.3, 0.5))
for k in range(4):
	fern((RBX + RR.uniform(-0.3, 0.3), 9.9 + k * 0.85, 0.1), 600 + k, size=0.55, fronds=9, up=0.8)
	L.pot((RBX + RR.uniform(-0.3, 0.3), 9.9 + k * 0.85, 0), TERRA_OLD, r=0.14, h=0.12)

# ------------------------------------------------------------------ the end of the aisle: stove and cauldron
SV = Vector((0, 7.4, 0))
for k in range(3):
	a = 2 * math.pi * k / 3 + math.pi / 2
	btube(IRON_DK, [SV + Vector((0.18 * math.cos(a), 0.18 * math.sin(a), 0.25)), SV + Vector((0.3 * math.cos(a), 0.3 * math.sin(a), 0))], 0.03, seg=6)
L.lathe([(0, 0), (0.26, 0), (0.3, 0.06), (0.3, 0.1), (0.26, 0.12), (0.28, 0.45), (0.26, 0.6), (0.32, 0.64), (0.32, 0.7), (0, 0.7)], tuple(SV + Vector((0, 0, 0.22))), IRON_DK, name="stove")
L.box((0.2, 0.02, 0.16), tuple(SV + Vector((0, -0.285, 0.5))), GLOW, name="stove_door")
L.point(tuple(SV + Vector((0, -0.45, 0.5))), energy=25, color="ff8a3a", radius=0.1)
btube(BRASS, [SV + Vector((-0.31, 0, 0.8)), SV + Vector((-0.33, -0.33, 0.8)), SV + Vector((0, -0.34, 0.8)), SV + Vector((0.33, -0.33, 0.8)), SV + Vector((0.31, 0, 0.8))], 0.012, seg=6)
CS = 0.68
brew_c = L.cauldron(tuple(SV + Vector((0, 0, 0.92))), IRON_DK, BREW, s=CS, legs=False)
L.point((brew_c[0], brew_c[1], brew_c[2] + 0.25), energy=30, color="ff6f9a", radius=0.3)
# stovepipe: up then back to the end wall
btube(IRON_DK, [SV + Vector((0.12, 0.28, 0.85)), SV + Vector((0.12, 0.3, 3.0)), SV + Vector((0.12, 0.9, 3.5)), (0.12, LEN + 0.3, 3.5)], 0.075, seg=12)
# steam over the cauldron
st = L.sphere(1.0, (brew_c[0], brew_c[1], brew_c[2] + 0.75), steam_mat(), scale=(0.5, 0.5, 0.9), sub=2, name="steam")
rb = random.Random(88)
for k in range(14):
	a = rb.uniform(0, 6.28)
	rad = rb.uniform(0.05, 0.3)
	bball(BREW, (brew_c[0] + rad * math.cos(a), brew_c[1] + rad * math.sin(a), brew_c[2] + rb.uniform(-0.01, 0.03)), rb.uniform(0.02, 0.05), sub=2, scale=(1, 1, 0.6))
# around the stove: a basket of fresh-cut herbs, a log pile, a stool
BK = Vector((-0.62, 6.9, 0))
L.lathe([(0, 0), (0.18, 0), (0.24, 0.18), (0.25, 0.2), (0.22, 0.2), (0, 0.04)], tuple(BK), WICKER, name="basket")
btube(WICKER, [BK + Vector((-0.2, 0, 0.2)), BK + Vector((0, 0, 0.42)), BK + Vector((0.2, 0, 0.2))], 0.012)
herb(BK + Vector((0, 0, 0.12)), 777, height=0.25, kind="bush")
for k in range(7):
	L.cyl(0.05, 0.45, (0.62 + (k % 3) * 0.1, 7.0, 0.05 + (k // 3) * 0.095), WOOD, seg=12, rot=(math.pi / 2, 0, 0.0), name="log")

# end: a big kentia palm in an urn, palms in the corners, citrus by the stove
L.lathe([(0, 0), (0.3, 0), (0.25, 0.12), (0.4, 0.3), (0.45, 0.72), (0.5, 0.78), (0.5, 0.86), (0, 0.82)], (0, 13.6, 0), TERRA, name="big_urn")
L.cyl(0.43, 0.02, (0, 13.6, 0.8), SOIL, name="urn_soil")
palm((0, 13.6, 0.8), 71, height=1.7, fronds=8, size=1.8)
for s in (-1, 1):
	L.lathe([(0, 0), (0.25, 0), (0.33, 0.5), (0.37, 0.55), (0, 0.52)], (s * 2.7, 14.0, 0), TERRA2, name="corner_pot")
	palm((s * 2.7, 14.0, 0.52), 80 + s, height=1.4, fronds=7, size=1.5)
L.lathe([(0, 0), (0.18, 0), (0.24, 0.42), (0.28, 0.46), (0, 0.44)], (-1.3, 12.4, 0), TERRA, name="pot_citrus")
citrus((-1.3, 12.4, 0.44), 62, r=0.42)
L.lathe([(0, 0), (0.18, 0), (0.24, 0.42), (0.28, 0.46), (0, 0.44)], (1.3, 12.6, 0), TERRA, name="pot_citrus2")
citrus((1.3, 12.6, 0.44), 63, r=0.42)

# ------------------------------------------------------------------ vines, hanging baskets, foreground framing
for k, y in enumerate([2.5, 5.0, 7.5, 10.0, 12.5]):
	for s in (-1, 1):
		vine_on_rib(y, s, RR.uniform(0.5, 1.2) if k % 2 == 0 else RR.uniform(0.3, 0.7), 200 + k * 2 + (s > 0))
for y in (3.75, 7.5):
	for s in (-1, 1):
		zt = WALLH + ARCH * math.sin(math.acos(1.25 / W))
		hb = Vector((s * 1.25, y, 3.35))
		for a in range(3):
			ang = 2 * math.pi * a / 3
			btube(IRON_DK, [(s * 1.25, y, zt), hb + Vector((0.2 * math.cos(ang), 0.2 * math.sin(ang), 0.15))], 0.004, seg=4)
		L.lathe([(0, 0), (0.12, 0.0), (0.2, 0.08), (0.24, 0.18), (0.25, 0.2), (0, 0.18)], tuple(hb), WICKER, name="hbasket")
		rr = random.Random(int(y * 10) + s)
		fern(hb + Vector((0, 0, 0.18)), int(y * 10) + s + 1000, size=0.7, fronds=12, up=0.35)
		for k in range(9):
			ang = rr.uniform(0, 6.28)
			ivy_strand(hb + Vector((0.2 * math.cos(ang), 0.2 * math.sin(ang), 0.18)), rr, length=rr.uniform(0.5, 1.3))
# foreground ferns on low stands near the camera (left and right)
for s in (-1, 1):
	base = Vector((s * 1.2, 1.7, 0))
	L.lathe([(0, 0), (0.2, 0), (0.12, 0.1), (0.09, 0.8), (0.18, 0.86), (0, 0.86)], tuple(base), IRON, name="fg_stand")
	top = L.pot(tuple(base + Vector((0, 0, 0.86))), TERRA, r=0.2, h=0.24, soil_mat=SOIL)
	fern(top, 31 + s, size=1.0, fronds=14, up=0.6)

flush()

# ------------------------------------------------------------------ light, camera, render
L.camera((0, -0.4, 1.58), (0, 14, 1.58), lens=17, shift=(0.0, 0.1))
L.world("cfe2ee", strength=0.5)
wnt = bpy.context.scene.world.node_tree
sky = wnt.nodes.new("ShaderNodeTexSky")
sky.sky_type = "NISHITA"
sky.sun_disc = False
sky.sun_elevation = math.radians(40)
sky.sun_rotation = math.radians(120)
sky.altitude = 200
sky.air_density = 1.4
sky.dust_density = 2.5
skymix = wnt.nodes.new("ShaderNodeMix")
skymix.data_type = "RGBA"
skymix.inputs["Factor"].default_value = 0.45
wnt.links.new(sky.outputs["Color"], skymix.inputs[6])
skymix.inputs[7].default_value = L.lin("dbe9ee")
wnt.links.new(skymix.outputs[2], wnt.nodes["Background"].inputs["Color"])
wnt.nodes["Background"].inputs["Strength"].default_value = 0.3
# the sky looks bright to the eye but lights the room less, so the sun reads
bg_cam = wnt.nodes.new("ShaderNodeBackground")
bg_cam.inputs["Strength"].default_value = 0.95
wnt.links.new(skymix.outputs[2], bg_cam.inputs["Color"])
lp = wnt.nodes.new("ShaderNodeLightPath")
smx = wnt.nodes.new("ShaderNodeMixShader")
wnt.links.new(lp.outputs["Is Camera Ray"], smx.inputs["Fac"])
wnt.links.new(wnt.nodes["Background"].outputs[0], smx.inputs[1])
wnt.links.new(bg_cam.outputs[0], smx.inputs[2])
wnt.links.new(smx.outputs[0], wnt.nodes["World Output"].inputs["Surface"])
L.sun((0.6, -0.45, -0.62), strength=8.0, color="fff3dc", angle=0.25)
if WORKBENCH:
	L.engine_workbench()
	for m in bpy.data.materials:
		if m.node_tree:
			for n in m.node_tree.nodes:
				if n.type in ("BSDF_PRINCIPLED", "EMISSION", "BSDF_DIFFUSE"):
					m.diffuse_color = n.inputs[0].default_value
					break
else:
	L.engine_cycles(samples=SAMPLES, look_="AgX - Medium High Contrast", exposure=-0.1)
	sc = bpy.context.scene.cycles
	sc.max_bounces = 6
	sc.diffuse_bounces = 3
	sc.glossy_bounces = 3
	sc.transmission_bounces = 4
	sc.transparent_max_bounces = 16
	sc.volume_bounces = 0
	sc.volume_step_rate = 4.0
	sc.blur_glossy = 1.0
	sc.caustics_reflective = False
	sc.caustics_refractive = False
	bpy.context.scene.render.threads_mode = "FIXED"
	bpy.context.scene.render.threads = 3
for o in bpy.data.objects:
	if o.type == "LIGHT" and o.data.type == "POINT":
		o.visible_glossy = False
		o.visible_transmission = False
L.render()


def bloom(path):
	"""Soft glow on the bright areas plus a faint overall halation, in numpy
	(the compositor's Glare node left ghost blobs in the sky)."""
	import numpy as np
	img = bpy.data.images.load(path)
	w, h = img.size
	a = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
	rgb = a[..., :3]

	def blur(x, r):
		for _ in range(3):
			for ax in (0, 1):
				c = np.cumsum(np.pad(x, [(r + 1, r) if i == ax else (0, 0) for i in range(3)], mode="edge"), axis=ax)
				if ax == 0:
					x = (c[2 * r + 1:] - c[:-2 * r - 1]) / (2 * r + 1)
				else:
					x = (c[:, 2 * r + 1:] - c[:, :-2 * r - 1]) / (2 * r + 1)
		return x
	bright = np.clip(rgb - 0.72, 0, None) * 2.0
	g = blur(bright, max(2, w // 90)) * 0.55 + blur(rgb, max(2, w // 40)) * 0.12
	out = 1.0 - (1.0 - rgb * 0.94) * (1.0 - np.clip(g, 0, 1))
	yy, xx = np.mgrid[0:h, 0:w]
	d = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h * 0.45) / (h / 2)) ** 2)
	out *= (1.0 - 0.28 * np.clip(d - 0.55, 0, 1) ** 1.5)[..., None]
	a[..., :3] = np.clip(out, 0, 1)
	img.pixels = a.ravel()
	img.filepath_raw = path
	img.file_format = "PNG"
	img.save()


if not WORKBENCH:
	bloom(bpy.context.scene.render.filepath)
