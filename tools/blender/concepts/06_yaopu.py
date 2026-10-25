"""Concept 06: a Chinese herbal medicine shop (中药铺) as an ink-wash painting.

A wall of a hundred little drawers (百子柜), a long counter with a brass hand
scale, paper packets, an abacus and baskets of roots, a clay decoction pot on
a charcoal stove, a moon gate onto a misty courtyard, red paper lanterns.

The 3D scene only gives the painting its bones. This script renders four
passes with EEVEE from one orthographic, frontal camera:

	<out>_shade.png  soft grey shading (ink tone per material)
	<out>_line.png   Freestyle brush lines on white
	<out>_mask.png   colour masks: R vermilion, G plant green, B ochre wood
	<out>_depth.png  distance from the camera (for the misty courtyard)
	<out>_meta.json  screen positions the painter needs (steam, seal)

and 06_yaopu_post.py paints them onto rice paper.

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/06_yaopu.py -- out.png 1600
	python3 tools/blender/concepts/06_yaopu_post.py out.png final.png
"""
import os, sys, math, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, bmesh
from mathutils import Vector
import lib as L

V = Vector
L.reset()
rnd = random.Random(5)
BASE = os.path.splitext(L.OUT)[0]
# YAOPU_PASSES=line,mask re-renders only some passes
PASSES = os.environ.get("YAOPU_PASSES", "shade,mask,depth,line").split(",")

# ------------------------------------------------------------------ materials
# Each material carries an ink tone (1 = paper white, 0 = black) and a colour
# channel for the mask pass ("r" vermilion, "g" green, "b" ochre, "" none).
MATS = []


def M(tone, hue="", hue_amt=1.0, name="m"):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	MATS.append((m, tone, hue, hue_amt))
	return m


def _clear(m):
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	return nt, nt.nodes.new("ShaderNodeOutputMaterial")


def build_shade(m, tone):
	nt, out = _clear(m)
	d = nt.nodes.new("ShaderNodeBsdfDiffuse")
	d.inputs["Color"].default_value = (1, 1, 1, 1)
	s2r = nt.nodes.new("ShaderNodeShaderToRGB")
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.interpolation = "EASE"
	e0, e1 = ramp.color_ramp.elements
	e0.position, e1.position = 0.05, 0.75
	g = tone ** 2.2
	e0.color = (g * 0.45, g * 0.45, g * 0.45, 1)
	e1.color = (g, g, g, 1)
	em = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(d.outputs[0], s2r.inputs[0])
	nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
	nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
	nt.links.new(em.outputs[0], out.inputs["Surface"])


def build_flat(m, rgb):
	nt, out = _clear(m)
	em = nt.nodes.new("ShaderNodeEmission")
	em.inputs["Color"].default_value = list(rgb) + [1]
	nt.links.new(em.outputs[0], out.inputs["Surface"])


def build_depth(m, near, far):
	nt, out = _clear(m)
	cd = nt.nodes.new("ShaderNodeCameraData")
	mr = nt.nodes.new("ShaderNodeMapRange")
	mr.inputs["From Min"].default_value = near
	mr.inputs["From Max"].default_value = far
	em = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(cd.outputs["View Z Depth"], mr.inputs["Value"])
	nt.links.new(mr.outputs["Result"], em.inputs["Color"])
	nt.links.new(em.outputs[0], out.inputs["Surface"])


wall = M(0.97, name="wall")
floor_m = M(0.93, name="floor")
wood = M(0.45, "b", 0.8, name="wood")
wood_d = M(0.2, "b", 0.6, name="wood_d")
wood_l = M(0.72, "b", 0.6, name="wood_l")
wood_v = [M(t, "b", 0.8, name="woodv") for t in (0.56, 0.62, 0.68, 0.74)]
gap = M(0.12, name="gap")
label = M(0.95, name="label")
brass = M(0.42, "b", 0.5, name="brass")
paper = M(0.96, name="paper")
paper_d = M(0.86, "b", 0.25, name="paper_d")
string = M(0.35, name="string")
clay = M(0.48, "b", 0.4, name="clay")
clay_d = M(0.2, name="clay_d")
brew = M(0.08, name="brew")
coal = M(0.15, name="coal")
ember = M(0.35, "r", 0.8, name="ember")
porcelain = M(0.94, name="porcelain")
blue = M(0.45, name="blueglaze")
celadon = M(0.8, "g", 0.35, name="celadon")
bamboo = M(0.72, "b", 0.5, name="bamboo")
root = M(0.68, "b", 0.7, name="root")
herb_d = M(0.4, "g", 0.3, name="herbd")
herb_l = M(0.6, "b", 0.4, name="herbl")
leaf = M(0.3, "g", 0.9, name="leaf")
leaf_l = M(0.55, "g", 0.8, name="leafl")
pine = M(0.16, "g", 0.7, name="pine")
bark = M(0.18, name="bark")
lantern = M(0.6, "r", 1.0, name="lantern")
lantern_cap = M(0.25, name="lanterncap")
tassel = M(0.5, "r", 0.9, name="tassel")
plaque_m = M(0.15, name="plaque")
plaque_f = M(0.5, "b", 0.6, name="plaquef")
gold = M(0.85, "b", 0.4, name="gold")
stone = M(0.6, name="stone")
far_wall = M(0.9, name="farwall")
bead = M(0.25, name="bead")
ink = M(0.1, name="ink")
flower = M(0.92, "r", 0.25, name="flower")
fan = M(0.78, "b", 0.6, name="fan")

