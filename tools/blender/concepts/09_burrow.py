"""Concept 09: Underground burrow, claymation.

A round room dug into the earth, built like a stop-motion plasticine set:
every form is lumpy (vertex jitter, subdivision and a noise displacement),
the clay has a soft sheen with thumbprint bumps, and the camera sits low and
close with a shallow depth of field, like a miniature photographed on set.
Cycles.

  xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
	--python tools/blender/concepts/09_burrow.py -- out.png 1600 [samples|wb]
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector, Matrix
import lib as L

PREVIEW = L.ARGS[2] if len(L.ARGS) > 2 else ""
RR = random.Random(9)
L.reset()

# ---------------------------------------------------------------- palette
TERRA = "b9663f"     # walls
OCHRE = "d39a45"
EARTH = "7a4628"     # floor
MOSS = "6f8f34"
MOSS2 = "8fae45"
TEAL = "0f7b78"      # brew
LAMP = "ffa24a"
CREAM = "efdcb6"
WOODC = "9b6233"
DARK = "2a1a14"
PLUM = "7d3f5c"

# ---------------------------------------------------------------- clay helpers
_tex = bpy.data.textures.new("lumps", "CLOUDS")
_tex.noise_scale = 0.32
_tex.noise_depth = 2
_tex2 = bpy.data.textures.new("lumps_big", "CLOUDS")
_tex2.noise_scale = 0.9
_mc = {}


def clay(col, rough=0.5, bump=0.35, sss=0.0, emission=0.0, ecol=None, top=None):
	"""Plasticine: soft sheen, coarse lumps and faint thumbprint rings."""
	k = (col, rough, bump, sss, emission, ecol, top)
	if k in _mc:
		return _mc[k]
	m = bpy.data.materials.new("clay_" + col)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	out = nt.nodes.new("ShaderNodeOutputMaterial")
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Base Color"].default_value = L.lin(col)
	b.inputs["Roughness"].default_value = rough
	b.inputs["Specular IOR Level"].default_value = 0.35
	if sss > 0:
		b.inputs["Subsurface Weight"].default_value = sss
		b.inputs["Subsurface Radius"].default_value = (0.04, 0.02, 0.01)
		b.inputs["Subsurface Scale"].default_value = 0.05
	if emission > 0:
		b.inputs["Emission Color"].default_value = L.lin(ecol or col)
		b.inputs["Emission Strength"].default_value = emission
	tc = nt.nodes.new("ShaderNodeTexCoord")
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 9.0
	nz.inputs["Detail"].default_value = 5.0
	nz.inputs["Roughness"].default_value = 0.55
	nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
	wv = nt.nodes.new("ShaderNodeTexWave")
	wv.wave_type = "RINGS"
	wv.inputs["Scale"].default_value = 14.0
	wv.inputs["Distortion"].default_value = 12.0
	wv.inputs["Detail"].default_value = 2.0
	nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
	nz2 = nt.nodes.new("ShaderNodeTexNoise")
	nz2.inputs["Scale"].default_value = 60.0
	nz2.inputs["Detail"].default_value = 2.0
	nt.links.new(tc.outputs["Object"], nz2.inputs["Vector"])
	add = nt.nodes.new("ShaderNodeMath")
	add.operation = "MULTIPLY_ADD"
	nt.links.new(wv.outputs["Fac"], add.inputs[0])
	add.inputs[1].default_value = 0.12
	nt.links.new(nz.outputs["Fac"], add.inputs[2])
	add2 = nt.nodes.new("ShaderNodeMath")
	add2.operation = "MULTIPLY_ADD"
	nt.links.new(nz2.outputs["Fac"], add2.inputs[0])
	add2.inputs[1].default_value = 0.08
	nt.links.new(add.outputs[0], add2.inputs[2])
	bp = nt.nodes.new("ShaderNodeBump")
	bp.inputs["Strength"].default_value = bump
	bp.inputs["Distance"].default_value = 0.02
	nt.links.new(add2.outputs[0], bp.inputs["Height"])
	nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
	# a slight colour mottling, as hand-mixed clay never is one flat colour
	mr = nt.nodes.new("ShaderNodeMapRange")
	mr.inputs["To Min"].default_value = 0.85
	mr.inputs["To Max"].default_value = 1.12
	nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
	mul = nt.nodes.new("ShaderNodeMix")
	mul.data_type = "RGBA"
	mul.blend_type = "MULTIPLY"
	mul.inputs["Factor"].default_value = 1.0
	mul.inputs[6].default_value = L.lin(col)
	if top:
		sep = nt.nodes.new("ShaderNodeSeparateXYZ")
		nt.links.new(tc.outputs["Object"], sep.inputs[0])
		zr = nt.nodes.new("ShaderNodeMapRange")
		zr.inputs["From Min"].default_value = 0.2
		zr.inputs["From Max"].default_value = 2.7
		nt.links.new(sep.outputs["Z"], zr.inputs["Value"])
		gm = nt.nodes.new("ShaderNodeMix")
		gm.data_type = "RGBA"
		gm.inputs[6].default_value = L.lin(col)
		gm.inputs[7].default_value = L.lin(top)
		nt.links.new(zr.outputs["Result"], gm.inputs["Factor"])
		nt.links.new(gm.outputs[2], mul.inputs[6])
	nt.links.new(mr.outputs["Result"], mul.inputs[7])
	nt.links.new(mul.outputs[2], b.inputs["Base Color"])
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	m.diffuse_color = L.lin(col)
	_mc[k] = m
	return m


def C(col, **kw):
	return clay(col, **kw) if isinstance(col, str) else col


def lumpy(o, disp=0.03, jitter=0.0, levels=2, big=False):
	"""Make an object hand-modelled: jitter the cage, subdivide, displace."""
	if jitter > 0:
		for v in o.data.vertices:
			v.co += Vector((RR.uniform(-1, 1), RR.uniform(-1, 1), RR.uniform(-1, 1))) * jitter
	sm = o.modifiers.new("subsurf", "SUBSURF")
	sm.levels = levels
	sm.render_levels = levels
	for p in o.data.polygons:
		p.use_smooth = True
	if disp > 0:
		d = o.modifiers.new("disp", "DISPLACE")
		d.texture = _tex2 if big else _tex
		d.texture_coords = "GLOBAL"
		d.strength = disp
		d.mid_level = 0.5
	return o


def blob(r, loc, col, scale=(1, 1, 1), disp=0.03, jitter=0.15, rot=(0, 0, 0), sub=2, levels=2):
	o = L.sphere(r, loc, C(col), scale=scale, sub=sub)
	o.rotation_euler = rot
	return lumpy(o, disp, jitter * r, levels)


def lbox(size, loc, col, rot=(0, 0, 0), disp=0.02, jitter=0.03, levels=2, cuts=2):
	"""A soft box: a subdivided cube, jittered, then smoothed."""
	o = L.box(size, loc, C(col), rot=rot)
	me = o.data
	import bmesh
	bm = bmesh.new()
	bm.from_mesh(me)
	bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True)
	bm.to_mesh(me)
	bm.free()
	# keep the box shape under subsurf by crease-free extra loops near edges
	return lumpy(o, disp, jitter, levels)


def ltube(pts, r, col, r_end=None, disp=0.015, jitter=0.0, seg=10, levels=1):
	o = L.tube(pts, r, C(col), r_end=r_end, seg=seg)
	return lumpy(o, disp, jitter, levels)


def llathe(prof, loc, col, seg=28, rot=(0, 0, 0), scale=(1, 1, 1), disp=0.02, jitter=0.01, levels=2):
	o = L.lathe(prof, loc, C(col), seg=seg, rot=rot, scale=scale)
	return lumpy(o, disp, jitter, levels)


# ---------------------------------------------------------------- room
RW = 3.2
PROF = [(RW, -0.2), (RW + 0.05, 0.9), (RW - 0.12, 1.7), (2.55, 2.4), (1.45, 2.92), (0.0, 3.08)]


def dome_z(r):
	for (r0, z0), (r1, z1) in zip(PROF, PROF[1:]):
		if r1 <= r <= r0:
			t = (r - r0) / (r1 - r0)
			return z0 + t * (z1 - z0)
	return 0.0


def wp(a, lx, ly, lz):
	"""World point in the frame of the wall at angle a (degrees): local x along
	the wall, local -y into the room, z up; y = 0 is the wall face."""
	ar = math.radians(a)
	th = ar - math.pi / 2
	base = Vector((RW * math.cos(ar), RW * math.sin(ar), 0))
	return base + Vector((lx * math.cos(th) - ly * math.sin(th), lx * math.sin(th) + ly * math.cos(th), lz))


def frame(a, ly=0.0):
	"""An empty sitting on the wall at angle a, to parent local builds to."""
	e = bpy.data.objects.new("frame", None)
	bpy.context.collection.objects.link(e)
	e.location = wp(a, 0, ly, 0)
	e.rotation_euler = (0, 0, math.radians(a) - math.pi / 2)
	return e


def parent_new(e, before):
	for o in bpy.data.objects:
		if o.name not in before and o is not e and o.parent is None and o.type != "CAMERA" and o.type != "LIGHT":
			o.parent = e


# shell: a lathe, finer rings so it can be pushed about
prof = []
for (r0, z0), (r1, z1) in zip(PROF, PROF[1:]):
	for k in range(4):
		t = k / 4
		prof.append((r0 + t * (r1 - r0), z0 + t * (z1 - z0)))
prof.append(PROF[-1])
shell = L.lathe(prof, (0, 0, 0), clay("c8703e", rough=0.6, bump=0.5, top="7a3a22"), seg=72)
lumpy(shell, disp=0.16, jitter=0.03, levels=2, big=True)
d2 = shell.modifiers.new("disp2", "DISPLACE")
d2.texture = _tex
d2.texture_coords = "GLOBAL"
d2.strength = 0.05
# skylight hole
SKY = Vector((1.0, 1.45, 0))
import bmesh
_bm = bmesh.new()
_bm.from_mesh(shell.data)
_bm.faces.ensure_lookup_table()
_del = [f for f in _bm.faces if (Vector((f.calc_center_median().x, f.calc_center_median().y, 0)) - SKY).length < 0.42 and f.calc_center_median().z > 1.5]
bmesh.ops.delete(_bm, geom=_del, context="FACES")
_bm.to_mesh(shell.data)
_bm.free()
# floor
floor = L.cyl(RW + 0.3, 0.2, (0, 0, -0.2), clay(EARTH, rough=0.7, bump=0.4), seg=64)
lumpy(floor, disp=0.05, jitter=0.0, levels=3, big=True)
# strata and pebbles pressed into the wall
for i in range(70):
	a = RR.uniform(0, 360)
	z = RR.uniform(0.15, 2.3)
	r = RW + 0.06
	for (r0, z0), (r1, z1) in zip(PROF, PROF[1:]):
		if z0 <= z <= z1:
			r = r0 + (z - z0) / (z1 - z0) * (r1 - r0) + 0.0
	ar = math.radians(a)
	blob(RR.uniform(0.04, 0.11), (r * math.cos(ar), r * math.sin(ar), z), RR.choice(["d8c3a0", "a39a8c", "c98d55", "7d6a5a"]), scale=(1, 1, 0.7), disp=0.01)
# skylight shaft
shaft = llathe([(0.36, 0.0), (0.5, 0.0), (0.55, 2.4), (0.41, 2.4), (0.36, 0.0)], (SKY.x, SKY.y, dome_z(SKY.length) - 0.25), clay("a85c38", rough=0.7), seg=28, disp=0.04)
L.cyl(0.42, 0.02, (SKY.x, SKY.y, dome_z(SKY.length) + 1.9), L.emit("dfeeff", 6.0, name="sky"), seg=24)
# grass tuft hanging into the skylight mouth
for k in range(10):
	a = k / 10 * 6.28
	p0 = Vector((SKY.x + 0.4 * math.cos(a), SKY.y + 0.4 * math.sin(a), dome_z(SKY.length) - 0.15))
	ltube([p0, p0 + Vector((-0.08 * math.cos(a), -0.08 * math.sin(a), -0.15)), p0 + Vector((-0.12 * math.cos(a), -0.12 * math.sin(a), -0.32 - RR.uniform(0, 0.15)))], 0.02, MOSS2, r_end=0.006, disp=0.0, seg=6)

# ---------------------------------------------------------------- ceiling roots
for i in range(16):
	a0 = RR.uniform(0, 6.28)
	da = RR.uniform(-0.5, 0.5)
	pts = []
	for k in range(9):
		t = k / 8
		r = 0.2 + t * 2.6
		a = a0 + da * t
		pts.append((r * math.cos(a), r * math.sin(a), dome_z(r) - 0.07 + RR.uniform(-0.03, 0.03)))
	ltube(pts, RR.uniform(0.06, 0.11), RR.choice(["b48a5c", "a07448", "c49a68"]), r_end=0.03, disp=0.03, jitter=0.01, seg=10)
for i in range(46):
	a = RR.uniform(0, 6.28)
	r = math.sqrt(RR.uniform(0.02, 1.0)) * 2.6
	x, y = r * math.cos(a), r * math.sin(a)
	if (Vector((x, y, 0)) - SKY).length < 0.7:
		continue
	z = dome_z(r) + 0.05
	ln = RR.uniform(0.3, 1.3) * (1.0 - 0.3 * r / 2.6)
	pts = [(x, y, z)]
	dx, dy = RR.uniform(-0.2, 0.2), RR.uniform(-0.2, 0.2)
	for k in range(1, 7):
		t = k / 6
		pts.append((x + dx * t + RR.uniform(-0.05, 0.05), y + dy * t + RR.uniform(-0.05, 0.05), z - 0.12 - ln * t))
	ltube(pts, RR.uniform(0.025, 0.06), RR.choice(["c49a68", "b48a5c", "d4ae7c"]), r_end=0.006, disp=0.012, seg=8)
	if RR.random() < 0.35:
		p = Vector(pts[3])
		ltube([p, p + Vector((RR.uniform(-0.2, 0.2), RR.uniform(-0.2, 0.2), -0.25))], 0.012, "d4ae7c", r_end=0.003, disp=0.0, seg=6)

# ---------------------------------------------------------------- hearth (back wall, a = 92)
HA = 92
before = set(o.name for o in bpy.data.objects)
lbox((2.3, 1.3, 0.2), (0, -0.35, 0.1), "7a4430", disp=0.03, jitter=0.03)
# hollow arch: a thick half ring sunk into the plinth, dark inside
llathe([(0.78, 0.0), (1.02, 0.0), (1.02, 0.9), (0.78, 0.9), (0.78, 0.0)], (0, 0.45, 0.2), OCHRE, seg=36, rot=(math.pi / 2, 0, 0), disp=0.04, jitter=0.02)
L.cyl(0.8, 0.05, (0, 0.4, 0.2), clay(DARK, rough=0.9, bump=0.2), seg=36, rot=(math.pi / 2, 0, 0))
ltube([(1.0 * math.cos(math.pi * t / 12), -0.47, 0.2 + 1.0 * math.sin(math.pi * t / 12)) for t in range(13)], 0.2, "c98a3e", disp=0.04, jitter=0.01, seg=14)
for t in range(13):
	ang = math.pi * t / 12
	blob(RR.uniform(0.09, 0.13), (1.0 * math.cos(ang), -0.62, 0.2 + 1.0 * math.sin(ang)), RR.choice(["a39a8c", "8e8070", "b4a48e", "c9a27a"]), scale=(1, 0.7, 1), disp=0.015)
# chimney hood climbing into the ceiling
llathe([(0, 0), (0.75, 0.0), (0.55, 0.6), (0.38, 1.2), (0.3, 1.9), (0, 1.9)], (0, 0.05, 1.3), "a85c38", seg=28, scale=(1, 0.6, 1), disp=0.05, jitter=0.02)
# mantel
lbox((1.9, 0.32, 0.1), (0, -0.4, 1.52), WOODC, disp=0.015, jitter=0.02)
for sx in (-0.85, 0.85):
	lbox((0.12, 0.25, 0.2), (sx, -0.3, 1.42), WOODC, disp=0.01)
parent_new(frame(HA), before)
# fire, logs and the cauldron (world coords)
hc = wp(HA, 0, -0.55, 0.2)
for k in range(3):
	ang = k * 2.1
	ltube([hc + Vector((0.32 * math.cos(ang), 0.32 * math.sin(ang), 0.02)), hc + Vector((-0.1 * math.cos(ang), -0.1 * math.sin(ang), 0.1))], 0.06, "5a3420", disp=0.01, seg=8)
FLA = clay("ff8a2a", rough=0.4, sss=0.0, emission=9.0, ecol="ff7a20")
FLB = clay("ffd36a", rough=0.4, sss=0.0, emission=14.0, ecol="ffd36a")
for k in range(5):
	ang = k * 1.26
	p = hc + Vector((0.16 * math.cos(ang), 0.16 * math.sin(ang), 0.05))
	o = L.lathe([(0, 0), (0.09, 0.03), (0.08, 0.14), (0.04, 0.26), (0, 0.33)], p, FLA, seg=10, rot=(RR.uniform(-0.3, 0.3), RR.uniform(-0.3, 0.3), 0))
	lumpy(o, 0.0, 0.01, 1)
o = L.lathe([(0, 0), (0.1, 0.03), (0.07, 0.14), (0.0, 0.28)], hc + Vector((0, 0, 0.04)), FLB, seg=10)
lumpy(o, 0.0, 0.01, 1)
L.point(hc + Vector((0, 0, 0.25)), 320, "ff8a35", 0.25)
CA = clay("3a3236", rough=0.42, bump=0.3, sss=0.0)
BREW = clay("1aa39b", rough=0.15, bump=0.12, sss=0.0, emission=3.4, ecol="18c0b0")
x, y, z = hc
s = 0.62
prof_c = [(0, 0), (0.3, 0.02), (0.52, 0.14), (0.64, 0.36), (0.66, 0.55), (0.6, 0.76), (0.57, 0.82), (0.63, 0.86), (0.63, 0.92), (0.55, 0.92), (0.53, 0.82), (0.5, 0.7), (0, 0.7)]
cz = z + 0.2
cb = L.lathe([(r * s, h * s) for r, h in prof_c], (x, y, cz), CA, seg=36)
lumpy(cb, 0.025, 0.012, 2)
for k in range(3):
	ang = k * 2.09 + 0.5
	ltube([(x + 0.42 * s * math.cos(ang), y + 0.42 * s * math.sin(ang), cz + 0.1), (x + 0.55 * s * math.cos(ang), y + 0.55 * s * math.sin(ang), z)], 0.05, CA, r_end=0.035, disp=0.0, seg=8)
for sd in (-1, 1):
	ltube([(x + sd * 0.62 * s, y, cz + 0.84 * s), (x + sd * 0.74 * s, y, cz + 0.84 * s + 0.08)], 0.03, CA, disp=0.0, seg=8)
brew = L.cyl(0.55 * s, 0.03, (x, y, cz + 0.76 * s), BREW, seg=36)
lumpy(brew, 0.01, 0.0, 2)
top = Vector((x, y, cz + 0.79 * s))
for k in range(9):
	ang = RR.uniform(0, 6.28)
	r = RR.uniform(0, 0.27)
	blob(RR.uniform(0.025, 0.05), top + Vector((r * math.cos(ang), r * math.sin(ang), 0.0)), clay("4fd9c6", rough=0.2, emission=1.5, ecol="40e0c8"), disp=0.0)
# the brew heaps up over the rim, as plasticine potions do, and drips down
dome = blob(0.33, top + Vector((0, 0, 0.0)), BREW, scale=(1.0, 1.0, 0.42), disp=0.02, jitter=0.08)
for k in range(5):
	ang = k * 1.3 + 0.4
	p0 = top + Vector((0.36 * math.cos(ang), 0.36 * math.sin(ang), 0.02))
	ltube([p0, p0 + Vector((0.04 * math.cos(ang), 0.04 * math.sin(ang), -0.08)), p0 + Vector((0.07 * math.cos(ang), 0.07 * math.sin(ang), -0.12 - 0.08 * (k % 3)))], 0.04, BREW, r_end=0.035, disp=0.0, seg=8)
for k in range(6):
	ang = RR.uniform(0, 6.28)
	r = RR.uniform(0.05, 0.22)
	blob(RR.uniform(0.04, 0.07), top + Vector((r * math.cos(ang), r * math.sin(ang), 0.1 + 0.12 * (1 - r / 0.25))), clay("5fe8d4", rough=0.15, emission=2.5, ecol="50f0d8"), disp=0.0)
L.point(top + Vector((0, -0.2, 0.45)), 90, "40e0c8", 0.2)
# cotton-wool steam
STEAM = clay("f4f1ea", rough=0.95, bump=0.8)
STEAM_T = clay("bdeee4", rough=0.95, bump=0.8, emission=0.4, ecol="7fe8d8")
for k in range(10):
	t = k / 9
	r = 0.15 + 0.04 * math.sin(math.pi * t) - 0.07 * t
	p = top + Vector((0.1 * math.sin(t * 5.0) + 0.12 * t + RR.uniform(-0.06, 0.06), -0.12 * t + RR.uniform(-0.05, 0.05), 0.05 + t * 0.62))
	blob(r * RR.uniform(0.7, 1.0), p + Vector((0, 0, 0.12)), STEAM_T if k < 3 else STEAM, disp=0.04, jitter=0.3, sub=2)
# ladle propped in the pot
ltube([top + Vector((0.1, 0.05, -0.05)), top + Vector((0.35, -0.2, 0.55))], 0.025, WOODC, disp=0.0, seg=8)

# ---------------------------------------------------------------- worktable (a = 118)
WA = 114
before = set(o.name for o in bpy.data.objects)
lbox((1.7, 0.75, 0.1), (0, -0.55, 0.82), WOODC, disp=0.015, jitter=0.02)
for sx in (-0.72, 0.72):
	for sy in (-0.85, -0.3):
		ltube([(sx, sy, 0.0), (sx + RR.uniform(-0.03, 0.03), sy, 0.8)], 0.05, "7b4a28", disp=0.008, seg=8)
lbox((1.5, 0.6, 0.06), (0, -0.55, 0.25), "7b4a28", disp=0.01)
# mortar and pestle, herbs, book, jars, candle
llathe([(0, 0), (0.13, 0), (0.16, 0.1), (0.15, 0.15), (0.11, 0.1), (0, 0.1)], (-0.55, -0.6, 0.87), "9c948a", seg=20, disp=0.01)
ltube([(-0.55, -0.6, 0.95), (-0.48, -0.65, 1.15)], 0.025, "8b8378", disp=0.0, seg=8)
lbox((0.5, 0.36, 0.06), (0.05, -0.45, 0.9), "6b2f2a", rot=(0, 0, 0.15), disp=0.006, jitter=0.01)
lbox((0.22, 0.32, 0.04), (-0.07, -0.47, 0.94), CREAM, rot=(0, 0.08, 0.15), disp=0.004)
lbox((0.22, 0.32, 0.04), (0.17, -0.43, 0.94), CREAM, rot=(0, -0.08, 0.15), disp=0.004)
for k in range(5):
	o = blob(0.07, (0.45 + RR.uniform(-0.1, 0.1), -0.75 + RR.uniform(-0.1, 0.1), 0.89), RR.choice([MOSS, MOSS2]), scale=(1.6, 0.6, 0.25), rot=(0, 0, RR.uniform(0, 3)), disp=0.0)
GLASS = L.glass("e8f2e6", rough=0.1, opacity=0.25, name="jarglass")
for k, (lx, c) in enumerate(((0.55, PLUM), (0.72, OCHRE))):
	L.jar((lx, -0.35, 0.87), GLASS, clay(c), clay("b08050"), r=0.08, h=0.24)
lbox((0.2, 0.2, 0.12), (-0.25, -0.75, 0.93), "b08050", disp=0.006)
for k, (cx_, cy_, ch_) in enumerate(((-0.75, -0.4, 0.22), (-0.62, -0.32, 0.15), (-0.8, -0.25, 0.1))):
	llathe([(0, 0), (0.035, 0), (0.035, ch_), (0, ch_)], (cx_, cy_, 0.87), CREAM, seg=12, disp=0.004)
	blob(0.022, (cx_, cy_, 0.87 + ch_ + 0.03), clay("ffd36a", emission=6.0), scale=(1, 1, 1.7), disp=0.0)
parent_new(frame(WA), before)
L.point(wp(WA, -0.72, -0.35, 1.25), 35, "ffa850", 0.06)
# hanging herb bundles over the table
for k in range(4):
	p = wp(WA, -0.6 + k * 0.4, -0.5, 2.25 - k * 0.04)
	ltube([p + Vector((0, 0, 0.6)), p], 0.008, "c9b08a", disp=0.0, seg=5)
	for j in range(5):
		blob(0.05, p + Vector((RR.uniform(-0.04, 0.04), RR.uniform(-0.04, 0.04), -0.08 - j * 0.06)), RR.choice([MOSS, MOSS2, "a3884a", PLUM]), scale=(0.6, 0.6, 1.6), disp=0.0)

# ---------------------------------------------------------------- niche bed (a = 145)
BA = 133
before = set(o.name for o in bpy.data.objects)
dark = L.cyl(1.05, 0.06, (0, 0.18, 0.35), clay("4a2a1c", rough=0.9), seg=36, rot=(math.pi / 2, 0, 0), )
dark.scale = (1.0, 0.75, 1.0)
lumpy(dark, 0.02, 0.0, 2)
ltube([(1.08 * math.cos(math.pi * t / 14), -0.15, 0.35 + 0.8 * math.sin(math.pi * t / 14)) for t in range(15)], 0.13, "d08a50", disp=0.03, seg=12)
lbox((2.0, 0.85, 0.35), (0, -0.25, 0.175), "9a5534", disp=0.03, jitter=0.03)
lbox((1.8, 0.7, 0.18), (0, -0.25, 0.44), CREAM, disp=0.02, jitter=0.03)
QC = ["c45a3c", "e0a84a", MOSS2, CREAM, PLUM, "d67a4a"]
for i in range(6):
	for j in range(3):
		lbox((0.23, 0.24, 0.05), (-0.4 + i * 0.235, -0.5 + j * 0.24, 0.55 + RR.uniform(0, 0.02)), QC[(i + 2 * j) % len(QC)], rot=(0, 0, RR.uniform(-0.05, 0.05)), disp=0.006, jitter=0.01, cuts=1)
blob(0.24, (-0.72, -0.25, 0.62), "f3e7cf", scale=(1.0, 1.4, 0.55), disp=0.02)
parent_new(frame(BA), before)

# ---------------------------------------------------------------- round door (a = 168)
DA = 153
before = set(o.name for o in bpy.data.objects)
DR, DZ = 0.92, 0.95
door = L.cyl(DR, 0.14, (0, 0.05, DZ), clay("5d7a3a", rough=0.55), seg=40, rot=(math.pi / 2, 0, 0))
lumpy(door, 0.015, 0.0, 2)
for k in range(-3, 4):
	xx = k * 0.25
	hh = math.sqrt(max(0.0, DR * DR - xx * xx)) - 0.06
	lbox((0.025, 0.02, 2 * hh), (xx + 0.125, -0.1, DZ), "3f5528", disp=0.0, jitter=0.0, cuts=1)
ltube([((DR + 0.08) * math.cos(2 * math.pi * t / 24), -0.12, DZ + (DR + 0.08) * math.sin(2 * math.pi * t / 24)) for t in range(25)], 0.13, "8b5a33", disp=0.03, seg=12)
for t in range(16):
	ang = 2 * math.pi * t / 16
	if math.sin(ang) < -0.6:
		continue
	blob(RR.uniform(0.1, 0.14), ((DR + 0.28) * math.cos(ang), -0.08, DZ + (DR + 0.28) * math.sin(ang)), RR.choice(["a39a8c", "8e8070", "b4a48e"]), scale=(1, 0.7, 1), disp=0.015)
IRON = clay("2d2a2c", rough=0.45, sss=0.0)
for hz in (0.45, -0.4):
	pts = [(-0.75 + t * 0.12, -0.15, DZ + hz + 0.02 * math.sin(t)) for t in range(9)]
	ltube(pts, 0.05, IRON, r_end=0.04, disp=0.006, seg=8)
	blob(0.08, (pts[-1][0] + 0.05, -0.15, pts[-1][2] + 0.03), IRON, disp=0.005)
	for t in (1, 4, 7):
		blob(0.03, (pts[t][0], -0.2, pts[t][2]), "8a7a5a", disp=0.0)
blob(0.1, (0.0, -0.18, DZ), "c9a050", disp=0.005)
blob(0.05, (0.0, -0.28, DZ), "c9a050", disp=0.0)
parent_new(frame(DA), before)
# boots and a basket by the door
for k in range(2):
	p = wp(DA, 0.95 + k * 0.22, -0.4, 0)
	lbox((0.15, 0.3, 0.12), p + Vector((0, 0, 0.06)), "6b3a22", rot=(0, 0, math.radians(DA - 90 + 10 * k)), disp=0.01)
	llathe([(0, 0), (0.07, 0), (0.07, 0.25), (0, 0.25)], p + Vector((0, 0.05, 0.08)), "6b3a22", seg=12, disp=0.006)

# ---------------------------------------------------------------- shelves (a = 62), mismatched
SA = 70
before = set(o.name for o in bpy.data.objects)
lbox((1.4, 0.36, 0.07), (0.0, -0.15, 1.05), WOODC, rot=(0, 0.03, 0), disp=0.01)
lbox((1.0, 0.32, 0.07), (0.25, -0.13, 1.6), "b07a40", rot=(0, -0.05, 0), disp=0.01)
lbox((0.7, 0.4, 0.42), (-0.25, -0.18, 1.95), "7b4a28", disp=0.012)  # an old crate as a shelf
lbox((0.6, 0.34, 0.04), (-0.25, -0.22, 1.95), "5a3420", disp=0.0)
for sx in (-0.55, 0.55):
	ltube([(sx, 0.05, 1.0), (sx, -0.25, 1.0)], 0.03, "5a3420", disp=0.0, seg=6)
JC = [TEAL, OCHRE, PLUM, MOSS, "c45a3c", "e0c070"]
for k in range(5):
	lx = -0.55 + k * 0.27
	if k % 2 == 0:
		L.jar((lx, -0.15, 1.085), GLASS, clay(JC[k % 6]), clay("b08050"), r=0.09, h=RR.uniform(0.24, 0.34))
	else:
		llathe([(0, 0), (0.1, 0), (0.12, 0.1), (0.09, 0.22), (0.05, 0.25), (0.06, 0.28), (0, 0.28)], (lx, -0.15, 1.085), RR.choice(["c47a4a", "a85c38", CREAM]), seg=20, disp=0.01)
for k in range(3):
	lx = -0.1 + k * 0.25
	L.bottle((lx, -0.13, 1.635), GLASS, clay(JC[(k + 2) % 6], emission=0.3), clay("b08050"), s=0.55)
for k in range(4):
	lbox((0.07, 0.24, RR.uniform(0.26, 0.33)), (0.62 + k * 0.08, -0.13, 1.8), RR.choice(["8a3a2a", MOSS, OCHRE, PLUM]), rot=(0, 0.1 * (k == 3), 0), disp=0.005)
llathe([(0, 0), (0.12, 0), (0.15, 0.12), (0.1, 0.2), (0, 0.2)], (-0.25, -0.2, 1.97), "c47a4a", seg=18, disp=0.01)
parent_new(frame(SA), before)
# a lantern on the shelf
lp = wp(SA, 0.6, -0.15, 1.085)
llathe([(0, 0), (0.1, 0), (0.1, 0.02), (0, 0.02)], lp, IRON, seg=12, disp=0.0)
L.cyl(0.07, 0.18, lp + Vector((0, 0, 0.02)), clay(LAMP, emission=6.0, ecol="ffb050", sss=0.0), seg=12)
for k in range(4):
	ang = k * math.pi / 2
	ltube([lp + Vector((0.09 * math.cos(ang), 0.09 * math.sin(ang), 0.0)), lp + Vector((0.09 * math.cos(ang), 0.09 * math.sin(ang), 0.22))], 0.012, IRON, disp=0.0, seg=5)
llathe([(0, 0), (0.12, 0), (0, 0.1)], lp + Vector((0, 0, 0.22)), IRON, seg=12, disp=0.0)
L.point(lp + Vector((0, -0.05, 0.12)), 45, "ffa040", 0.08)

# ---------------------------------------------------------------- skylight plant ledge (under SKY)
PA = 50
STUMP = Vector((SKY.x + 0.05, SKY.y + 0.05, 0))
llathe([(0, 0), (0.7, 0), (0.6, 0.12), (0.56, 0.42), (0.6, 0.48), (0, 0.5)], STUMP, "8a5530", seg=24, disp=0.04, jitter=0.03)
for k in range(5):
	ang = k * 1.25 + 0.3
	ltube([STUMP + Vector((0.55 * math.cos(ang), 0.55 * math.sin(ang), 0.15)), STUMP + Vector((0.85 * math.cos(ang), 0.85 * math.sin(ang), 0.0))], 0.08, "7a4a2b", r_end=0.04, disp=0.01, seg=8)
POT = "c46a3e"


def clay_plant(base, height, col, flower=None, seed=0, leaves=6, broad=False):
	rr = random.Random(seed)
	base = Vector(base)
	for st in range(rr.choice([2, 3])):
		lean = Vector((rr.uniform(-0.12, 0.12), rr.uniform(-0.12, 0.12), 0))
		h = height * rr.uniform(0.7, 1.0)
		pts = [base + lean * (t / 4) ** 1.4 + Vector((0, 0, h * t / 4)) for t in range(5)]
		ltube(pts, 0.018, "5b7a2a", r_end=0.01, disp=0.0, seg=6)
		for k in range(leaves):
			t = (k + 1) / (leaves + 1)
			p = pts[0].lerp(pts[-1], t)
			ang = rr.uniform(0, 6.28)
			ln = (0.12 if broad else 0.08) * (1.2 - t * 0.5)
			d = Vector((math.cos(ang), math.sin(ang), 0.4))
			blob(ln, p + d * ln * 0.9, col, scale=(1.0, 0.45 if broad else 0.32, 0.12), rot=(0, -0.4, ang), disp=0.0, jitter=0.1)
		if flower:
			for k in range(5):
				blob(0.035, pts[-1] + Vector((rr.uniform(-0.04, 0.04), rr.uniform(-0.04, 0.04), 0.02 + k * 0.03)), flower, disp=0.0)


ledge_top = wp(PA, 0, -0.3, 0.5)
for k, (lx, ly, r, h, col, fl, br) in enumerate(((-0.45, -0.1, 0.13, 0.55, MOSS, "e8e0f0", False), (-0.1, -0.15, 0.12, 0.5, MOSS2, "f0e0f0", False),
		(0.35, -0.05, 0.15, 0.7, MOSS, None, True), (0.05, 0.2, 0.1, 0.4, "5f8a3a", "e0a84a", False), (0.5, 0.25, 0.1, 0.35, MOSS2, None, True))):
	p = STUMP + Vector((lx * 0.85, ly * 1.3, 0.5))
	llathe([(0, 0), (r * 0.7, 0), (r * 0.95, r * 1.2), (r * 1.1, r * 1.25), (r * 1.1, r * 1.45), (r * 0.9, r * 1.45), (0, r * 1.3)], p, POT, seg=20, disp=0.01, jitter=0.008)
	blob(r * 0.85, p + Vector((0, 0, r * 1.35)), "4a2e1e", scale=(1, 1, 0.15), disp=0.0)
	clay_plant(p + Vector((0, 0, r * 1.38)), h, col, fl, seed=k * 7 + 3, broad=br)
# seedling tray on the floor by the ledge
tp = STUMP + Vector((0.55, -0.75, 0))
lbox((0.6, 0.35, 0.1), tp + Vector((0, 0, 0.05)), "7b4a28", rot=(0, 0, 0.3), disp=0.006)
for i in range(5):
	for j in range(3):
		q = tp + Vector(((i - 2) * 0.1, (j - 1) * 0.09, 0.1))
		ltube([q, q + Vector((0, 0, 0.08))], 0.008, MOSS2, disp=0.0, seg=5)
		for sd in (-1, 1):
			blob(0.022, q + Vector((sd * 0.025, 0, 0.09)), MOSS2, scale=(1.4, 0.8, 0.35), disp=0.0)

# ---------------------------------------------------------------- root store (right foreground)
rs = Vector((-1.45, -0.55, 0))
lbox((0.75, 0.55, 0.38), rs + Vector((0, 0, 0.19)), "8a5530", rot=(0, 0, 0.35), disp=0.015)
for k in range(10):
	ang = RR.uniform(0, 6.28)
	p = rs + Vector((RR.uniform(-0.25, 0.25), RR.uniform(-0.18, 0.18), 0.42))
	if k < 5:
		o = llathe([(0, 0), (0.05, 0.02), (0.035, 0.18), (0.0, 0.26)], p, "e2782e", seg=10, rot=(RR.uniform(1.0, 1.6), 0, ang), disp=0.0, jitter=0.004)
		ltube([p, p + Vector((0, 0, 0.12))], 0.01, MOSS2, disp=0.0, seg=5)
	else:
		blob(0.07, p, RR.choice([PLUM, "6b2440", "c9a060"]), disp=0.004)
for k in range(5):
	blob(0.07, rs + Vector((0.2 + RR.uniform(-0.2, 0.2), -0.45 + RR.uniform(-0.1, 0.1), 0.06)), "c9a060", disp=0.004)

# ---------------------------------------------------------------- rag rug, armchair, cat
RC = ["b5543a", "c99a4e", "6f8a3c", "e3d2ae", "7a4a5a", "c7774a"]
rug_c = Vector((0.0, 0.55, 0.03))
ang, r = 0.0, 0.05
seg_pts = []
ci = 0
while r < 1.05:
	seg_pts.append(rug_c + Vector((r * math.cos(ang) * 1.15, r * math.sin(ang), 0)))
	ang += 0.25
	r += 0.25 * 0.075 / (2 * math.pi) * 2
	if len(seg_pts) > 1 and ang >= (ci + 1) * math.pi * 1.5:
		ltube(seg_pts, 0.04, RC[ci % len(RC)], disp=0.006, seg=8)
		seg_pts = [seg_pts[-1]]
		ci += 1
if len(seg_pts) > 1:
	ltube(seg_pts, 0.04, RC[ci % len(RC)], disp=0.006, seg=8)

ch = Vector((1.75, -0.45, 0))
before = set(o.name for o in bpy.data.objects)
CHAIR = "5f7d34"
lbox((1.0, 0.95, 0.35), (0, 0, 0.4), CHAIR, disp=0.03, jitter=0.03)
lbox((1.0, 0.3, 1.05), (0, 0.42, 0.85), CHAIR, rot=(-0.12, 0, 0), disp=0.03, jitter=0.03)
for sx in (-0.52, 0.52):
	lbox((0.26, 0.95, 0.5), (sx, 0, 0.62), CHAIR, disp=0.03, jitter=0.03)
	blob(0.16, (sx, -0.45, 0.82), CHAIR, scale=(0.9, 0.5, 0.9), disp=0.01)
lbox((0.78, 0.72, 0.14), (0, -0.05, 0.63), OCHRE, disp=0.02, jitter=0.02)
for sx in (-0.4, 0.4):
	for sy in (-0.38, 0.38):
		blob(0.07, (sx, sy, 0.1), "5a3420", scale=(1, 1, 1.4), disp=0.0)
# knitted blanket over one arm: ribbed tubes
for k in range(4):
	ltube([(0.45 + 0.012 * k, 0.0 + k * 0.1, 0.95), (0.7, 0.0 + k * 0.1, 0.92), (0.72, 0.0 + k * 0.1, 0.55)], 0.045, ["b5543a", "e3d2ae"][k % 2], disp=0.008, seg=8)
# a sleeping cat on the cushion
blob(0.22, (-0.12, -0.05, 0.8), "e08a3a", scale=(1.25, 1.0, 0.6), disp=0.01)
blob(0.13, (-0.32, -0.2, 0.83), "e08a3a", disp=0.008)
for sd in (-1, 1):
	o = llathe([(0, 0), (0.05, 0), (0, 0.09)], (-0.32 + sd * 0.07, -0.22, 0.92), "e08a3a", seg=8, disp=0.0)
ltube([(0.12, 0.05, 0.75), (0.15, -0.2, 0.74), (-0.05, -0.3, 0.74), (-0.22, -0.32, 0.76)], 0.04, "e08a3a", disp=0.004, seg=8)
for k in range(3):
	ltube([(-0.05 + k * 0.1, 0.12, 0.88), (-0.02 + k * 0.1, -0.15, 0.92)], 0.015, "b8642a", disp=0.0, seg=5)
e = bpy.data.objects.new("chair", None)
bpy.context.collection.objects.link(e)
e.location = ch
e.rotation_euler = (0, 0, math.radians(-38))
parent_new(e, before)

# ---------------------------------------------------------------- hanging lantern, mushrooms, foreground
hl = Vector((-0.75, 1.0, 1.85))
ltube([hl + Vector((0, 0, dome_z(1.25) - hl.z + 0.05)), hl + Vector((0, 0, 0.3))], 0.012, IRON, disp=0.0, seg=5)
llathe([(0, 0), (0.12, 0), (0.12, 0.02), (0, 0.02)], hl, IRON, seg=12, disp=0.0)
blob(0.1, hl + Vector((0, 0, 0.13)), clay(LAMP, emission=8.0, ecol="ffb050", sss=0.0), scale=(1, 1, 1.2), disp=0.0)
for k in range(4):
	a_ = k * math.pi / 2
	ltube([hl + Vector((0.11 * math.cos(a_), 0.11 * math.sin(a_), 0.0)), hl + Vector((0.11 * math.cos(a_), 0.11 * math.sin(a_), 0.26))], 0.012, IRON, disp=0.0, seg=5)
llathe([(0, 0), (0.15, 0), (0, 0.12)], hl + Vector((0, 0, 0.26)), IRON, seg=12, disp=0.0)
L.point(hl + Vector((0, 0, 0.13)), 110, "ffa040", 0.1)


def mushroom(p, h, cap, capr):
	ltube([p, p + Vector((RR.uniform(-0.02, 0.02), RR.uniform(-0.02, 0.02), h))], capr * 0.3, CREAM, disp=0.0, seg=8)
	blob(capr, p + Vector((0, 0, h)), cap, scale=(1, 1, 0.55), disp=0.0)


for a, n in ((178, 6), (80, 4), (25, 5), (200, 5)):
	for k in range(n):
		p = wp(a + RR.uniform(-6, 6), 0, -0.15 - RR.uniform(0, 0.25), 0)
		mushroom(p, RR.uniform(0.06, 0.18), RR.choice(["c45a3c", "e0c070", CREAM, "b07a40"]), RR.uniform(0.04, 0.08))
# foreground: a candle on a book stack, out of focus
fg = Vector((-0.95, -1.35, 0))
for k in range(3):
	lbox((0.42 - k * 0.04, 0.3, 0.09), fg + Vector((0, 0, 0.045 + k * 0.09)), ["6b2f2a", MOSS, OCHRE][k], rot=(0, 0, 0.25 * k - 0.2), disp=0.006, jitter=0.01)
llathe([(0, 0), (0.06, 0), (0.06, 0.2), (0.05, 0.22), (0, 0.22)], fg + Vector((0, 0, 0.27)), CREAM, seg=14, disp=0.006)
blob(0.03, fg + Vector((0, 0, 0.53)), clay("ffd36a", emission=4.0, sss=0.0), scale=(1, 1, 1.8), disp=0.0)
L.point(fg + Vector((0, 0, 0.6)), 8, "ffb050", 0.03)
for k in range(3):
	mushroom(Vector((-1.1 + k * 0.12, -1.45 + RR.uniform(-0.05, 0.05), 0.0)), RR.uniform(0.08, 0.14), "c45a3c", 0.07)

# ---------------------------------------------------------------- light, camera, render
# daylight down the skylight, with a localized haze column for the beam
L.spot((SKY.x, SKY.y, dome_z(SKY.length) + 1.5), (SKY.x + 0.25, SKY.y + 0.1, 0), energy=2600, color="d8e8ff", angle=22, blend=0.6, radius=0.3)
beam = L.cyl(0.8, dome_z(SKY.length) + 0.1, (SKY.x + 0.08, SKY.y + 0.03, 0.0), None, seg=32, r2=0.38)
vm = bpy.data.materials.new("haze")
vm.use_nodes = True
vnt = vm.node_tree
for n in list(vnt.nodes):
	vnt.nodes.remove(n)
vo = vnt.nodes.new("ShaderNodeOutputMaterial")
pv = vnt.nodes.new("ShaderNodeVolumePrincipled")
pv.inputs["Density"].default_value = 0.3
vm.cycles.homogeneous_volume = True
pv.inputs["Color"].default_value = L.lin("fff4e0")
vnt.links.new(pv.outputs[0], vo.inputs["Volume"])
beam.data.materials.append(vm)
# warm bounce fill so the shadows stay soft and never black
L.area((0.3, -2.0, 2.4), (0, 1.0, 0.8), size=2.5, energy=55, color="ffc890")
L.world("3a2418", 0.05)

cam = L.camera((0.35, -2.75, 0.95), (-0.2, 2.0, 1.0), lens=24, dof_target=(top.x, top.y, top.z + 0.1), fstop=0.8)
cam.data.sensor_width = 36

if PREVIEW == "wb":
	L.engine_workbench()
	bpy.context.scene.display.shading.light = "STUDIO"
else:
	L.engine_cycles(samples=int(PREVIEW) if PREVIEW else 128, transform="AgX", look_="AgX - Punchy", exposure=0.85)
	s = bpy.context.scene
	s.cycles.max_bounces = 4
	s.cycles.diffuse_bounces = 3
	s.cycles.glossy_bounces = 2
	s.cycles.transparent_max_bounces = 8
	s.cycles.caustics_reflective = False
	s.cycles.caustics_refractive = False
	s.cycles.adaptive_threshold = 0.03
	s.cycles.volume_bounces = 0
	s.cycles.volume_step_rate = 4.0
L.render()
