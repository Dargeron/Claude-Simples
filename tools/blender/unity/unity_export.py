"""Turns a scene built with concepts/house_kit.py into an FBX for the Unity
print shaders.

What it does, in order:

  crookify()   nothing in the witch's house is straight: long edges are
               subdivided, then every vertex of the architecture and furniture
               is pushed through a smooth 3D noise field (beams bow, walls
               bulge, shelves sag), and loose props get a small random lean.
  bake()       writes what the print needs into each mesh:
                 vertex colour rgb  albedo: grey tone for printed things,
                                    the hand-tint colour for living things
                 vertex colour a    surface class / 16 (picks the line period)
                 UV0                (across, along) in metres: the carved lines
                                    run along the grain, so the shader cuts
                                    them where `across` passes a whole period
                 UV1                x = 1 outside the house (printed in the
                                    outdoor ink), 0 in it; see outdoors()
  merge()      joins everything into a few meshes, one per material kind,
               keeping flames separate so Unity can flicker them.
  export()     writes the FBX; empties named Light_*, Spawn and Moon carry
               the lights, the player's start and the moon to Unity.

Material kinds, read by Unity from the object name prefix:
  Ink_     printed in ink on paper (most things)
  Living_  plants, herbs, brews and potions, hand-tinted in full colour
  Glass_   glassware: a pale rim, the contents show through
  Flame_   fire, candle flames, lantern panes: amber with a paper heart
  Bright_  frost and glints: paper white whatever the light
"""
import bpy, bmesh, math, random
from mathutils import Vector, Matrix, noise

import house_kit as K

ARCH = {K.WOOD, K.PLASTER, K.STONE, K.FLOOR, K.DEFAULT, K.IRON, K.BRASS, K.CLOTH}
RINGS = ("jar", "fill", "flask", "potion", "pot", "candle", "cauldron", "lathe", "cyl", "soil", "cork", "mortar", "bowl", "bucket", "basket", "skull")


def _mesh_objects():
	return [o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("cutter") and not o.hide_render]


class outdoors:
	"""Context manager: every object made inside is outside the house, and
	prints in the outdoor ink. Snow, pines and sky count as outdoors anyway."""

	def __enter__(self):
		self.before = set(o.name for o in bpy.data.objects)
		return self

	def __exit__(self, *a):
		for o in bpy.data.objects:
			if o.name not in self.before:
				o["outside"] = True
		return False


def apply_modifiers():
	"""Booleans and bevels become real geometry, so the warp bends them too."""
	dg = bpy.context.evaluated_depsgraph_get()
	for o in _mesh_objects():
		if not o.modifiers:
			continue
		ev = o.evaluated_get(dg)
		me = bpy.data.meshes.new_from_object(ev)
		old = o.data
		o.modifiers.clear()
		o.data = me
		if old.users == 0:
			bpy.data.meshes.remove(old)
	for o in list(bpy.data.objects):
		if o.name.startswith("cutter"):
			bpy.data.objects.remove(o, do_unlink=True)


def _subdivide(o, max_len):
	bm = bmesh.new()
	bm.from_mesh(o.data)
	scale = max(o.matrix_world.to_scale())
	for _ in range(6):
		long_edges = [e for e in bm.edges if e.calc_length() * scale > max_len]
		if not long_edges:
			break
		bmesh.ops.subdivide_edges(bm, edges=long_edges, cuts=1, use_grid_fill=True)
	bm.to_mesh(o.data)
	bm.free()


def _noise3(v):
	"""A vector of three noise.noise samples. (noise.noise_vector gives different values on every run in
	Blender 4.5, so every export bent the room differently; noise.noise is stable.)"""
	return Vector((noise.noise(v), noise.noise(v + Vector((31.4, 0.0, 0.0))), noise.noise(v + Vector((0.0, 47.2, 0.0)))))


def warp(p, big=0.045, small=0.008, seed=0.0):
	"""The crooked field: a slow bend plus a little hand-made wobble. The same on every run."""
	q = p * 0.55 + Vector((seed, seed * 0.7, seed * 1.3))
	d = _noise3(q) * big
	d += _noise3(p * 3.1 + Vector((7.3, 1.1, seed))) * small
	return d


def crookify(amount=1.0, lean_deg=3.0, seed=4, skip=()):
	"""Bend the architecture and furniture, lean the props. Objects whose
	name starts with anything in `skip` are left alone (e.g. the outside)."""
	rr = random.Random(seed)
	for o in _mesh_objects():
		if any(o.name.startswith(s) for s in skip) or o.get("nocrook"):
			continue
		cls = int(o.get("cls", K.DEFAULT))
		if cls in (K.LIVING, K.FLAME, K.SNOW, K.PINE, K.SKY, K.FROST):
			continue
		dims = o.dimensions
		big_thing = max(dims) > 0.6
		if big_thing:
			_subdivide(o, 0.22)
		mw = o.matrix_world.copy()
		inv = mw.inverted()
		amp = amount * (1.0 if big_thing else 0.35)
		for v in o.data.vertices:
			p = mw @ v.co
			v.co = inv @ (p + warp(p) * amp)
		if not big_thing and lean_deg > 0 and cls != K.GLASS:
			o.rotation_euler.x += math.radians(rr.uniform(-lean_deg, lean_deg))
			o.rotation_euler.y += math.radians(rr.uniform(-lean_deg, lean_deg))
	bpy.context.view_layer.update()