lines_off = []          # objects drawn without lines (boneless washes)

def noline(objs):
	if not isinstance(objs, (list, tuple)):
		objs = [objs]
	lines_off.extend(objs)
	return objs


class Track:
	def __enter__(self):
		self.before = set(bpy.data.objects)
		return self

	def __exit__(self, *a):
		self.objs = [o for o in bpy.data.objects if o not in self.before]


def group(objs, loc, rot=(0, 0, 0), scale=1.0):
	e = bpy.data.objects.new("grp", None)
	bpy.context.collection.objects.link(e)
	for o in objs:
		o.parent = e
	e.location = loc
	e.rotation_euler = rot
	e.scale = (scale, scale, scale)
	return e


def torus(R, r, loc, mat, rot=(0, 0, 0), seg=32, name="torus"):
	pts = [(R * math.cos(2 * math.pi * i / seg), R * math.sin(2 * math.pi * i / seg), 0) for i in range(seg + 1)]
	o = L.tube(pts, r, mat, seg=8, name=name)
	o.location = loc
	o.rotation_euler = rot
	return o


# ------------------------------------------------------------------ room
BACK = 2.6
noline([L.box((14, 0.1, 8), (0, BACK + 0.05, 4), wall, name="backwall"), L.box((16, 30, 0.1), (0, -10, -0.05), floor_m, name="floor")])

# the hundred-drawer cabinet
CX0, CX1 = -4.0, 0.55
COLS, ROWS = 13, 9
DW = (CX1 - CX0) / COLS
BASE_H = 0.62
DH = 0.215
CAB_TOP = BASE_H + ROWS * DH
CFRONT = BACK - 0.5
L.box((CX1 - CX0 + 0.12, 0.5, CAB_TOP + 0.04), ((CX0 + CX1) / 2, BACK - 0.25, (CAB_TOP + 0.04) / 2), wood_d, name="carcass")
# cornice
L.box((CX1 - CX0 + 0.3, 0.62, 0.07), ((CX0 + CX1) / 2, BACK - 0.27, CAB_TOP + 0.075), wood, name="cornice")
L.box((CX1 - CX0 + 0.4, 0.68, 0.05), ((CX0 + CX1) / 2, BACK - 0.27, CAB_TOP + 0.135), wood_d, name="cornice2")
PULLED = {(2, 3): 0.14, (5, 9): 0.2, (6, 1): 0.1, (3, 11): 0.12}
for r in range(ROWS):
	for c in range(COLS):
		x = CX0 + (c + 0.5) * DW
		z = BASE_H + (r + 0.5) * DH
		out_ = 0.0
		if (r, c) in PULLED:
			out_ = PULLED[(r, c)]
			L.box((DW - 0.03, out_, DH - 0.04), (x, CFRONT - out_ / 2, z - 0.005), wood_l, name="drawerside")
		L.box((DW - 0.025, 0.03, DH - 0.025), (x, CFRONT - 0.015 - out_, z), rnd.choice(wood_v), name="drawer")
		lx = x + rnd.uniform(-0.01, 0.01)
		L.box((DW * rnd.uniform(0.38, 0.46), 0.006, DH * 0.32), (lx, CFRONT - 0.032 - out_, z + DH * 0.17), label, name="label")
		L.sphere(0.016, (x, CFRONT - 0.04 - out_, z - DH * 0.14), brass, sub=1, name="pull")
# cupboard doors below
for c in range(4):
	w = (CX1 - CX0) / 4
	x = CX0 + (c + 0.5) * w
	L.box((w - 0.04, 0.03, BASE_H - 0.12), (x, CFRONT - 0.015, BASE_H / 2 + 0.02), wood, name="door")
	L.box((w - 0.24, 0.01, BASE_H - 0.3), (x, CFRONT - 0.035, BASE_H / 2 + 0.02), wood_l, name="doorpanel")
	L.sphere(0.02, (x + (w / 2 - 0.08) * (1 if c % 2 else -1), CFRONT - 0.045, BASE_H / 2), brass, sub=1, name="knob")
