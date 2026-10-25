"""Concept 10: Alchemist's tower, noir.

The top room of a stone tower at night: a stained-glass lancet throws one hard
shaft of moonlight through haze across a long table crowded with glassware;
a cauldron on an iron brazier glows under its hood; a spiral stair drops
through a hole in the floor into black.

Rendered in Cycles with hard lights and haze; the ink lines come from the
depth and normal passes. Every
material is grey except the potions, the brew and the stained glass, which
are pure red; 10_tower_post.py then inks it: luminance to black / white /
hatching, and red kept only where the render is strongly red.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/10_tower.py -- raw.png 1600 [samples|workbench]
	python3 tools/blender/concepts/10_tower_post.py raw.png out.png
"""
import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector, Matrix
import lib as L

WORKBENCH = len(L.ARGS) > 2 and L.ARGS[2] == "workbench"
SAMPLES = int(L.ARGS[2]) if len(L.ARGS) > 2 and L.ARGS[2].isdigit() else 64
RR = random.Random(13)
L.reset()

R = 4.3          # inner radius of the room
THICK = 0.7
WALL_H = 6.0
APEX = 9.2


# ------------------------------------------------------------------ helpers
def grey(v, rough=0.6, metal=0.0, name="grey"):
	h = "%02x%02x%02x" % (int(v * 255), int(v * 255), int(v * 255))
	return L.lit(h, rough=rough, metal=metal, name=name)


def stone_mat(name, scale_u=1.0, polar=True, base=0.62, mortar=0.06, brick=(0.55, 0.3)):
	"""Grey stone courses from a brick texture; polar=True wraps it round the
	tower wall (u = angle * radius, v = z), else it lies flat on the floor."""
	m, nt, out = L._mat(name)
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Roughness"].default_value = 0.9
	tc = nt.nodes.new("ShaderNodeTexCoord")
	sep = nt.nodes.new("ShaderNodeSeparateXYZ")
	nt.links.new(tc.outputs["Object"], sep.inputs[0])
	comb = nt.nodes.new("ShaderNodeCombineXYZ")
	if polar:
		at = nt.nodes.new("ShaderNodeMath")
		at.operation = "ARCTAN2"
		nt.links.new(sep.outputs["Y"], at.inputs[0])
		nt.links.new(sep.outputs["X"], at.inputs[1])
		mu = nt.nodes.new("ShaderNodeMath")
		mu.operation = "MULTIPLY"
		mu.inputs[1].default_value = R
		nt.links.new(at.outputs[0], mu.inputs[0])
		nt.links.new(mu.outputs[0], comb.inputs["X"])
		nt.links.new(sep.outputs["Z"], comb.inputs["Y"])
	else:
		nt.links.new(sep.outputs["X"], comb.inputs["X"])
		nt.links.new(sep.outputs["Y"], comb.inputs["Y"])
	br = nt.nodes.new("ShaderNodeTexBrick")
	br.inputs["Scale"].default_value = 1.0
	br.inputs["Brick Width"].default_value = brick[0]
	br.inputs["Row Height"].default_value = brick[1]
	br.inputs["Mortar Size"].default_value = 0.018
	br.inputs["Color1"].default_value = (base, base, base, 1)
	br.inputs["Color2"].default_value = (base * 0.75, base * 0.75, base * 0.75, 1)
	br.inputs["Mortar"].default_value = (mortar, mortar, mortar, 1)
	br.offset = 0.5
	nt.links.new(comb.outputs[0], br.inputs["Vector"])
	nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
	nz = nt.nodes.new("ShaderNodeTexNoise")
	nz.inputs["Scale"].default_value = 6.0
	bump = nt.nodes.new("ShaderNodeBump")
	bump.inputs["Strength"].default_value = 0.4
	nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
	nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	return m