def _kind(o):
	if o.get("flame"):
		return "Flame"
	if o.get("glass"):
		return "Glass"
	if o.get("bright"):
		return "Bright"
	if o.get("colour"):
		return "Living"
	return "Ink"


def _srgb(hexs):
	return [int(hexs[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]


def bake():
	"""Write albedo, class and line coordinates into every mesh, in world space."""
	up = Vector((0, 0, 1))
	for o in _mesh_objects():
		me = o.data
		mw = o.matrix_world
		nmat = mw.to_3x3().inverted().transposed()
		cls = int(o.get("cls", K.DEFAULT))
		val = float(o.get("val", 0.7))
		kind = _kind(o)
		if kind == "Living":
			rgb = _srgb(o["colour"])
		elif kind == "Flame":
			rgb = [1.0, 0.8, 0.4]
		else:
			rgb = [val, val, val]
		alpha = (cls + 0.5) / 16.0
		if kind == "Living" and o.get("glow"):
			alpha = 1.0          # the living shader makes this glow (a brew)
		grain = Vector(o.get("grain", (1, 0, 0))).normalized()
		rings = any(t in o.name.lower() for t in RINGS) or abs(grain.z) > 0.9 and cls in (K.STONE, K.CLOTH)
		outside = 1.0 if o.get("outside") or cls in (K.SNOW, K.PINE, K.SKY) else 0.0
		a1 = grain.cross(up)
		if a1.length < 1e-3:
			a1 = grain.cross(Vector((1, 0, 0)))
		a1.normalize()
		a2 = grain.cross(a1).normalized()
		if "Col" in me.color_attributes:
			me.color_attributes.remove(me.color_attributes["Col"])
		col = me.color_attributes.new("Col", "BYTE_COLOR", "CORNER")
		while me.uv_layers:
			me.uv_layers.remove(me.uv_layers[0])
		uv = me.uv_layers.new(name="Lines")
		place = me.uv_layers.new(name="Place")
		me.uv_layers.active = uv
		uv.active_render = True
		for poly in me.polygons:
			n = (nmat @ poly.normal).normalized()
			ax = a1 if abs(a1.dot(n)) < abs(a2.dot(n)) else a2
			for li in poly.loop_indices:
				p = mw @ me.vertices[me.loops[li].vertex_index].co
				col.data[li].color_srgb = (rgb[0], rgb[1], rgb[2], alpha)
				if rings:
					across = p.z
				else:
					across = p.dot(ax)
				uv.data[li].uv = (across, p.dot(grain))
				place.data[li].uv = (outside, 0.0)
		o["kind"] = kind


def merge(keep_separate=("Flame",)):
	"""Join meshes by kind; kinds in keep_separate stay one object each."""
	groups = {}
	for o in _mesh_objects():
		groups.setdefault(o.get("kind", "Ink"), []).append(o)
	for kind, objs in groups.items():
		if kind in keep_separate:
			for i, o in enumerate(objs):
				o.name = "%s_%03d" % (kind, i)
			continue
		# join in chunks so no single mesh gets unwieldy
		for c in range(0, len(objs), 1500):
			chunk = objs[c:c + 1500]
			with bpy.context.temp_override(active_object=chunk[0], selected_editable_objects=chunk, selected_objects=chunk):
				bpy.ops.object.join()
			chunk[0].name = "%s_%02d" % (kind, c // 1500)


def marker(name, loc, rot=(0, 0, 0)):
	"""An empty that becomes a transform in Unity (lights, spawn, moon)."""
	e = bpy.data.objects.new(name, None)
	e.location = loc
	e.rotation_euler = rot
	bpy.context.scene.collection.objects.link(e)
	return e


def export(path):
	for o in bpy.data.objects:
		if o.type in ("CAMERA", "LIGHT"):
			bpy.data.objects.remove(o, do_unlink=True)
	bpy.ops.export_scene.fbx(
		filepath=path,
		use_selection=False,
		object_types={"MESH", "EMPTY"},
		apply_unit_scale=True,
		apply_scale_options="FBX_SCALE_UNITS",
		bake_space_transform=True,
		axis_forward="-Z",
		axis_up="Y",
		mesh_smooth_type="FACE",
		colors_type="SRGB",
		use_mesh_modifiers=True,
		add_leaf_bones=False,
	)
	print("EXPORTED", path)