# jars and boxes on top of the cabinet
for i, x in enumerate((-3.7, -3.35, -2.6, -1.5, -1.15, -0.2, 0.25)):
	h = 0.32 if i % 3 else 0.42
	z0 = CAB_TOP + 0.16
	if i % 2:
		L.lathe([(0, 0), (0.08, 0), (0.12, h * 0.4), (0.1, h * 0.8), (0.06, h * 0.9), (0.065, h), (0, h)], (x, BACK - 0.25, z0), porcelain if i % 3 else blue, name="topjar")
		L.lathe([(0, 0), (0.07, 0), (0.07, 0.03), (0.03, 0.06), (0.012, 0.09), (0, 0.09)], (x, BACK - 0.25, z0 + h), porcelain, name="topjarlid")
	else:
		L.box((0.36, 0.3, 0.16), (x, BACK - 0.25, z0 + 0.08), wood_l, name="topbox")
		L.box((0.38, 0.32, 0.03), (x, BACK - 0.25, z0 + 0.175), wood, name="topboxlid")

# hanging plaque above the cabinet (no text)
PX, PZ = (CX0 + CX1) / 2, CAB_TOP + 0.95
L.box((2.4, 0.08, 0.62), (PX, BACK - 0.08, PZ), plaque_f, name="plaque")
L.box((2.15, 0.02, 0.42), (PX, BACK - 0.13, PZ), plaque_m, name="plaqueboard")
for sx in (-1, 1):
	L.tube([(PX + sx * 0.8, BACK - 0.06, PZ + 0.31), (PX + sx * 0.4, BACK - 0.03, PZ + 0.75)], 0.008, string, name="plaquecord")

# moon gate in a wall segment on the right
GX, GZ, GR = 2.55, 1.2, 1.08
gate_wall = L.box((3.4, 0.24, 7.0), (GX, BACK - 0.12, 3.5), wall, name="gatewall")
noline(gate_wall)
cutter = L.cyl(GR, 0.6, (GX, BACK + 0.2, GZ), None, seg=64, rot=(math.pi / 2, 0, 0), name="gatecut")
cutter.hide_render = cutter.hide_viewport = True
md = gate_wall.modifiers.new("gate", "BOOLEAN")
md.operation = "DIFFERENCE"
md.object = cutter
ring = [(GX + (GR + 0.05) * math.cos(a), BACK - 0.25, GZ + (GR + 0.05) * math.sin(a)) for a in [2 * math.pi * i / 64 for i in range(65)]]
L.tube(ring, 0.05, wood_d, seg=8, name="gatering")
L.box((GR * 1.5, 0.3, 0.06), (GX, BACK - 0.12, 0.13), stone, name="threshold")
# the old back wall is not there behind the gate: hide it with a hole too
cut2 = L.cyl(GR, 0.6, (GX, BACK + 0.2, GZ), None, seg=64, rot=(math.pi / 2, 0, 0), name="gatecut2")
cut2.hide_render = cut2.hide_viewport = True
bw = bpy.data.objects["backwall"]
md = bw.modifiers.new("gate", "BOOLEAN")
md.operation = "DIFFERENCE"
md.object = cut2
# lattice window high on the left wall end
LWX, LWZ = 0.98, 2.45
L.box((0.7, 0.06, 0.9), (LWX, BACK - 0.03, LWZ), wood_d, name="latticeframe")
L.box((0.6, 0.02, 0.8), (LWX, BACK - 0.065, LWZ), paper, name="latticepaper")
for i in range(1, 6):
	L.box((0.012, 0.03, 0.8), (LWX - 0.3 + i * 0.1, BACK - 0.08, LWZ), wood_d, name="lat")
for i in range(1, 8):
	L.box((0.6, 0.03, 0.012), (LWX, BACK - 0.08, LWZ - 0.4 + i * 0.1), wood_d, name="lat")

# the courtyard beyond the gate: bamboo, a scholar's rock, a far wall (no lines)
with Track() as t:
	L.box((8, 0.2, 3.0), (GX, BACK + 4.5, 1.5), far_wall, name="farwall")
	L.box((8, 0.5, 0.15), (GX, BACK + 4.5, 3.05), wood_d, name="farroof")
	L.box((8, 6, 0.05), (GX, BACK + 2.8, 0.0), floor_m, name="yard")
	for i in range(9):
		x = GX - 1.4 + i * 0.33 + rnd.uniform(-0.1, 0.1)
		y = BACK + 2.2 + rnd.uniform(-0.6, 0.8)
		h = rnd.uniform(2.6, 4.0)
		lean = rnd.uniform(-0.25, 0.25)
		pts = [V((x + lean * (k / 8) ** 2, y, h * k / 8)) for k in range(9)]
		L.tube(pts, 0.035, leaf_l, r_end=0.02, seg=8, name="bamboo")
		for k in range(3, 9):
			p = pts[k]
			for j in range(3):
				a = rnd.uniform(0, 6.28)
				L.leaf(0.28, 0.035, p, (0, rnd.uniform(0.2, 0.7), a), leaf_l, curl=0.1, name="bleaf")
	L.lathe([(0, 0), (0.45, 0), (0.55, 0.4), (0.3, 0.8), (0.42, 1.2), (0.2, 1.5), (0, 1.55)], (GX + 0.9, BACK + 1.6, 0), stone, seg=12, name="rock")
