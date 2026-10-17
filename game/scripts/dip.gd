class_name Dip
extends RefCounted
## Feeds the dip shader a vessel's ellipses in canvas coordinates: the cauldron,
## or the crock.

static func material() -> ShaderMaterial:
	var m := ShaderMaterial.new()
	m.shader = load("res://shaders/dip.gdshader")
	return m

static func apply(m: ShaderMaterial, c: Cauldron, inside: bool) -> void:
	var gs := c.global_scale
	raw(m, c.to_global(c.liquid_center()), c.liquid_radii() * gs, c.to_global(c.open_center()), c.open_radii() * gs * Vector2(0.995, 1.0),
		c.brew.color(), c.brew.thickness(), c.brew.water > 0.03, inside)

static func raw(m: ShaderMaterial, lc: Vector2, lr: Vector2, oc: Vector2, orad: Vector2, col: Color, thick: float, has: bool, inside: bool) -> void:
	m.set_shader_parameter("l_center", lc)
	m.set_shader_parameter("l_radii", lr)
	m.set_shader_parameter("o_center", oc)
	m.set_shader_parameter("o_radii", orad)
	m.set_shader_parameter("liquid_col", col)
	m.set_shader_parameter("thick", thick)
	m.set_shader_parameter("has_liquid", 1.0 if has else 0.0)
	m.set_shader_parameter("active", 1.0 if inside else 0.0)
