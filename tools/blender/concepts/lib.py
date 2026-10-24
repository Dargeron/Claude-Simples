"""Shared toolkit for the concept-art scenes in this folder.

Each scene script does:

	import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
	import lib as L
	L.reset()
	... build with L.box / L.lathe / L.plant / ..., materials from L.toon / L.lit / ...
	L.camera(...); lights; L.engine_eevee() or L.engine_cycles()
	L.render()

and is run as

	xvfb-run -a -s "-screen 0 1920x1200x24" blender -b --factory-startup \
		--python tools/blender/concepts/NN_name.py -- <out.png> [width]

Colours are sRGB hex strings ("c56b43"); the toolkit converts them to linear.
"""
import bpy, bmesh, math, random, sys
from mathutils import Vector

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = ARGS[0] if ARGS else "/tmp/concept.png"
WIDTH = int(ARGS[1]) if len(ARGS) > 1 else 1600
R = random.Random(7)


def lin(c):
	"""sRGB hex (or an (r, g, b) tuple in 0..1 sRGB) to linear RGBA."""
	if isinstance(c, str):
		c = [int(c[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
	return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c[:3]] + [1.0]


def reset():
	for o in list(bpy.data.objects):
		bpy.data.objects.remove(o, do_unlink=True)
	for m in list(bpy.data.materials):
		bpy.data.materials.remove(m)


# ------------------------------------------------------------------ materials
def _mat(name):
	m = bpy.data.materials.new(name)
	m.use_nodes = True
	nt = m.node_tree
	for n in list(nt.nodes):
		nt.nodes.remove(n)
	return m, nt, nt.nodes.new("ShaderNodeOutputMaterial")


def emit(col, strength=1.0, name="emit"):
	"""Unlit colour (with strength > 1 it glows). Also the base of flat styles."""
	m, nt, out = _mat(name)
	e = nt.nodes.new("ShaderNodeEmission")
	e.inputs["Color"].default_value = lin(col)
	e.inputs["Strength"].default_value = strength
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def lit(col, rough=0.6, metal=0.0, transmission=0.0, emission=0.0, alpha=1.0, sss=0.0, ior=1.45, coat=0.0, noise_bump=0.0, name="lit"):
	"""Principled BSDF, for physically lit styles (Cycles or EEVEE)."""
	m, nt, out = _mat(name)
	b = nt.nodes.new("ShaderNodeBsdfPrincipled")
	b.inputs["Base Color"].default_value = lin(col)
	b.inputs["Roughness"].default_value = rough
	b.inputs["Metallic"].default_value = metal
	b.inputs["Transmission Weight"].default_value = transmission
	b.inputs["IOR"].default_value = ior
	b.inputs["Coat Weight"].default_value = coat
	if emission > 0:
		b.inputs["Emission Color"].default_value = lin(col)
		b.inputs["Emission Strength"].default_value = emission
	if sss > 0:
		b.inputs["Subsurface Weight"].default_value = sss
		b.inputs["Subsurface Radius"].default_value = (0.05, 0.08, 0.03)
	if alpha < 1.0:
		b.inputs["Alpha"].default_value = alpha
		m.surface_render_method = "BLENDED"
	if noise_bump > 0:
		nz = nt.nodes.new("ShaderNodeTexNoise")
		nz.inputs["Scale"].default_value = 40.0
		nz.inputs["Detail"].default_value = 8.0
		bump = nt.nodes.new("ShaderNodeBump")
		bump.inputs["Strength"].default_value = noise_bump
		nt.links.new(nz.outputs["Fac"], bump.inputs["Height"])
		nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
	nt.links.new(b.outputs[0], out.inputs["Surface"])
	return m


def toon(col, stops=None, interp="CONSTANT", shadow=(0.5, 0.47, 0.66), noise=0.0, name="toon"):
	"""EEVEE only. Diffuse light through Shader to RGB and a ramp, times the
	colour: flat cel bands (CONSTANT) or soft washes (LINEAR). stops is a list
	of (position, (r, g, b)) multipliers; the default is three bands with a
	cool shadow."""
	stops = stops or [(0.0, shadow), (0.16, (0.8, 0.78, 0.86)), (0.5, (1.0, 1.0, 1.0))]
	m, nt, out = _mat(name)
	d = nt.nodes.new("ShaderNodeBsdfDiffuse")
	d.inputs["Color"].default_value = (1, 1, 1, 1)
	s2r = nt.nodes.new("ShaderNodeShaderToRGB")
	nt.links.new(d.outputs[0], s2r.inputs[0])
	ramp = nt.nodes.new("ShaderNodeValToRGB")
	ramp.color_ramp.interpolation = interp
	els = ramp.color_ramp.elements
	while len(els) > 1:
		els.remove(els[-1])
	els[0].position = stops[0][0]
	els[0].color = list(stops[0][1]) + [1.0]
	for pos, c in stops[1:]:
		e = els.new(pos)
		e.color = list(c) + [1.0]
	nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
	mix = nt.nodes.new("ShaderNodeMix")
	mix.data_type = "RGBA"
	mix.blend_type = "MULTIPLY"
	mix.inputs["Factor"].default_value = 1.0
	nt.links.new(ramp.outputs["Color"], mix.inputs[6])
	if noise > 0:
		nz = nt.nodes.new("ShaderNodeTexNoise")
		nz.inputs["Scale"].default_value = 3.5
		nz.inputs["Detail"].default_value = 6.0
		mr = nt.nodes.new("ShaderNodeMapRange")
		mr.inputs["To Min"].default_value = 1.0 - noise
		mr.inputs["To Max"].default_value = 1.0 + noise * 0.5
		nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
		m2 = nt.nodes.new("ShaderNodeMix")
		m2.data_type = "RGBA"
		m2.blend_type = "MULTIPLY"
		m2.inputs["Factor"].default_value = 1.0
		m2.inputs[6].default_value = lin(col)
		nt.links.new(mr.outputs["Result"], m2.inputs[7])
		nt.links.new(m2.outputs[2], mix.inputs[7])
	else:
		mix.inputs[7].default_value = lin(col)
	e = nt.nodes.new("ShaderNodeEmission")
	nt.links.new(mix.outputs[2], e.inputs["Color"])
	nt.links.new(e.outputs[0], out.inputs["Surface"])
	return m


def glass(col="dfeee8", rough=0.04, opacity=0.15, name="glass"):
	"""Tinted see-through glass with a glossy rim, for EEVEE and Cycles alike.
	(Principled transmission renders black in EEVEE without ray tracing.)"""
	m, nt, out = _mat(name)
	tr = nt.nodes.new("ShaderNodeBsdfTransparent")
	tr.inputs["Color"].default_value = lin(col)
	df = nt.nodes.new("ShaderNodeBsdfDiffuse")
	df.inputs["Color"].default_value = lin(col)
	body = nt.nodes.new("ShaderNodeMixShader")
	body.inputs["Fac"].default_value = opacity
	nt.links.new(tr.outputs[0], body.inputs[1])
	nt.links.new(df.outputs[0], body.inputs[2])
	gl = nt.nodes.new("ShaderNodeBsdfGlossy")
	gl.inputs["Roughness"].default_value = rough
	lw = nt.nodes.new("ShaderNodeLayerWeight")
	lw.inputs["Blend"].default_value = 0.25
	mix = nt.nodes.new("ShaderNodeMixShader")
	nt.links.new(lw.outputs["Fresnel"], mix.inputs["Fac"])
	nt.links.new(body.outputs[0], mix.inputs[1])
	nt.links.new(gl.outputs[0], mix.inputs[2])
	nt.links.new(mix.outputs[0], out.inputs["Surface"])
	m.surface_render_method = "BLENDED"
	return m


# ------------------------------------------------------------------ geometry
def _obj(name, me, mat, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), smooth=False, sharp=None):
	if smooth:
		for p in me.polygons:
			p.use_smooth = True
		if sharp is not None:
			me.set_sharp_from_angle(angle=math.radians(sharp))
	o = bpy.data.objects.new(name, me)
	o.location = loc
	o.rotation_euler = rot
	o.scale = scale
	if mat is not None:
		o.data.materials.append(mat)
	bpy.context.collection.objects.link(o)
	return o


def bevel(o, width=0.02, segments=2):
	"""Rounded edges. Note: Freestyle crease lines vanish on bevelled edges."""
	mod = o.modifiers.new("bevel", "BEVEL")
	mod.width = width
	mod.segments = segments
	mod.limit_method = "ANGLE"
	return o


def subsurf(o, levels=2):
	mod = o.modifiers.new("subsurf", "SUBSURF")
	mod.levels = levels
	mod.render_levels = levels
	for p in o.data.polygons:
		p.use_smooth = True
	return o


def box(size, loc, mat, rot=(0, 0, 0), round_=0.0, name="box"):
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_cube(bm, size=1.0)
	for v in bm.verts:
		v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
	bm.to_mesh(me)
	bm.free()
	o = _obj(name, me, mat, loc, rot)
	if round_ > 0:
		bevel(o, round_, 3)
		for p in o.data.polygons:
			p.use_smooth = True
		o.data.set_sharp_from_angle(angle=math.radians(50))
	return o


def lathe(prof, loc, mat, seg=48, sharp=40.0, rot=(0, 0, 0), scale=(1, 1, 1), name="lathe"):
	"""Revolve [(r, z), ...] around Z. Start and end the profile on the axis
	(r = 0) for a closed solid."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rings = []
	for r, z in prof:
		if r < 1e-5:
			rings.append([bm.verts.new((0, 0, z))])
		else:
			rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / seg), r * math.sin(2 * math.pi * i / seg), z)) for i in range(seg)])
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
	return _obj(name, me, mat, loc, rot, scale, smooth=True, sharp=sharp)


def cyl(r, h, loc, mat, seg=32, rot=(0, 0, 0), r2=None, name="cyl"):
	"""Cylinder (or a cone/frustum with r2) standing on loc, height h along Z."""
	r2 = r if r2 is None else r2
	prof = [(0, 0), (r, 0), (r2, h), (0, h)] if r2 > 0 else [(0, 0), (r, 0), (0, h)]
	return lathe(prof, loc, mat, seg=seg, rot=rot, name=name)


def sphere(r, loc, mat, scale=(1, 1, 1), sub=3, name="sphere"):
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
	bm.to_mesh(me)
	bm.free()
	return _obj(name, me, mat, loc, (0, 0, 0), scale, smooth=True)


def tube(pts, radius, mat, r_end=None, seg=10, name="tube"):
	"""A tube along a polyline, tapering from radius to r_end."""
	r_end = radius if r_end is None else r_end
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	pts = [Vector(p) for p in pts]
	n = len(pts)
	rings = []
	for k, p in enumerate(pts):
		t = (pts[min(k + 1, n - 1)] - pts[max(k - 1, 0)]).normalized()
		side = t.cross(Vector((0, 0, 1)))
		if side.length < 1e-4:
			side = t.cross(Vector((1, 0, 0)))
		side.normalize()
		up = side.cross(t).normalized()
		r = radius + (r_end - radius) * k / max(1, n - 1)
		rings.append([bm.verts.new(p + (side * math.cos(2 * math.pi * i / seg) + up * math.sin(2 * math.pi * i / seg)) * r) for i in range(seg)])
	for a, b in zip(rings, rings[1:]):
		for i in range(seg):
			j = (i + 1) % seg
			bm.faces.new((a[i], a[j], b[j], b[i]))
	bm.faces.new(list(reversed(rings[0])))
	bm.faces.new(rings[-1])
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return _obj(name, me, mat, smooth=True)


def leaf(length, width, loc, rot, mat, curl=0.12, name="leaf"):
	"""A pointed leaf along +X with a raised midrib, cupped a little."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	rows = []
	for s in range(10):
		t = s / 9
		w = width * math.sin(math.pi * t) ** 0.8 * (1.0 - 0.25 * t)
		x = length * t
		z = curl * length * math.sin(math.pi * t * 0.9) - 0.25 * curl * length * t * t
		rows.append([bm.verts.new((x, -w, z - 0.15 * w)), bm.verts.new((x, 0, z + 0.04 * width)), bm.verts.new((x, w, z - 0.15 * w))])
	for a, b in zip(rows, rows[1:]):
		bm.faces.new((a[0], b[0], b[1], a[1]))
		bm.faces.new((a[1], b[1], b[2], a[2]))
	bm.to_mesh(me)
	bm.free()
	return _obj(name, me, mat, loc, rot, smooth=True)


def poly_prism(points2d, z0, z1, mat, name="prism"):
	"""Extrude a 2D polygon [(x, y), ...] (counter-clockwise) from z0 to z1."""
	me = bpy.data.meshes.new(name)
	bm = bmesh.new()
	bot = [bm.verts.new((x, y, z0)) for x, y in points2d]
	top = [bm.verts.new((x, y, z1)) for x, y in points2d]
	bm.faces.new(list(reversed(bot)))
	bm.faces.new(top)
	n = len(points2d)
	for i in range(n):
		j = (i + 1) % n
		bm.faces.new((bot[i], bot[j], top[j], top[i]))
	bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
	bm.to_mesh(me)
	bm.free()
	return _obj(name, me, mat)


def cut(target, cutter_size, cutter_loc, cutter_rot=(0, 0, 0)):
	"""Boolean-subtract a box (a window or door hole) from target."""
	c = box(cutter_size, cutter_loc, None, cutter_rot, name="cutter")
	c.hide_render = True
	c.hide_viewport = True
	mod = target.modifiers.new("cut", "BOOLEAN")
	mod.operation = "DIFFERENCE"
	mod.object = c
	return c


# ------------------------------------------------------------------ props
def plant(base, leaf_mat, stem_mat, flower_mat=None, height=0.9, stems=4, leaf_len=0.3, seed=1, spread=0.3, flower="spike"):
	"""A herb growing up from base: a few stems, paired leaves, and a flower
	head (spike, ball or none) on each stem."""
	rr = random.Random(seed)
	base = Vector(base)
	for si in range(stems):
		lean = rr.uniform(-spread, spread)
		lean2 = rr.uniform(-spread, spread) * 0.5
		h = height * rr.uniform(0.65, 1.0)
		ph = rr.uniform(0, 6.28)
		pts = [base + Vector((lean * (t / 6) ** 1.5, lean2 * (t / 6) ** 1.5, h * t / 6)) for t in range(7)]
		tube(pts, 0.02 * height, stem_mat, r_end=0.009 * height, seg=8, name="stem")
		for n in range(1, 6):
			L = leaf_len * (1.0 - n * 0.11)
			for side in (0, 1):
				yaw = ph + n * math.pi / 2 + side * math.pi
				leaf(L, L * 0.33, pts[n], (0, -0.35 - 0.06 * n, yaw), leaf_mat, name="leafp")
		if flower_mat is not None:
			top = pts[-1]
			if flower == "spike":
				for f in range(9):
					sphere(0.04 * height - f * 0.0025 * height, top + Vector((0, 0, 0.035 * height * f)), flower_mat, sub=1, name="flower")
			elif flower == "ball":
				sphere(0.07 * height, top + Vector((0, 0, 0.04 * height)), flower_mat, sub=2, name="flower")


def pot(loc, mat, r=0.25, h=0.35, soil_mat=None):
	"""A flower pot standing on loc; returns the soil top point."""
	x, y, z = loc
	lathe([(0, 0), (r * 0.7, 0), (r * 0.95, h * 0.85), (r * 1.1, h * 0.88), (r * 1.1, h), (r, h), (r * 0.9, h * 0.9), (0, h * 0.9)], loc, mat, seg=40, name="pot")
	if soil_mat is not None:
		cyl(r * 0.88, 0.02, (x, y, z + h * 0.86), soil_mat, name="soil")
	return (x, y, z + h * 0.9)


def jar(loc, glass_mat, fill_mat=None, cork_mat=None, label_mat=None, r=0.15, h=0.45, neck=0.7):
	x, y, z = loc
	lathe([(0, 0), (r * 0.9, 0), (r, 0.05), (r, h * 0.85), (r * neck, h * 0.93), (r * neck * 0.9, h), (0, h)], loc, glass_mat, seg=40, name="jar")
	if fill_mat is not None:
		cyl(r * 0.82, h * 0.55, (x, y, z + 0.02), fill_mat, seg=24, name="fill")
	if cork_mat is not None:
		cyl(r * neck * 0.85, 0.08, (x, y, z + h - 0.02), cork_mat, seg=20, r2=r * neck * 0.95, name="cork")
	if label_mat is not None:
		box((r * 1.1, 0.01, h * 0.22), (x, y - r - 0.006, z + h * 0.45), label_mat, name="label")


def bottle(loc, glass_mat, potion_mat, cork_mat=None, s=1.0):
	x, y, z = loc
	lathe([(0, 0), (0.15 * s, 0), (0.18 * s, 0.06 * s), (0.19 * s, 0.16 * s), (0.16 * s, 0.26 * s), (0.06 * s, 0.33 * s), (0.05 * s, 0.46 * s), (0.06 * s, 0.48 * s), (0, 0.48 * s)], loc, glass_mat, seg=40, name="bottle")
	lathe([(0, 0), (0.17 * s, 0), (0.18 * s, 0.14 * s), (0.15 * s, 0.22 * s), (0, 0.22 * s)], (x, y, z + 0.015 * s), potion_mat, seg=40, name="potion")
	if cork_mat is not None:
		cyl(0.045 * s, 0.08 * s, (x, y, z + 0.46 * s), cork_mat, seg=16, name="cork")


def cauldron(loc, iron_mat, brew_mat, s=1.0, legs=True):
	"""A pot-bellied cauldron standing on loc (feet on the ground); returns the
	brew surface centre."""
	x, y, z = loc
	cz = z + (0.45 * s if legs else 0.0)
	prof = [(0, 0), (0.3, 0.02), (0.52, 0.14), (0.64, 0.36), (0.66, 0.55), (0.6, 0.76), (0.57, 0.82), (0.63, 0.86), (0.63, 0.9), (0.55, 0.9), (0.53, 0.82), (0.5, 0.7), (0, 0.7)]
	lathe([(r * s, h * s) for r, h in prof], (x, y, cz), iron_mat, seg=64, name="cauldron")
	if legs:
		for i in range(3):
			a = 2 * math.pi * i / 3 + 0.4
			tube([(x + 0.42 * s * math.cos(a), y + 0.42 * s * math.sin(a), cz + 0.12 * s), (x + 0.55 * s * math.cos(a), y + 0.55 * s * math.sin(a), z)], 0.045 * s, iron_mat, r_end=0.03 * s, name="leg")
	cyl(0.545 * s, 0.03 * s, (x, y, cz + 0.75 * s), brew_mat, seg=64, name="brew")
	return (x, y, cz + 0.78 * s)


def flame(loc, outer_mat, inner_mat, s=1.0, seed=0):
	rr = random.Random(seed)
	prof = [(0, 0), (0.12, 0.05), (0.14, 0.15), (0.1, 0.3), (0.04, 0.45), (0, 0.56)]
	lathe(prof, loc, outer_mat, seg=16, rot=(rr.uniform(-0.15, 0.15), rr.uniform(-0.2, 0.2), 0), scale=(s, s * 0.8, s), name="flame")
	lathe(prof, (loc[0], loc[1] - 0.04 * s, loc[2] + 0.02 * s), inner_mat, seg=16, scale=(s * 0.55, s * 0.45, s * 0.6), name="flame_in")


def candle(loc, wax_mat, flame_mat, h=0.25, r=0.04):
	x, y, z = loc
	cyl(r, h, loc, wax_mat, seg=16, name="candle")
	lathe([(0, 0), (0.022, 0.02), (0.018, 0.06), (0, 0.1)], (x, y, z + h + 0.01), flame_mat, seg=12, name="cflame")


# ------------------------------------------------------------------ scene
def look(o, target, roll=0.0):
	d = Vector(target) - o.location
	o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
	if roll:
		o.rotation_euler.rotate_axis("Z", roll)


def camera(loc, target, lens=30, ortho_scale=None, shift=(0.0, 0.0), roll=0.0, dof_target=None, fstop=2.8):
	s = bpy.context.scene
	cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
	s.collection.objects.link(cam)
	cam.location = loc
	look(cam, target, roll)
	cam.data.lens = lens
	cam.data.clip_end = 500
	if ortho_scale:
		cam.data.type = "ORTHO"
		cam.data.ortho_scale = ortho_scale
	cam.data.shift_x, cam.data.shift_y = shift
	if dof_target is not None:
		cam.data.dof.use_dof = True
		cam.data.dof.focus_distance = (Vector(dof_target) - cam.location).length
		cam.data.dof.aperture_fstop = fstop
	s.camera = cam
	return cam


def sun(target_dir, strength=3.0, color="ffffff", angle=2.0, loc=(0, 0, 10)):
	o = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
	bpy.context.scene.collection.objects.link(o)
	o.location = loc
	look(o, Vector(loc) + Vector(target_dir))
	o.data.energy = strength
	o.data.color = lin(color)[:3]
	o.data.angle = math.radians(angle)
	return o


def point(loc, energy=200, color="ffffff", radius=0.2):
	o = bpy.data.objects.new("point", bpy.data.lights.new("point", "POINT"))
	bpy.context.scene.collection.objects.link(o)
	o.location = loc
	o.data.energy = energy
	o.data.color = lin(color)[:3]
	o.data.shadow_soft_size = radius
	return o


def area(loc, target, size=1.0, energy=200, color="ffffff"):
	o = bpy.data.objects.new("area", bpy.data.lights.new("area", "AREA"))
	bpy.context.scene.collection.objects.link(o)
	o.location = loc
	look(o, target)
	o.data.size = size
	o.data.energy = energy
	o.data.color = lin(color)[:3]
	return o


def spot(loc, target, energy=500, color="ffffff", angle=40, blend=0.3, radius=0.1):
	o = bpy.data.objects.new("spot", bpy.data.lights.new("spot", "SPOT"))
	bpy.context.scene.collection.objects.link(o)
	o.location = loc
	look(o, target)
	o.data.energy = energy
	o.data.color = lin(color)[:3]
	o.data.spot_size = math.radians(angle)
	o.data.spot_blend = blend
	o.data.shadow_soft_size = radius
	return o


def world(col="6a625a", strength=0.4, fog=0.0, fog_col="ffffff"):
	"""Background colour and ambient light; fog > 0 fills the air with a
	volume (density per metre) for light shafts and haze."""
	s = bpy.context.scene
	w = bpy.data.worlds.new("w")
	s.world = w
	w.use_nodes = True
	nt = w.node_tree
	bg = nt.nodes["Background"]
	bg.inputs["Color"].default_value = lin(col)
	bg.inputs["Strength"].default_value = strength
	if fog > 0:
		vol = nt.nodes.new("ShaderNodeVolumePrincipled")
		vol.inputs["Density"].default_value = fog
		vol.inputs["Color"].default_value = lin(fog_col)
		nt.links.new(vol.outputs[0], nt.nodes["World Output"].inputs["Volume"])
	return w


def engine_eevee(samples=16, transform="Standard", look_=None, exposure=0.0):
	s = bpy.context.scene
	s.render.engine = "BLENDER_EEVEE_NEXT"
	s.eevee.taa_render_samples = samples
	s.eevee.use_volumetric_shadows = True
	_view(transform, look_, exposure)


def engine_cycles(samples=96, transform="AgX", look_="AgX - Medium High Contrast", exposure=0.0):
	s = bpy.context.scene
	s.render.engine = "CYCLES"
	s.cycles.samples = samples
	s.cycles.use_denoising = True
	s.cycles.device = "CPU"
	_view(transform, look_, exposure)


def engine_workbench():
	"""Fast preview of the layout (object colours from the materials)."""
	s = bpy.context.scene
	s.render.engine = "BLENDER_WORKBENCH"
	s.display.shading.light = "STUDIO"
	s.display.shading.color_type = "MATERIAL"


def _view(transform, look_, exposure):
	s = bpy.context.scene
	s.view_settings.view_transform = transform
	s.view_settings.look = look_ or "None"
	s.view_settings.exposure = exposure


def freestyle(thickness=1.6, color="1a1410", crease=128, wobble=0.0, taper=False, exclude=None):
	"""Outlines drawn by Freestyle (EEVEE or Cycles). exclude: a collection
	name whose objects get no lines."""
	s = bpy.context.scene
	s.render.use_freestyle = True
	s.render.line_thickness_mode = "RELATIVE"
	fs = bpy.context.view_layer.freestyle_settings
	fs.crease_angle = math.radians(crease)
	ls = fs.linesets[0]
	ls.select_by_visibility = True
	ls.select_silhouette = ls.select_border = ls.select_crease = True
	ls.select_external_contour = True
	if exclude and bpy.data.collections.get(exclude):
		ls.select_by_collection = True
		ls.collection = bpy.data.collections[exclude]
		ls.collection_negation = "EXCLUSIVE"
	st = ls.linestyle
	st.color = lin(color)[:3]
	st.thickness = thickness
	if wobble > 0:
		nz = st.geometry_modifiers.new("wobble", "PERLIN_NOISE_1D")
		nz.frequency = 8.0
		nz.amplitude = wobble
	if taper:
		th = st.thickness_modifiers.new("taper", "ALONG_STROKE")
		th.mapping = "CURVE"
		th.blend = "MULTIPLY"
	return st


def into(collection_name, objs):
	"""Move objects into a named collection (e.g. to exclude them from lines)."""
	c = bpy.data.collections.get(collection_name)
	if c is None:
		c = bpy.data.collections.new(collection_name)
		bpy.context.scene.collection.children.link(c)
	for o in objs:
		for uc in o.users_collection:
			uc.objects.unlink(o)
		c.objects.link(o)
	return c


def render(out=None, width=None, aspect=16 / 10):
	s = bpy.context.scene
	w = width or WIDTH
	s.render.resolution_x = w
	s.render.resolution_y = int(round(w / aspect))
	s.render.filepath = out or OUT
	s.render.image_settings.file_format = "PNG"
	bpy.ops.render.render(write_still=True)
	print("RENDERED", s.render.filepath)