noline(t.objs)

# ------------------------------------------------------------------ counter
KX0, KX1, KY, KH = -3.4, 0.9, 0.95, 0.95
KD = 0.62
L.box((KX1 - KX0, KD - 0.06, KH - 0.06), ((KX0 + KX1) / 2, KY, (KH - 0.06) / 2), wood, name="counter")
L.box((KX1 - KX0 + 0.12, KD + 0.06, 0.06), ((KX0 + KX1) / 2, KY, KH - 0.03), wood_d, name="countertop")
L.box((KX1 - KX0 + 0.04, KD, 0.08), ((KX0 + KX1) / 2, KY, 0.04), wood_d, name="plinth")
for i in range(5):
	w = (KX1 - KX0) / 5
	x = KX0 + (i + 0.5) * w
	L.box((w - 0.16, 0.01, KH - 0.3), (x, KY - KD / 2 + 0.025, KH / 2), wood_l, name="cpanel")
	L.box((w - 0.3, 0.012, KH - 0.45), (x, KY - KD / 2 + 0.018, KH / 2), wood, name="cpanel2")
TOP = KH

# steelyard hand scale hanging from a little stand
SX = -0.35
L.box((0.22, 0.16, 0.03), (SX, KY + 0.1, TOP + 0.015), wood_d, name="standbase")
L.cyl(0.015, 0.62, (SX, KY + 0.1, TOP), wood_d, seg=10, name="standpost")
L.tube([(SX, KY + 0.1, TOP + 0.6), (SX - 0.22, KY + 0.08, TOP + 0.62)], 0.012, wood_d, name="standarm")
HX = SX - 0.2
L.tube([(HX, KY + 0.08, TOP + 0.61), (HX, KY + 0.08, TOP + 0.48)], 0.003, string, name="hang")
L.tube([(HX - 0.12, KY + 0.08, TOP + 0.47), (HX + 0.4, KY + 0.08, TOP + 0.5)], 0.007, brass, r_end=0.004, name="beam")
L.lathe([(0, 0), (0.09, 0.0), (0.11, 0.025), (0.1, 0.03), (0, 0.01)], (HX - 0.12, KY + 0.08, TOP + 0.24), brass, name="pan")
for a in (0.3, 2.4, 4.4):
	L.tube([(HX - 0.12, KY + 0.08, TOP + 0.47), (HX - 0.12 + 0.1 * math.cos(a), KY + 0.08 + 0.1 * math.sin(a), TOP + 0.265)], 0.0025, string, name="panstring")
L.tube([(HX + 0.27, KY + 0.08, TOP + 0.49), (HX + 0.27, KY + 0.08, TOP + 0.4)], 0.003, string, name="weightstring")
L.lathe([(0, 0), (0.025, 0), (0.03, 0.02), (0.02, 0.05), (0, 0.06)], (HX + 0.27, KY + 0.08, TOP + 0.34), brass, name="weight")
L.sphere(0.012, (HX - 0.15, KY + 0.08, TOP + 0.265), herb_d, sub=1, name="dose")

# paper packets, stacked and tied
def packet(loc, s=1.0, rot=0.0):
	with Track() as t:
		L.box((0.16, 0.12, 0.05), (0, 0, 0.025), paper_d)
		L.lathe([(0, 0), (0.09, 0), (0, 0.05)], (0, 0, 0.05), paper_d, seg=4, rot=(0, 0, math.pi / 4), scale=(0.95, 0.72, 1))
		L.tube([(-0.081, 0, 0.0), (-0.081, 0, 0.05), (0, 0, 0.1), (0.081, 0, 0.05), (0.081, 0, 0.0)], 0.003, string)
		L.tube([(0, -0.061, 0.0), (0, -0.061, 0.05), (0, 0, 0.1), (0, 0.061, 0.05), (0, 0.061, 0.0)], 0.003, string)
	return group(t.objs, loc, (0, 0, rot), s)


for i, (x, y, n) in enumerate(((-1.0, 0.85, 3), (-1.2, 1.05, 2), (-0.8, 1.08, 1), (0.25, 0.8, 1))):
	for k in range(n):
		packet((x + rnd.uniform(-0.01, 0.01), y, TOP + k * 0.052), rot=rnd.uniform(-0.2, 0.2))
# an open sheet with a dose of herbs on it
L.box((0.3, 0.3, 0.003), (-1.55, 0.85, TOP + 0.002), paper, rot=(0, 0, 0.3), name="sheet")
for i in range(18):
	L.sphere(rnd.uniform(0.012, 0.025), (-1.55 + rnd.uniform(-0.06, 0.06), 0.85 + rnd.uniform(-0.06, 0.06), TOP + 0.01), herb_d if i % 2 else herb_l, scale=(1.4, 1, 0.5), sub=1, name="dosebit")