def leaded_glass():
	"""Red stained glass: voronoi cells in shades of red with black leading."""
	m, nt, out = L._mat("stained")
	tc = nt.nodes.new("ShaderNodeTexCoord")
	vo = nt.nodes.new("ShaderNodeTexVoronoi")
	vo.inputs["Scale"].default_value = 5.0
	nt.links.new(tc.outputs["Object"], vo.inputs["Vector"])
	ve = nt.nodes.new("ShaderNodeTexVoronoi")
	ve.feature = "DISTANCE_TO_EDGE"
	ve.inputs["Scale"].default_value = 5.0
	nt.links.new(tc.outputs["Object"], ve.inputs["Vector"])
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.elements[0].color = (0.25, 0.0, 0.0, 1)
	ramp.color_ramp.elements[1].color = (1.0, 0.0, 0.0, 1)
	bw = nt.nodes.new("ShaderNodeRGBToBW")
	nt.links.new(vo.outputs["Color"], bw.inputs[0])
	nt.links.new(bw.outputs[0], ramp.inputs["Fac"])
	lead = nt.nodes.new("ShaderNodeMapRange")
	lead.inputs["From Min"].default_value = 0.02
	lead.inputs["From Max"].default_value = 0.035
	nt.links.new(ve.outputs["Distance"], lead.inputs["Value"])
	mix = nt.nodes.new("ShaderNodeMix")
	mix.data_type = "RGBA"
	mix.blend_type = "MULTIPLY"
	mix.inputs["Factor"].default_value = 1.0
	nt.links.new(ramp.outputs["Color"], mix.inputs[6])
	nt.links.new(lead.outputs["Result"], mix.inputs[7])
	e = nt.nodes.new("ShaderNodeEmission")
	e.inputs["Strength"].default_value = 3.0
	nt.links.new(mix.outputs[2], e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def circle_pts(c, r, n=48, axis="z", a0=0.0, a1=2 * math.pi):
	c = Vector(c)
	pts = []
	for k in range(n + 1):
		a = a0 + (a1 - a0) * k / n
		ca, sa = r * math.cos(a), r * math.sin(a)
		if axis == "z":
			pts.append(c + Vector((ca, sa, 0)))
		elif axis == "y":
			pts.append(c + Vector((ca, 0, sa)))
		else:
			pts.append(c + Vector((0, ca, sa)))
	return pts


def ring(c, r, thick, mat, rot=(0, 0, 0), n=48):
	o = L.tube(circle_pts((0, 0, 0), r, n), thick, mat, seg=8, name="ring")
	o.location = c
	o.rotation_euler = rot
	return o


def lancet_poly(w, h, n=10):
	"""Outline of a pointed (equilateral) gothic arch window, base at z=0."""
	pts = [(-w / 2, 0), (w / 2, 0), (w / 2, h)]
	for k in range(1, n + 1):
		th = math.radians(0 + 60 * k / n)
		pts.append((-w / 2 + w * math.cos(th), h + w * math.sin(th)))
	for k in range(1, n):
		th = math.radians(120 + 60 * k / n)
		pts.append((w / 2 + w * math.cos(th), h + w * math.sin(th)))
	pts.append((-w / 2, h))
	return pts


def xz_prism(pts, depth, mat, name="xzprism"):
	"""A 2D outline in the XZ plane extruded along Y (-depth/2 .. depth/2)."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	f = [bm.verts.new((x, -depth / 2, z)) for x, z in pts]
	b = [bm.verts.new((x, depth / 2, z)) for x, z in pts]
	bm.faces.new(f)
	bm.faces.new(list(reversed(b)))
	n = len(pts)
	for i in range(n):
		j = (i + 1) % n
		bm.faces.new((f[i], f[j], b[j], b[i]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return L._obj(name, me, mat)


def on_wall(o, phi, radius, z):
	o.location = (radius * math.cos(phi), radius * math.sin(phi), z)
	o.rotation_euler = (0, 0, phi - math.pi / 2)
	return o


def bool_cut(target, cutter):
	cutter.hide_render = True
	cutter.hide_viewport = True
	mod = target.modifiers.new("cut", "BOOLEAN")
	mod.operation = "DIFFERENCE"
	mod.object = cutter
	mod.solver = "EXACT"


def at_table(u, v, z=0.0):
	return Vector((TC.x + u * TU.x - v * TU.y, TC.y + u * TU.y + v * TU.x, TZ + z))


# ------------------------------------------------------------------ materials
STONE_W = stone_mat("stone_wall")
STONE_F = stone_mat("stone_floor", polar=False, base=0.5, brick=(0.8, 0.55))
WOOD = grey(0.16, rough=0.7, name="wood")
WOOD_L = grey(0.32, rough=0.6, name="wood_light")
IRON = grey(0.08, rough=0.35, metal=0.6, name="iron")
BRASS = grey(0.55, rough=0.25, metal=1.0, name="brass")
GLASS = L.glass("bfbfbf", rough=0.02, opacity=0.08, name="glass")
PICKLE = L.lit("8a8a8a", rough=0.2, alpha=0.55, name="pickle")
FLESH = grey(0.45, rough=0.5, name="flesh")
BONE = grey(0.78, rough=0.5, name="bone")
DARK = grey(0.02, rough=0.9, name="dark")
PAPER = grey(0.85, rough=0.9, name="paper")
WAX = grey(0.9, rough=0.5, name="wax")
LEATHER = grey(0.12, rough=0.5, name="leather")
LEATHER2 = grey(0.28, rough=0.5, name="leather2")
FLAME = L.emit("ffffff", 6.0, name="flame")
SKYW = L.emit("ffffff", 2.5, name="sky")
RED = L.emit("ff0000", 2.5, name="red_potion")
RED_BREW = L.emit("ff0000", 4.0, name="red_brew")
STAINED = leaded_glass()
CAT = grey(0.01, rough=0.8, name="cat")

# ------------------------------------------------------------------ the room
# wall: an open cylinder thickened outward, windows cut out
me = bpy.data.meshes.new("wall")
bm = bmesh.new()
SEG = 96
rings = []
for zz in (0.0, WALL_H):
	rings.append([bm.verts.new((R * math.cos(2 * math.pi * i / SEG), R * math.sin(2 * math.pi * i / SEG), zz)) for i in range(SEG)])
for i in range(SEG):
	j = (i + 1) % SEG
	bm.faces.new((rings[0][i], rings[0][j], rings[1][j], rings[1][i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(me)
bm.free()
wall = L._obj("wall", me, STONE_W)
sol = wall.modifiers.new("solid", "SOLIDIFY")
sol.thickness = THICK
sol.offset = 1.0
sol.use_even_offset = True

WINDOWS = [  # (angle, width, rect height, sill, stained)
	(math.radians(60), 1.15, 2.5, 1.6, True),
	(math.radians(12), 0.62, 2.2, 1.7, False),
	(math.radians(118), 0.62, 2.2, 1.7, False),
	(math.radians(185), 0.62, 2.2, 1.7, False),
	(math.radians(255), 0.62, 2.2, 1.7, False),
	(math.radians(320), 0.62, 2.2, 1.7, False),
]
for phi, w, h, sill, stained in WINDOWS:
	c = xz_prism(lancet_poly(w, h), 3.0, None, name="wcut")
	on_wall(c, phi, R + THICK / 2, sill)
	bool_cut(wall, c)
	if stained:
		# tracery: mullion, transom, a ring in the head, and the glass
		mull = xz_prism([(-0.04, 0), (0.04, 0), (0.04, h + 0.25), (-0.04, h + 0.25)], 0.2, IRON, name="mullion")
		on_wall(mull, phi, R + 0.3, sill)
		for tz in (0.85, 1.7):
			tr = xz_prism([(-w / 2, tz), (w / 2, tz), (w / 2, tz + 0.06), (-w / 2, tz + 0.06)], 0.2, IRON, name="transom")
			on_wall(tr, phi, R + 0.3, sill)
		rg = ring((0, 0, 0), 0.32, 0.035, IRON, rot=(math.pi / 2, 0, 0))
		rg.parent = None
		hd = Vector(((R + 0.3) * math.cos(phi), (R + 0.3) * math.sin(phi), sill + h + 0.55))
		rg.location = hd
		rg.rotation_euler = (math.pi / 2, 0, phi - math.pi / 2)
		for k in range(4):
			a = k * math.pi / 2 + math.pi / 4
			sp = L.tube([(0, 0, 0), (0.32 * math.cos(a), 0, 0.32 * math.sin(a))], 0.025, IRON, name="spoke")
			sp.location = hd
			sp.rotation_euler = (0, 0, phi - math.pi / 2)
		pane = xz_prism(lancet_poly(w, h), 0.02, STAINED, name="pane")
		on_wall(pane, phi, R + 0.4, sill)
		pane.visible_shadow = False
		pane.visible_diffuse = False
		pane.visible_glossy = False
	else:
		# moonlit sky behind the plain windows
		sk = xz_prism([(-1.2, -0.5), (1.2, -0.5), (1.2, 4.5), (-1.2, 4.5)], 0.05, SKYW, name="skyplane")
		on_wall(sk, phi, R + THICK + 0.6, sill)
		sk.visible_shadow = False
		sk.visible_diffuse = False
		sk.visible_glossy = False
		# a few iron bars
		for xb in (-0.1, 0.1):
			bar = xz_prism([(xb - 0.015, 0), (xb + 0.015, 0), (xb + 0.015, h + 0.4), (xb - 0.015, h + 0.4)], 0.04, IRON, name="bar")
			on_wall(bar, phi, R + 0.45, sill)

# floor with the stair hole
floor = L.cyl(R + THICK, 0.25, (0, 0, -0.25), STONE_F, seg=96, name="floor")
HOLE = Vector((1.15, -1.55, 0))
HR = 0.95
hc = L.cyl(HR, 1.0, (HOLE.x, HOLE.y, -0.6), None, seg=48, name="holecut")
bool_cut(floor, hc)
# stair shaft below
shaft = L.lathe([(HR + 0.02, 0.0), (HR + 0.02, -6.0), (HR + 0.3, -6.0), (HR + 0.3, 0.0)], (HOLE.x, HOLE.y, -0.25), STONE_W, seg=48, name="shaft")

# roof: ring beam, rafters, king post, tie beams, boards
L.lathe([(R + THICK, WALL_H), (0.2, APEX), (0.2, APEX + 0.1), (R + THICK + 0.1, WALL_H + 0.1)], (0, 0, 0), WOOD, seg=64, name="roof")
L.tube(circle_pts((0, 0, WALL_H - 0.15), R - 0.12, 96), 0.18, WOOD, seg=4, name="ringbeam")
for k in range(12):
	a = 2 * math.pi * k / 12 + 0.13
	p0 = Vector(((R - 0.15) * math.cos(a), (R - 0.15) * math.sin(a), WALL_H - 0.2))
	p1 = Vector((0.18 * math.cos(a), 0.18 * math.sin(a), APEX - 0.3))
	d = p1 - p0
	L.box((d.length, 0.22, 0.3), tuple((p0 + p1) / 2), WOOD, rot=(0, -math.atan2(d.z, math.hypot(d.x, d.y)), a + math.pi), name="rafter")
L.cyl(0.2, APEX - 4.6, (0, 0, 4.6), WOOD, seg=8, name="kingpost")
for a in (0.13, 0.13 + math.pi / 2):
	L.box((2 * R, 0.28, 0.34), (0, 0, 5.2), WOOD, rot=(0, 0, a), name="tiebeam")
# corbels under the tie beams
for k in range(4):
	a = 0.13 + k * math.pi / 2
	L.box((0.5, 0.3, 0.3), ((R - 0.2) * math.cos(a), (R - 0.2) * math.sin(a), 4.9), STONE_W, rot=(0, 0, a), name="corbel")

# ------------------------------------------------------------------ spiral stair
L.cyl(0.1, 6.4, (HOLE.x, HOLE.y, -5.5), IRON, seg=16, name="newel")
L.sphere(0.12, (HOLE.x, HOLE.y, 0.98), IRON, name="finial")
rail = []
for k in range(26):
	th = 2.2 + k * 0.42
	zz = -0.19 * (k + 1)
	c = HOLE + Vector((0.5 * math.cos(th), 0.5 * math.sin(th), zz))
	L.box((0.85, 0.36, 0.06), tuple(c), WOOD_L, rot=(0, 0, th), name="step")
	rail.append(HOLE + Vector((0.88 * math.cos(th), 0.88 * math.sin(th), zz + 0.9)))
	if k % 2 == 0:
		L.tube([HOLE + Vector((0.88 * math.cos(th), 0.88 * math.sin(th), zz)), rail[-1]], 0.012, IRON, name="baluster")
L.tube(rail, 0.025, IRON, name="rail")
# a balustrade round half the hole at floor level
bal = []
for k in range(15):
	th = -0.4 + k * 0.22
	p = HOLE + Vector(((HR + 0.05) * math.cos(th), (HR + 0.05) * math.sin(th), 0))
	L.tube([p, p + Vector((0, 0, 0.9))], 0.014, IRON, name="baluster")
	bal.append(p + Vector((0, 0, 0.9)))
L.tube(bal, 0.03, IRON, name="handrail")

# ------------------------------------------------------------------ the long table
TC = Vector((0.15, 0.45, 0))
ANG = math.radians(20)
TU = Vector((math.cos(ANG), math.sin(ANG), 0))
TZ = 0.92
TLEN, TWID = 3.5, 1.05
L.box((TLEN, TWID, 0.1), tuple(at_table(0, 0, -0.05)), WOOD_L, rot=(0, 0, ANG), name="tabletop")
for su in (-1, 1):
	for sv in (-1, 1):
		L.lathe([(0, 0), (0.07, 0), (0.07, 0.08), (0.05, 0.12), (0.09, 0.3), (0.06, 0.5), (0.08, 0.62), (0.06, 0.75), (0.07, 0.82), (0, 0.82)], tuple(at_table(su * (TLEN / 2 - 0.15), sv * (TWID / 2 - 0.1), -TZ)), WOOD, seg=12, name="tleg")
L.box((TLEN - 0.3, 0.08, 0.08), tuple(at_table(0, 0, -TZ + 0.18)), WOOD, rot=(0, 0, ANG), name="stretcher")


def flask(u, v, r=0.12, neck=0.18, fill=0.5, red=True):
	p = at_table(u, v)
	L.lathe([(0, 0), (r * 0.5, 0.0), (r, r * 0.8), (r * 0.9, r * 1.5), (r * 0.25, r * 2.0), (r * 0.22, r * 2.0 + neck), (r * 0.27, r * 2.0 + neck + 0.01), (0, r * 2.0 + neck)], tuple(p), GLASS, seg=32, name="flask")
	if fill > 0:
		L.lathe([(0, 0), (r * 0.45, 0.005), (r * 0.9, r * 0.75 * fill * 1.4), (0, r * 0.75 * fill * 1.4)], tuple(p + Vector((0, 0, 0.005))), RED if red else PICKLE, seg=32, name="liquid")


def roundflask(c, r, fill_mat=RED, neck=0.2):
	c = Vector(c)
	prof = [(0, -r)]
	for k in range(1, 12):
		a = -math.pi / 2 + math.pi * k / 12 * 0.92
		prof.append((r * math.cos(a), r * math.sin(a)))
	prof += [(r * 0.25, r * 0.95), (r * 0.22, r + neck), (0, r + neck)]
	L.lathe([(x, z) for x, z in prof], tuple(c), GLASS, seg=32, name="rflask")
	if fill_mat is not None:
		L.lathe([(0, -r * 0.94), (r * 0.6, -r * 0.75), (r * 0.9, -r * 0.3), (r * 0.94, 0), (0, 0)], tuple(c), fill_mat, seg=32, name="rliquid")


# alembic over a burner, near end of the table
A = at_table(-1.25, 0.05)
L.cyl(0.07, 0.1, tuple(A), BRASS, seg=16, r2=0.05, name="burner")
L.lathe([(0, 0), (0.035, 0), (0.05, 0.08), (0.03, 0.17), (0, 0.22)], tuple(A + Vector((0, 0, 0.1))), FLAME, seg=12, name="bflame")
ring(A + Vector((0, 0, 0.3)), 0.12, 0.012, IRON)
for k in range(3):
	a = 2 * math.pi * k / 3
	L.tube([A + Vector((0.12 * math.cos(a), 0.12 * math.sin(a), 0.3)), A + Vector((0.18 * math.cos(a), 0.18 * math.sin(a), 0))], 0.01, IRON, name="tripod")
roundflask(A + Vector((0, 0, 0.45)), 0.16, RED, neck=0.12)
L.lathe([(0, 0), (0.07, 0), (0.12, 0.08), (0.1, 0.16), (0, 0.2)], tuple(A + Vector((0, 0, 0.72))), GLASS, seg=32, name="helm")
beak_end = at_table(-0.62, 0.3, 0.32)
L.tube([A + Vector((0.06, 0.02, 0.84)), A.lerp(beak_end, 0.5) + Vector((0, 0, 0.32)), beak_end], 0.018, GLASS, r_end=0.01, name="beak")
roundflask(at_table(-0.62, 0.3, 0.13), 0.12, RED, neck=0.14)
# retort and coil in the middle
RT = at_table(-0.15, -0.2)
L.lathe([(0, 0), (0.12, 0), (0.15, 0.04), (0.17, 0.1), (0.15, 0.16), (0.12, 0.18), (0, 0.18)], tuple(RT), WOOD, seg=24, name="retort_stand")
roundflask(RT + Vector((0, 0, 0.35)), 0.17, RED, neck=0.0)
L.tube([RT + Vector((0, 0, 0.5)), RT + Vector((0.05, 0.1, 0.62)), at_table(0.45, 0.25, 0.55), at_table(0.75, 0.32, 0.4)], 0.035, GLASS, r_end=0.012, name="retort_neck")
CO = at_table(0.75, 0.32)
L.cyl(0.015, 0.75, tuple(CO + Vector((0.18, 0, 0))), IRON, seg=8, name="coilstand")
L.tube([CO + Vector((0.12 * math.cos(k * 0.45), 0.12 * math.sin(k * 0.45), 0.4 - k * 0.012)) for k in range(30)], 0.012, GLASS, name="coil")
flask(0.78, 0.15, r=0.09, neck=0.08, fill=0.7)
# a crowd of flasks, vials and a test-tube rack
for i, (u, v, r, f) in enumerate([(0.15, 0.32, 0.11, 0.6), (0.32, -0.3, 0.08, 0.3), (-0.45, -0.32, 0.1, 0.8), (1.05, -0.28, 0.07, 0.5), (-0.9, 0.35, 0.07, 0.0)]):
	flask(u, v, r=r, neck=0.1 + 0.05 * (i % 2), fill=f)
TR = at_table(0.5, -0.05)
L.box((0.36, 0.1, 0.03), tuple(TR + Vector((0, 0, 0.12))), WOOD, rot=(0, 0, ANG), name="rack")
L.box((0.36, 0.1, 0.02), tuple(TR + Vector((0, 0, 0.01))), WOOD, rot=(0, 0, ANG), name="rackbase")
for k in range(5):
	p = TR + TU * (-0.14 + k * 0.07)
	L.cyl(0.016, 0.2, tuple(p + Vector((0, 0, 0.02))), GLASS, seg=12, name="tube")
	if k != 2:
		L.cyl(0.013, 0.05 + 0.025 * k, tuple(p + Vector((0, 0, 0.025))), RED, seg=12, name="tubefill")
# specimen jars with pickled things, far end
for k, (u, v, h) in enumerate([(1.2, 0.3, 0.32), (1.45, 0.05, 0.26), (1.3, -0.3, 0.22)]):
	p = at_table(u, v)
	r = h * 0.38
	L.lathe([(0, 0), (r, 0), (r, h * 0.88), (r * 0.8, h * 0.92), (r * 0.8, h), (0, h)], tuple(p), GLASS, seg=32, name="specjar")
	L.cyl(r * 0.86, 0.04, tuple(p + Vector((0, 0, h))), IRON, seg=24, name="lid")
	L.cyl(r * 0.94, h * 0.82, tuple(p + Vector((0, 0, 0.01))), PICKLE, seg=32, name="brine")
	if k == 0:
		L.tube([p + Vector((0.06 * math.cos(t * 0.8), 0.06 * math.sin(t * 0.8), 0.04 + t * 0.012)) for t in range(18)], 0.018, FLESH, r_end=0.006, name="snake")
	elif k == 1:
		L.sphere(0.035, tuple(p + Vector((0, 0, 0.12))), BONE, name="eye")
		L.sphere(0.015, tuple(p + Vector((0, -0.03, 0.12))), DARK, name="pupil")
	else:
		L.sphere(0.04, tuple(p + Vector((0, 0, 0.07))), FLESH, scale=(1.3, 1, 0.8), name="toad")
		for s in (-1, 1):
			L.tube([p + Vector((0.03 * s, 0, 0.05)), p + Vector((0.07 * s, 0.02, 0.03)), p + Vector((0.08 * s, -0.03, 0.02))], 0.008, FLESH, name="leg")
# books, a skull with a candle, a quill
BK = at_table(1.55, 0.35)
for k in range(4):
	L.box((0.32 - k * 0.02, 0.24, 0.07), tuple(BK + Vector((0, 0, 0.035 + k * 0.07))), [LEATHER, LEATHER2, WOOD, LEATHER][k], rot=(0, 0, ANG + RR.uniform(-0.25, 0.25)), name="book")
SK = BK + Vector((0, 0, 0.28))
L.sphere(0.1, tuple(SK + Vector((0, 0, 0.08))), BONE, scale=(1.0, 1.15, 0.95), name="cranium")
L.sphere(0.07, tuple(SK + Vector((-0.02, -0.07, 0.02))), BONE, scale=(1.0, 1.0, 0.8), name="face")
for s in (-1, 1):
	L.sphere(0.026, tuple(SK + Vector((-0.02 + 0.035 * s, -0.12, 0.04))), DARK, name="socket")
L.box((0.08, 0.06, 0.04), tuple(SK + Vector((-0.02, -0.1, -0.04))), BONE, round_=0.01, name="jaw")
L.candle(tuple(SK + Vector((0, 0.02, 0.17))), WAX, FLAME, h=0.12, r=0.025)
for k in range(5):
	L.sphere(0.012, tuple(SK + Vector((0.02 * math.cos(k), 0.02 + 0.02 * math.sin(k), 0.2 - 0.02 * k))), WAX, name="drip")
OB = at_table(-0.25, 0.32)
for s in (-1, 1):
	L.box((0.2, 0.28, 0.02), tuple(OB + Vector((0, 0, 0.012)) + Vector((-TU.y, TU.x, 0)) * 0 + TU * (s * 0.105)), LEATHER, rot=(0, s * 0.06, ANG), name="obook")
	L.box((0.18, 0.26, 0.025), tuple(OB + Vector((0, 0, 0.03)) + TU * (s * 0.1)), PAPER, rot=(0, s * 0.1, ANG), name="opages")
IP = at_table(-0.55, 0.38)
L.cyl(0.035, 0.06, tuple(IP), DARK, seg=16, name="inkpot")
L.tube([IP + Vector((0, 0, 0.04)), IP + Vector((0.05, 0.08, 0.3))], 0.004, PAPER, name="quill")
for k in range(5):
	L.leaf(0.08, 0.02, IP + Vector((0.01 * k, 0.016 * k, 0.1 + 0.04 * k)), (0, -1.0, 1.0), PAPER, name="vane")
for k in range(3):
	L.cyl(0.035, 0.4, tuple(at_table(-1.55, -0.2 + 0.08 * k, 0.04)), PAPER, rot=(math.pi / 2, 0, ANG + 0.2 * k), name="scroll")
L.lathe([(0, 0), (0.07, 0), (0.09, 0.03), (0.1, 0.08), (0.08, 0.09), (0.06, 0.03), (0, 0.03)], tuple(at_table(-0.95, -0.3)), BONE, name="mortar")

# ------------------------------------------------------------------ the cauldron on its iron brazier, with a hood
CA = Vector((-2.0, 1.45, 0))
for k in range(3):
	a = 2 * math.pi * k / 3 + 0.3
	L.tube([CA + Vector((0.5 * math.cos(a), 0.5 * math.sin(a), 0.42)), CA + Vector((0.75 * math.cos(a), 0.75 * math.sin(a), 0.15)), CA + Vector((0.8 * math.cos(a), 0.8 * math.sin(a), 0))], 0.04, IRON, name="brazier_leg")
L.lathe([(0, 0.25), (0.45, 0.3), (0.72, 0.5), (0.78, 0.62), (0.74, 0.62), (0.68, 0.52), (0, 0.4)], tuple(CA), IRON, seg=48, name="brazier")
for k in range(16):
	a = RR.uniform(0, 6.28)
	r = RR.uniform(0.3, 0.62)
	L.lathe([(0, 0), (0.07, 0.03), (0.06, 0.15), (0.03, 0.3), (0, 0.42)], tuple(CA + Vector((r * math.cos(a), r * math.sin(a), 0.48))), FLAME, seg=10, rot=(RR.uniform(-0.3, 0.3), RR.uniform(-0.3, 0.3), 0), scale=(1, 1, RR.uniform(0.6, 1.3)), name="fire")
brew = L.cauldron(tuple(CA + Vector((0, 0, 0.1))), IRON, RED_BREW, s=0.95, legs=False)
# the brew boils up in a heap of red bubbles above the rim
for k in range(34):
	a = RR.uniform(0, 6.28)
	r = RR.uniform(0.0, 0.42)
	h = 0.16 * (1 - (r / 0.45) ** 2) + RR.uniform(0, 0.05)
	L.sphere(RR.uniform(0.05, 0.1), (brew[0] + r * math.cos(a), brew[1] + r * math.sin(a), brew[2] + h), RED_BREW, scale=(1, 1, 0.75), name="bubble")
for k in range(6):
	a = RR.uniform(0, 6.28)
	L.sphere(RR.uniform(0.025, 0.05), (brew[0] + 0.3 * math.cos(a), brew[1] + 0.3 * math.sin(a), brew[2] + RR.uniform(0.35, 0.8)), RED_BREW, name="bubble")
# red fumes curling up from the brew into the hood
for k in range(3):
	rr = random.Random(500 + k)
	a0 = rr.uniform(0, 6.28)
	pts = []
	for t in range(14):
		a = a0 + t * 0.55
		rad = 0.15 + 0.12 * math.sin(t * 0.7 + k)
		pts.append(Vector(brew) + Vector((rad * math.cos(a), rad * math.sin(a), 0.05 + t * 0.12)))
	L.tube(pts[:10], 0.022, RED_BREW, r_end=0.003, seg=8, name="fume")
# a ladle and a chain-hung hood with its flue
L.tube([Vector(brew) + Vector((0.2, -0.1, -0.05)), Vector(brew) + Vector((0.55, -0.45, 0.45))], 0.02, IRON, name="ladle")
L.lathe([(0.95, 2.55), (0.9, 2.62), (0.22, 3.35), (0.18, 3.5), (0.16, 3.5), (0.2, 3.35), (0.86, 2.62), (0.9, 2.55)], tuple(CA), IRON, seg=48, name="hood")
L.cyl(0.17, WALL_H + 1.5 - 3.5, tuple(CA + Vector((0, 0, 3.5))), IRON, seg=24, name="flue")
for k in range(3):
	a = 2 * math.pi * k / 3
	L.tube([CA + Vector((0.9 * math.cos(a), 0.9 * math.sin(a), 2.58)), CA + Vector((0.2 * math.cos(a), 0.2 * math.sin(a), 4.6))], 0.012, IRON, name="hoodchain")

# ------------------------------------------------------------------ armillary sphere, telescope, chandelier, shelves
AR = Vector((2.35, 1.35, 0))
L.lathe([(0, 0), (0.28, 0), (0.25, 0.08), (0.08, 0.15), (0.06, 0.8), (0.12, 0.85), (0, 0.85)], tuple(AR), WOOD, seg=24, name="arm_stand")
AC = AR + Vector((0, 0, 1.3))
for rot in [(0, 0, 0), (math.pi / 2, 0, 0), (math.pi / 2, 0, math.pi / 2), (0.41, 0, 0.3), (math.pi / 2, 0.41, 0.9)]:
	ring(AC, 0.4, 0.015, BRASS, rot=rot)
ring(AC, 0.45, 0.03, BRASS, rot=(math.pi / 2, 0, 0.6))
L.tube([AC + Vector((0, 0, -0.55)), AC + Vector((0, 0, 0.55))], 0.01, BRASS, name="axis")
L.sphere(0.09, tuple(AC), BRASS, name="earth")
L.tube([AR + Vector((0, 0, 0.85)), AC + Vector((0, 0, -0.45))], 0.02, BRASS, name="arm_post")

phi = WINDOWS[1][0]
TE = Vector(((R - 0.9) * math.cos(phi), (R - 0.9) * math.sin(phi), 0))
for k in range(3):
	a = 2 * math.pi * k / 3 + phi
	L.tube([TE + Vector((0, 0, 1.25)), TE + Vector((0.55 * math.cos(a), 0.55 * math.sin(a), 0))], 0.022, WOOD, name="tele_leg")
tdir = Vector((math.cos(phi), math.sin(phi), 0.55)).normalized()
tb = TE + Vector((0, 0, 1.35))
L.lathe([(0, -0.6), (0.06, -0.6), (0.075, -0.3), (0.085, 0.4), (0.1, 0.42), (0.1, 0.62), (0, 0.62)], tuple(tb), BRASS, seg=24, rot=(0, 0, 0), name="telescope").rotation_euler = tdir.to_track_quat("Z", "Y").to_euler()
L.sphere(0.06, tuple(tb), IRON, name="tele_joint")

CH = at_table(0.05, 0.0, 3.0)
ring(CH, 0.75, 0.035, IRON)
ring(CH + Vector((0, 0, 0.05)), 0.3, 0.025, IRON)
for k in range(8):
	a = 2 * math.pi * k / 8
	p = CH + Vector((0.75 * math.cos(a), 0.75 * math.sin(a), 0))
	L.cyl(0.05, 0.03, tuple(p), IRON, seg=12, name="cup")
	L.candle(tuple(p + Vector((0, 0, 0.03))), WAX, FLAME, h=0.14 + 0.08 * ((k * 3) % 4) / 3, r=0.028)
	L.tube([p, CH + Vector((0, 0, 1.4))], 0.008, IRON, name="chain")
	L.tube([CH + Vector((0.3 * math.cos(a), 0.3 * math.sin(a), 0.05)), p], 0.012, IRON, name="spoke")
L.tube([CH + Vector((0, 0, 1.4)), Vector((CH.x, CH.y, 5.2))], 0.015, IRON, name="chandelier_chain")

# shelves of specimen jars and books on the back wall
for phi_s, n_sh in [(math.radians(90), 4), (math.radians(150), 3)]:
	base = Vector(((R - 0.25) * math.cos(phi_s), (R - 0.25) * math.sin(phi_s), 0))
	tang = Vector((-math.sin(phi_s), math.cos(phi_s), 0))
	for k in range(n_sh):
		z = 0.7 + k * 0.6
		L.box((1.5, 0.36, 0.05), tuple(base + Vector((0, 0, z))), WOOD, rot=(0, 0, phi_s + math.pi / 2), name="shelf")
		t = -0.65
		while t < 0.65:
			p = base + tang * t + Vector((0, 0, z + 0.025))
			kind = RR.random()
			if kind < 0.45:
				h = RR.uniform(0.2, 0.42)
				w = RR.uniform(0.04, 0.07)
				L.box((w, 0.24, h), tuple(p + Vector((0, 0, h / 2))), RR.choice([LEATHER, LEATHER2, WOOD, PAPER]), rot=(0, RR.uniform(-0.1, 0.1), phi_s + math.pi / 2), name="sbook")
				t += w + 0.01
			else:
				r = RR.uniform(0.05, 0.08)
				h = RR.uniform(0.15, 0.3)
				red = RR.random() < 0.25
				L.jar(tuple(p), GLASS, fill_mat=RED if red else PICKLE, cork_mat=WOOD, r=r, h=h, neck=0.8)
				if not red and RR.random() < 0.6:
					L.sphere(r * 0.45, tuple(p + Vector((0, 0, h * 0.35))), FLESH, scale=(1, 1, 1.3), name="pickled")
				t += 2 * r + 0.03
	for s in (-1, 1):
		L.box((0.05, 0.36, n_sh * 0.6 + 0.2), tuple(base + tang * (s * 0.77) + Vector((0, 0, (n_sh * 0.6 + 0.2) / 2 + 0.3))), WOOD, rot=(0, 0, phi_s + math.pi / 2), name="shelfside")

# floor clutter: books, a chest, a crate of bottles, a black cat in the light
for k in range(5):
	L.box((0.34, 0.26, 0.08), (-2.3 + 0.03 * k, -1.2, 0.04 + k * 0.08), [LEATHER, LEATHER2, WOOD_L, LEATHER, WOOD][k], rot=(0, 0, 0.3 + RR.uniform(-0.3, 0.3)), name="fbook")
L.box((0.9, 0.55, 0.55), (-0.2, 3.2, 0.28), WOOD, rot=(0, 0, 0.1), round_=0.02, name="chest")
L.box((0.92, 0.57, 0.05), (-0.2, 3.2, 0.57), IRON, rot=(0, 0, 0.1), name="chestband")
for k in range(4):
	L.bottle((-0.45 + k * 0.17, 3.15, 0.6), GLASS, RED, WOOD, s=0.5)
CT = Vector((-0.75, -0.85, 0))
L.sphere(0.16, tuple(CT + Vector((0, 0, 0.17))), CAT, scale=(1.0, 0.8, 1.15), name="cat_body")
L.sphere(0.1, tuple(CT + Vector((0.03, -0.04, 0.42))), CAT, name="cat_head")
for s in (-1, 1):
	L.cyl(0.035, 0.08, tuple(CT + Vector((0.03 + 0.055 * s, -0.04, 0.49))), CAT, seg=8, r2=0.0, rot=(0, 0.25 * s, 0), name="cat_ear")
L.tube([CT + Vector((0.1, 0.1, 0.05)), CT + Vector((0.28, 0.12, 0.02)), CT + Vector((0.38, -0.05, 0.03)), CT + Vector((0.35, -0.2, 0.1))], 0.025, CAT, r_end=0.015, name="cat_tail")

# ------------------------------------------------------------------ light and camera
L.camera((-2.35, -2.5, 1.1), (1.0, 1.5, 1.95), lens=16, roll=math.radians(-7))
L.world("000000", strength=0.0, fog=0.0)
# haze: a volume filling the room only
hz_m, hz_nt, hz_out = L._mat("haze")
hv = hz_nt.nodes.new("ShaderNodeVolumePrincipled")
hv.inputs["Density"].default_value = 0.09
hz_nt.links.new(hv.outputs[0], hz_out.inputs["Volume"])

phi = WINDOWS[0][0]
wc = Vector(((R + 0.35) * math.cos(phi), (R + 0.35) * math.sin(phi), WINDOWS[0][3] + 1.6))
tgt = Vector((-0.6, -0.55, 0.5))
src = wc + (wc - tgt).normalized() * 5.0
# the haze lives only along the beam, so the rest of the room stays black
dirv = (tgt - wc).normalized()
floor_hit = wc + dirv * (wc.z / -dirv.z)
blen = (floor_hit - wc).length + 0.6
haze = L.box((2.4, 1.9, blen), tuple((wc + floor_hit) / 2), hz_m, name="haze")
haze.rotation_euler = dirv.to_track_quat("Z", "Y").to_euler()
haze.visible_shadow = False
moon = L.spot(tuple(src), tuple(tgt), energy=60000, color="ffffff", angle=16, blend=0.05, radius=0.02)
for o in bpy.data.objects:
	if o.name.startswith(("fire", "bflame", "cflame", "fume", "bubble", "brew")):
		o.visible_diffuse = False
L.point(tuple(Vector(brew) + Vector((0.0, -0.75, -0.25))), energy=110, color="ffffff", radius=0.15)
L.point(tuple(Vector(brew) + Vector((0, 0, 0.5))), energy=60, color="ffffff", radius=0.1)
L.point(tuple(CH + Vector((0, 0, 0.3))), energy=35, color="ffffff", radius=0.3)
L.point(tuple(SK + Vector((0, 0, 0.35))), energy=12, color="ffffff", radius=0.05)
# thin moonlight rims through the plain windows
for phi_w, w, h, sill, st in WINDOWS[1:]:
	p = Vector(((R + 2.5) * math.cos(phi_w), (R + 2.5) * math.sin(phi_w), sill + 3.0))
	L.spot(tuple(p), (0, 0, 0.8), energy=3000, color="ffffff", angle=10, blend=0.05, radius=0.02)

if WORKBENCH:
	L.engine_workbench()
	for m in bpy.data.materials:
		if m.node_tree:
			for n in m.node_tree.nodes:
				if n.type in ("BSDF_PRINCIPLED", "EMISSION", "BSDF_DIFFUSE"):
					m.diffuse_color = n.inputs[0].default_value
					break
else:
	# Cycles: EEVEE's volumetrics crawl on this software-GL machine
	L.engine_cycles(samples=SAMPLES, transform="Standard", look_="None")
	cy = bpy.context.scene.cycles
	cy.max_bounces = 4
	cy.diffuse_bounces = 0
	cy.glossy_bounces = 2
	cy.transmission_bounces = 2
	cy.transparent_max_bounces = 12
	cy.volume_bounces = 0
	cy.volume_step_rate = 6.0
	cy.caustics_reflective = False
	cy.caustics_refractive = False
	bpy.context.scene.render.threads_mode = "FIXED"
	bpy.context.scene.render.threads = 4
	# Ink lines come from clean passes (object index, normal, depth) made by a
	# second, haze-free render, since the haze speckles the depth pass.
	# (Freestyle took minutes on this many curved meshes.)
	sc = bpy.context.scene
	vl = bpy.context.view_layer
	for i, o in enumerate(bpy.data.objects):
		o.pass_index = i + 1
	vl.use_pass_z = True
	vl.use_pass_normal = True
	vl.use_pass_object_index = True
	sc.use_nodes = True
	nt = sc.node_tree
	rl = nt.nodes.get("Render Layers")
	fo = nt.nodes.new("CompositorNodeOutputFile")
	base = os.path.basename(os.path.splitext(L.OUT)[0])
	fo.base_path = os.path.dirname(os.path.abspath(L.OUT))
	fo.format.file_format = "PNG"
	fo.format.color_depth = "16"
	fo.format.color_mode = "RGB"
	fo.file_slots.clear()
	for tag in ("depth", "normal", "index"):
		fo.file_slots.new(base + "_" + tag)
	for i in (0, 2):
		sl = fo.file_slots[i]
		sl.use_node_format = False
		sl.format.file_format = "PNG"
		sl.format.color_depth = "16"
		sl.format.color_mode = "BW"
	inv = nt.nodes.new("CompositorNodeMath")
	inv.operation = "DIVIDE"
	inv.inputs[0].default_value = 1.0
	nt.links.new(rl.outputs["Depth"], inv.inputs[1])
	nt.links.new(inv.outputs[0], fo.inputs[0])
	add = nt.nodes.new("CompositorNodeMixRGB")
	add.blend_type = "ADD"
	add.inputs[0].default_value = 1.0
	add.inputs[2].default_value = (1, 1, 1, 1)
	nt.links.new(rl.outputs["Normal"], add.inputs[1])
	half = nt.nodes.new("CompositorNodeMixRGB")
	half.blend_type = "MULTIPLY"
	half.inputs[0].default_value = 1.0
	half.inputs[2].default_value = (0.5, 0.5, 0.5, 1)
	nt.links.new(add.outputs[0], half.inputs[1])
	nt.links.new(half.outputs[0], fo.inputs[1])
	idx = nt.nodes.new("CompositorNodeMath")
	idx.operation = "DIVIDE"
	idx.inputs[1].default_value = 4096.0
	nt.links.new(rl.outputs["IndexOB"], idx.inputs[0])
	nt.links.new(idx.outputs[0], fo.inputs[2])
	fo.mute = True
L.render()
if not WORKBENCH:
	# the pass render: no haze, few samples, file output on, view as raw data
	haze.hide_render = True
	sc.cycles.samples = 2
	sc.cycles.use_denoising = False
	sc.render.filter_size = 0.01
	sc.view_settings.view_transform = "Raw" if "Raw" in [i.identifier for i in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Standard"
	fo.mute = False
	sc.render.filepath = os.path.join(fo.base_path, "_scratch_" + base + ".png")
	bpy.ops.render.render(write_still=False)
	print("PASSES", fo.base_path, base)