# the abacus
AX = -2.3
L.box((0.5, 0.2, 0.03), (AX, 0.82, TOP + 0.015), wood_d, rot=(0, 0, 0.05), name="abacusbase")
with Track() as t:
	for sx in (-1, 1):
		L.box((0.025, 0.18, 0.035), (sx * 0.25, 0, 0.0), wood_d)
	for sy in (-1, 1):
		L.box((0.52, 0.02, 0.035), (0, sy * 0.09, 0.0), wood_d)
	L.box((0.5, 0.012, 0.03), (0, 0.035, 0.0), wood_d)
	for i in range(11):
		x = -0.22 + i * 0.044
		L.cyl(0.002, 0.18, (x, -0.09, 0.0), brass, seg=4, rot=(-math.pi / 2, 0, 0))
		for k in range(5):
			y = -0.075 + k * 0.022 + (0.02 if (i * 3 + k) % 4 == 0 else 0)
			if y < 0.03:
				L.sphere(0.012, (x, y, 0.0), bead, scale=(1, 0.6, 1), sub=1)
		for k in range(2):
			L.sphere(0.012, (x, 0.055 + k * 0.022, 0.0), bead, scale=(1, 0.6, 1), sub=1)
group(t.objs, (AX, 0.82, TOP + 0.05), (0.6, 0, 0.05))

# brush pot, brushes, inkstone
L.cyl(0.05, 0.13, (-2.9, 1.05, TOP), blue, seg=20, name="brushpot")
for i in range(4):
	a = i * 1.6
	L.tube([(-2.9, 1.05, TOP + 0.05), (-2.9 + 0.05 * math.cos(a), 1.05 + 0.03 * math.sin(a), TOP + 0.3)], 0.005, bamboo, name="brush")
L.box((0.14, 0.2, 0.025), (-2.7, 0.8, TOP + 0.012), stone, name="inkstone")
L.box((0.08, 0.06, 0.004), (-2.7, 0.86, TOP + 0.026), ink, name="inkpool")

# flat bamboo baskets with ginseng and slices
def basket(loc, r=0.22):
	x, y, z = loc
	L.lathe([(0, 0), (r * 0.9, 0), (r, 0.04), (r * 0.96, 0.045), (r * 0.86, 0.008), (0, 0.008)], loc, bamboo, seg=40, name="basket")
	return (x, y, z + 0.01)


def ginseng(p, s, rot, seed):
	rr = random.Random(seed)
	with Track() as t:
		body = [V((0, 0, 0)), V((0.05, 0.005, 0)), V((0.11, -0.005, 0))]
		L.tube(body, 0.022, root, r_end=0.016, seg=8)
		for k in range(3):
			a = rr.uniform(-0.6, 0.6)
			st = body[-1]
			L.tube([st, st + V((0.06, a * 0.06, 0)), st + V((0.12, a * 0.14, 0)), st + V((0.17, a * 0.2 + rr.uniform(-0.03, 0.03), 0))], 0.012, root, r_end=0.002, seg=6)
		L.tube([V((0, 0, 0)), V((-0.04, 0.0, 0.0)), V((-0.06, 0.01, 0))], 0.01, root, r_end=0.006, seg=6)
	group(t.objs, p, (0, 0, rot), s)


b1 = basket((-1.85, 1.0, TOP), 0.25)
for i in range(3):
	ginseng((b1[0] - 0.12 + i * 0.04, b1[1] - 0.06 + i * 0.06, b1[2] + 0.02), 1.0, 0.2 + i * 0.3, i)
b2 = basket((0.55, 1.05, TOP), 0.22)
for i in range(16):
	a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.15)
	L.cyl(rnd.uniform(0.02, 0.035), 0.008, (b2[0] + r * math.cos(a), b2[1] + r * math.sin(a), b2[2] + 0.005 * (i % 3)), herb_l, seg=10, name="slice")

# ceramic jars on the counter
for x, h, m in ((-3.15, 0.3, blue), (0.0, 0.22, celadon), (-1.35, 0.18, porcelain)):
	L.lathe([(0, 0), (0.07, 0), (0.11, h * 0.35), (0.1, h * 0.75), (0.06, h * 0.9), (0.065, h), (0, h)], (x, 1.1, TOP), m, name="jar")
	L.lathe([(0, 0), (0.07, 0), (0.07, 0.025), (0.03, 0.05), (0.012, 0.075), (0, 0.075)], (x, 1.1, TOP + h), m, name="jarlid")

# a medicine grinder (boat trough and wheel) at the left end
GRX = -3.0
L.lathe([(0, 0), (0.06, 0), (0.08, 0.06), (0.03, 0.065), (0, 0.07)], (GRX, 0.75, TOP), clay_d, seg=20, scale=(3.4, 0.9, 1), name="trough")
L.cyl(0.075, 0.025, (GRX + 0.05, 0.74, TOP + 0.09), clay_d, seg=24, rot=(math.pi / 2, 0, 0), name="wheel")
L.tube([(GRX + 0.05, 0.6, TOP + 0.09), (GRX + 0.05, 0.88, TOP + 0.09)], 0.008, wood_d, name="axle")

# orchid at the right end of the counter
op = L.pot((0.78, 0.85, TOP), celadon, r=0.08, h=0.12)
for i in range(9):
	a = i * 0.7 + rnd.uniform(-0.2, 0.2)
	ln = rnd.uniform(0.25, 0.45)
	pts = [V(op) + V((0, 0, 0)), V(op) + V((0.35 * ln * math.cos(a), 0.15 * ln * math.sin(a), 0.6 * ln)), V(op) + V((0.8 * ln * math.cos(a), 0.3 * ln * math.sin(a), 0.55 * ln)), V(op) + V((1.0 * ln * math.cos(a), 0.4 * ln * math.sin(a), 0.25 * ln))]
	L.tube(pts, 0.008, leaf, r_end=0.001, seg=4, name="orchidleaf")
spike = [V(op) + V((0.0, 0, 0)), V(op) + V((-0.06, 0, 0.3)), V(op) + V((-0.15, 0, 0.42)), V(op) + V((-0.25, 0, 0.44))]
L.tube(spike, 0.004, leaf, seg=4, name="orchidspike")
for k in range(4):
	p = spike[1].lerp(spike[3], 0.25 + k * 0.25)
	for j in range(4):
		a = j * math.pi / 2 + 0.4
		L.leaf(0.035, 0.014, p, (0, -0.3, a), flower, curl=0.2, name="petal")

# ------------------------------------------------------------------ floor things
# charcoal stove and decoction pot, a palm-leaf fan, a bowl of dark brew
stove_t = Track().__enter__()
STX, STY = 1.95, -0.55
L.lathe([(0, 0), (0.2, 0), (0.22, 0.05), (0.2, 0.42), (0.23, 0.46), (0.23, 0.5), (0, 0.5)], (STX, STY, 0), clay, seg=40, name="stove")
mouth = L.box((0.16, 0.2, 0.12), (STX, STY - 0.18, 0.2), coal, name="stovemouth")
for i in range(5):
	L.sphere(0.03, (STX - 0.05 + i * 0.025, STY - 0.2, 0.17 + 0.01 * (i % 2)), ember, sub=1, name="ember")
POT = V((STX, STY, 0.5))
L.lathe([(0, 0), (0.1, 0), (0.17, 0.08), (0.18, 0.15), (0.13, 0.25), (0.11, 0.27), (0.12, 0.29), (0, 0.29)], POT, clay_d, seg=40, name="pot")
L.lathe([(0, 0), (0.12, 0), (0.1, 0.03), (0.03, 0.05), (0.015, 0.08), (0, 0.08)], POT + V((0, 0, 0.29)), clay_d, seg=32, name="potlid")
L.tube([POT + V((0.15, 0, 0.12)), POT + V((0.25, 0, 0.18)), POT + V((0.3, 0, 0.23))], 0.022, clay_d, r_end=0.012, seg=10, name="spout")
L.tube([POT + V((-0.15, 0.0, 0.17)), POT + V((-0.4, -0.05, 0.22))], 0.022, clay_d, r_end=0.018, seg=10, name="handle")
L.box((0.36, 0.36, 0.03), (STX + 0.5, STY - 0.15, 0.015), wood_d, name="tray")
L.lathe([(0, 0), (0.05, 0), (0.09, 0.05), (0.095, 0.06), (0, 0.04)], (STX + 0.5, STY - 0.15, 0.03), porcelain, seg=32, name="bowl")
L.cyl(0.085, 0.005, (STX + 0.5, STY - 0.15, 0.075), brew, seg=24, name="bowlbrew")
L.box((0.2, 0.04, 0.02), (STX + 0.55, STY - 0.02, 0.04), porcelain, rot=(0, 0, 0.3), name="spoon")
with Track() as t:
	L.cyl(0.2, 0.01, (0, 0, 0), fan, seg=24, rot=(math.pi / 2, 0, 0))
	for i in range(9):
		a = math.pi * 0.15 + i * math.pi * 0.7 / 8
		L.tube([(0, -0.012, -0.2), (0.19 * math.cos(a), -0.012, 0.19 * math.sin(a) - 0.0)], 0.002, bamboo, seg=4)
	L.tube([(0, 0, -0.18), (0, 0, -0.38)], 0.012, bamboo, seg=6)
group(t.objs, (STX - 0.28, STY - 0.25, 0.38), (0.25, 0, 0.3))
stove_t.__exit__()

for o in stove_t.objs:
	if o.parent is None:
		o.location = V((STX, STY, 0)) + (o.location - V((STX, STY, 0))) * 1.45
		o.scale = o.scale * 1.45
POT = V((STX, STY, 0)) + (POT - V((STX, STY, 0))) * 1.45

# the bonsai pine on a tall stand by the gate
BX, BY = 1.3, 1.25
STH = 1.15
L.box((0.4, 0.4, 0.04), (BX, BY, 0.82 + STH - 0.82), wood_d, name="standtop")
for sx in (-1, 1):
	for sy in (-1, 1):
		L.tube([(BX + sx * 0.16, BY + sy * 0.16, 0.8 + STH - 0.82), (BX + sx * 0.18, BY + sy * 0.18, 0.0)], 0.018, wood_d, seg=6, name="standleg")
L.box((0.4, 0.04, 0.04), (BX, BY - 0.17, 0.12), wood_d, name="standrail")
L.box((0.36, 0.22, 0.08), (BX, BY, 0.88 + STH - 0.82), blue, name="tray_pot")
trunk = [V((BX - 0.05, BY, 0.92)), V((BX + 0.04, BY, 1.05)), V((BX - 0.06, BY, 1.18)), V((BX + 0.08, BY, 1.28)), V((BX + 0.22, BY, 1.33))]
trunk = [p + V((0, 0, STH - 0.82)) for p in trunk]
L.tube(trunk, 0.035, bark, r_end=0.012, seg=10, name="trunk")
L.tube([trunk[2], trunk[2] + V((-0.18, 0, 0.02)), trunk[2] + V((-0.3, 0, 0.0))], 0.016, bark, r_end=0.006, seg=8, name="branch")
for c, s in ((trunk[4] + V((0.04, 0, 0.03)), 1.0), (trunk[2] + V((-0.3, 0, 0.03)), 0.85), (trunk[3] + V((-0.02, 0, 0.1)), 0.8), (trunk[1] + V((0.17, 0, 0.0)), 0.6)):
	for k in range(4):
		L.sphere(0.08 * s, c + V((rnd.uniform(-0.08, 0.08) * s, rnd.uniform(-0.04, 0.04), rnd.uniform(-0.01, 0.02))), pine, scale=(1.4, 1.0, 0.45), sub=2, name="pad")

# big storage jars at the far left, flat baskets drying on a rack in front
for x, y, h, m in ((-4.4, 1.6, 0.8, clay), (-3.9, 1.85, 0.6, blue), (-4.55, 0.7, 0.5, celadon)):
	L.lathe([(0, 0), (0.18 * h / 0.6, 0), (0.3 * h / 0.6, h * 0.45), (0.24 * h / 0.6, h * 0.85), (0.14 * h / 0.6, h * 0.92), (0.15 * h / 0.6, h), (0, h)], (x, y, 0), m, name="bigjar")
	L.cyl(0.13 * h / 0.6, 0.04, (x, y, h), wood_d, seg=24, name="bigjarlid")
RX, RY = -2.3, -0.25
for sx in (-1, 1):
	L.box((0.04, 0.04, 0.7), (RX + sx * 0.75, RY, 0.35), bamboo, name="rackpost")
L.box((1.55, 0.03, 0.03), (RX, RY - 0.25, 0.42), bamboo, name="rackbar")
L.box((1.55, 0.03, 0.03), (RX, RY + 0.25, 0.42), bamboo, name="rackbar")
for i, x in enumerate((RX - 0.42, RX + 0.42)):
	bb = basket((x, RY, 0.44), 0.36)
	for k in range(22):
		a, r = rnd.uniform(0, 6.28), rnd.uniform(0, 0.27)
		L.leaf(0.08, 0.03, (bb[0] + r * math.cos(a), bb[1] + r * math.sin(a), bb[2] + 0.005), (0, 0, rnd.uniform(0, 6.28)), herb_d if (k + i) % 2 else herb_l, curl=0.05, name="dryleaf")
# a customer's stool
L.box((0.36, 0.28, 0.04), (0.2, 0.0, 0.46), wood, name="stooltop")
for sx in (-1, 1):
	for sy in (-1, 1):
		L.tube([(0.2 + sx * 0.14, sy * 0.1, 0.45), (0.2 + sx * 0.17, sy * 0.12, 0.0)], 0.02, wood_d, seg=6, name="stoolleg")

# red paper lanterns hanging from out of frame
LANTERNS = []
for x, y, z, s in ((-2.9, 0.4, 3.35, 1.0), (-0.6, 0.4, 3.55, 0.85), (2.55, 0.6, 3.3, 1.0)):
	L.tube([(x, y, z + 0.3 * s), (x, y, 6.5)], 0.006, string, name="lanternstring")
	L.cyl(0.11 * s, 0.06 * s, (x, y, z + 0.26 * s), lantern_cap, seg=24, name="cap")
	L.sphere(0.3 * s, (x, y, z), lantern, scale=(1, 1, 0.92), sub=3, name="lantern")
	for k in range(5):
		L.tube([(x + 0.3 * s * math.cos(a) * math.sin(t), y + 0.3 * s * math.sin(a) * math.sin(t), z + 0.276 * s * math.cos(t)) for t in [math.pi * j / 10 for j in range(11)]] if False else
			[(x + 0.302 * s * math.sin(math.pi * j / 10) * math.cos(k * 0.6 - 1.2), y - 0.302 * s * math.sin(math.pi * j / 10) * abs(math.sin(k * 0.6 - 1.2 + 1.57)), z + 0.278 * s * math.cos(math.pi * j / 10)) for j in range(11)], 0.004, lantern_cap, seg=4, name="rib")
	L.cyl(0.1 * s, 0.05 * s, (x, y, z - 0.3 * s), lantern_cap, seg=24, name="cap")
	for k in range(9):
		a = k * 2 * math.pi / 9
		L.tube([(x + 0.03 * math.cos(a), y + 0.03 * math.sin(a), z - 0.3 * s), (x + 0.04 * math.cos(a), y + 0.04 * math.sin(a), z - 0.68 * s)], 0.006, tassel, seg=4, name="tassel")
	LANTERNS.append((x, y, z))

# ------------------------------------------------------------------ camera and passes
cam = L.camera((-0.7, -14.0, 4.85), (-0.7, 1.5, 2.1), ortho_scale=9.4)
L.sun((0.5, 0.8, -1.0), strength=3.0, angle=12)
L.world("808080", strength=0.6)
L.engine_eevee(samples=32)
sc = bpy.context.scene
sc.view_settings.view_transform = "Standard"
sc.eevee.use_shadows = True
sc.eevee.shadow_ray_count = 2
sc.eevee.shadow_step_count = 8

from bpy_extras.object_utils import world_to_camera_view
bpy.context.view_layer.update()


def proj(p):
	c = world_to_camera_view(sc, cam, V(p))
	return [round(c.x, 4), round(1 - c.y, 4)]


meta = {"pot": proj(POT + V((0, 0, 0.37))), "spout": proj(POT + V((0.3, 0, 0.24))),
		"lanterns": [proj(p) for p in LANTERNS], "gate": proj((GX, BACK, GZ)), "gate_r": GR / 9.4,
		"stove": proj((STX, STY - 0.2, 0.2)), "floor_back": proj((0, BACK, 0))[1], "floor_front": proj((0, -1.2, 0))[1]}
with open(BASE + "_meta.json", "w") as f:
	json.dump(meta, f)
print("META", meta)

# pass 1: shading
for m, tone, hue, amt in MATS:
	build_shade(m, tone)
if "shade" in PASSES:
	L.render(BASE + "_shade.png")

# pass 2: colour masks
for m, tone, hue, amt in MATS:
	build_flat(m, (amt if hue == "r" else 0, amt if hue == "g" else 0, amt if hue == "b" else 0))
sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.0
sc.eevee.taa_render_samples = 8
if "mask" in PASSES:
	L.render(BASE + "_mask.png")

# pass 3: depth
for m, tone, hue, amt in MATS:
	build_depth(m, 10.0, 22.0)
if "depth" in PASSES:
	L.render(BASE + "_depth.png")

# pass 4: brush lines on white
for m, tone, hue, amt in MATS:
	build_flat(m, (1, 1, 1))
sc.world.node_tree.nodes["Background"].inputs["Color"].default_value = (1, 1, 1, 1)
sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
L.into("nolines", lines_off)
# outer contours: a full, pressed brush line
st = L.freestyle(thickness=1.0, color="000000", crease=125, wobble=0.5, taper=False, exclude="nolines")
fs = bpy.context.view_layer.freestyle_settings
ls0 = fs.linesets[0]
ls0.select_crease = False


def brushify(st, tmin, tmax):
	cal = st.thickness_modifiers.new("brush", "CALLIGRAPHY")
	cal.orientation = math.radians(60)
	cal.thickness_min = tmin
	cal.thickness_max = tmax
	cal.blend = "MIX"
	cal.influence = 1.0
	tp = st.thickness_modifiers.new("taper", "ALONG_STROKE")
	tp.mapping = "CURVE"
	tp.blend = "MULTIPLY"
	cv = tp.curve
	cv.curves[0].points[0].location = (0.0, 0.3)
	cv.curves[0].points[1].location = (1.0, 0.4)
	cv.curves[0].points.new(0.25, 1.0)
	cv.curves[0].points.new(0.75, 1.0)
	cv.update()


brushify(st, 0.35, 1.35)
# inner creases: a lighter, thinner line
ls1 = fs.linesets.new("creases")
ls1.select_by_visibility = True
ls1.select_silhouette = ls1.select_border = ls1.select_external_contour = False
ls1.select_crease = True
ls1.select_by_collection = True
ls1.collection = bpy.data.collections["nolines"]
ls1.collection_negation = "EXCLUSIVE"
st1 = bpy.data.linestyles.new("creases")
ls1.linestyle = st1
st1.color = (0, 0, 0)
st1.alpha = 0.6
st1.thickness = 0.6
nz = st1.geometry_modifiers.new("wobble", "PERLIN_NOISE_1D")
nz.frequency = 8.0
nz.amplitude = 0.5
brushify(st1, 0.2, 0.75)
sc.eevee.taa_render_samples = 8
if "line" in PASSES:
	L.render(BASE + "_line.png")
