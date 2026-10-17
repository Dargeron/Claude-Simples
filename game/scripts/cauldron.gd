class_name Cauldron
extends Node2D
## The iron pot over the fire. It owns a Brew and turns its hidden state into
## things you can see: colour plumes that swirl, a surface that thickens,
## bubbles that grow with the heat, steam, and coloured wisps for every virtue
## that is awake (or nearly).

signal woke(virtue: String)
signal slept(virtue: String)
signal splashed(strength: float)

const SPR_SCALE := Vector2(0.6, 0.5)
const TEX := Vector2(1000, 1028)
const OPEN_C := Vector2(489.5, 292.5)     # opening centre in texture px
const OPEN_R := Vector2(376.5, 189.5)
const DYE_SIZE := Vector2i(320, 160)

var brew := Brew.new()
var fire := 0.0                 # set by the hearth every frame
var stir_speed := 0.0
var sprite: Sprite2D
var wall: Node2D
var mask: Polygon2D
var dye_vp: SubViewport
var dye: DyePainter
var surface: Sprite2D
var floaters: Node2D
var scum_layer: ScumLayer
var bubbles: Bubbles
var wisps: Wisps
var steam: CPUParticles2D
var mat: ShaderMaterial
var tip_angle := 0.0            # rocking when you tip it out
var t := 0.0
var _glow := 0.0
var _glow_col := Color.WHITE
var _swirl := 0.0
var _level_d := 30.0
var _last_stir := 0.0

func _ready() -> void:
	brew.water = 0.8
	brew.temp = 0.4
	brew.woke.connect(_on_woke)
	brew.reacted.connect(_on_reacted)
	brew.slept.connect(func(v): slept.emit(v))
	wall = InnerWall.new()
	wall.c = self
	add_child(wall)
	# the liquid: an ellipse that clips everything floating in it
	mask = Polygon2D.new()
	mask.clip_children = CanvasItem.CLIP_CHILDREN_ONLY
	add_child(mask)
	dye_vp = SubViewport.new()
	dye_vp.size = DYE_SIZE
	dye_vp.transparent_bg = false
	dye_vp.disable_3d = true
	dye_vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS
	dye_vp.render_target_clear_mode = SubViewport.CLEAR_MODE_NEVER
	add_child(dye_vp)
	dye = DyePainter.new()
	dye.c = self
	dye_vp.add_child(dye)
	surface = Sprite2D.new()
	surface.texture = dye_vp.get_texture()
	mat = ShaderMaterial.new()
	mat.shader = load("res://shaders/liquid.gdshader")
	surface.material = mat
	mask.add_child(surface)
	scum_layer = ScumLayer.new()
	scum_layer.c = self
	mask.add_child(scum_layer)
	floaters = Node2D.new()
	mask.add_child(floaters)
	bubbles = Bubbles.new()
	bubbles.c = self
	mask.add_child(bubbles)
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/cauldron.png")
	sprite.scale = SPR_SCALE
	add_child(sprite)
	steam = CPUParticles2D.new()
	steam.amount = 26
	steam.lifetime = 3.2
	steam.texture = _blob(48)
	steam.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	steam.direction = Vector2(0, -1)
	steam.spread = 18.0
	steam.gravity = Vector2(6, -18)
	steam.initial_velocity_min = 30.0
	steam.initial_velocity_max = 60.0
	steam.scale_amount_min = 1.2
	steam.scale_amount_max = 2.6
	var sc := Curve.new()
	sc.add_point(Vector2(0, 0.4))
	sc.add_point(Vector2(1, 1.6))
	steam.scale_amount_curve = sc
	var ramp := Gradient.new()
	ramp.set_color(0, Color(1, 1, 1, 0))
	ramp.add_point(0.2, Color(1, 1, 1, 0.16))
	ramp.set_color(ramp.get_point_count() - 1, Color(1, 1, 1, 0))
	steam.color_ramp = ramp
	steam.z_index = 3
	add_child(steam)
	wisps = Wisps.new()
	wisps.c = self
	wisps.z_index = 3
	add_child(wisps)

static func _blob(px: int) -> Texture2D:
	var gt := GradientTexture2D.new()
	gt.width = px
	gt.height = px
	gt.fill = GradientTexture2D.FILL_RADIAL
	gt.fill_from = Vector2(0.5, 0.5)
	gt.fill_to = Vector2(1.0, 0.5)
	var gr := Gradient.new()
	gr.set_color(0, Color.WHITE)
	gr.add_point(0.45, Color(1, 1, 1, 0.55))
	gr.set_color(gr.get_point_count() - 1, Color(1, 1, 1, 0))
	gt.gradient = gr
	return gt

# ---------------------------------------------------------------- geometry
func open_center() -> Vector2:
	return (OPEN_C - TEX * 0.5) * SPR_SCALE

func open_radii() -> Vector2:
	return OPEN_R * SPR_SCALE

func liquid_center() -> Vector2:
	return open_center() + Vector2(0, _level_d)

func liquid_radii() -> Vector2:
	return open_radii() * Vector2(0.95, 0.9)

## Local point -> unit disk on the liquid surface.
func to_disk(lp: Vector2) -> Vector2:
	var r := liquid_radii()
	return (lp - liquid_center()) / r

func from_disk(d: Vector2) -> Vector2:
	return liquid_center() + d * liquid_radii()

func in_opening(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / open_radii()
	return d.length() < 1.0

## A falling thing at gp has reached the surface?
func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / open_radii()
	return absf(d.x) < 0.92 and lp.y > open_center().y - open_radii().y * 0.6 and lp.y < liquid_center().y + liquid_radii().y * 0.6

## Somewhere above the pot, close enough to pour or tip into it.
func above(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / open_radii()
	return absf(d.x) < 0.9 and lp.y < liquid_center().y and lp.y > open_center().y - 650.0

func in_liquid(gp: Vector2) -> bool:
	if brew.water < 0.03:
		return false
	return to_disk(to_local(gp)).length() < 1.0

# ---------------------------------------------------------------- actions
func drop_in(h: Herb) -> void:
	var counts := {"leaves": 0, "flowers": 0, "stems": 0}
	if h.kind in ["sprig", "plant"]:
		counts.leaves = h.data.leaves.size()
		counts.flowers = h.data.flowers.size()
		counts.stems = maxi(1, h.data.stems.size() / 3)
	if h.species_id == "willow":
		# a strip of bark is all stem, and a good deal of it
		counts = {"leaves": 0, "flowers": 0, "stems": 10}
	var gp := h.global_position
	if brew.water < 0.03:
		# dry pot: it just lies at the bottom and scorches
		pass
	brew.add_herb(h.species_id, h.kind, counts, h.brew_prep())
	var big := h.kind in ["sprig", "plant"]
	var lp := to_local(gp)
	var d := to_disk(lp)
	if d.length() > 0.8:
		d = d.normalized() * 0.8
	h.get_parent().remove_child(h)
	floaters.add_child(h)
	h.held = false
	h.resting = true
	h.in_basket = true            # stops its own physics and wilting
	h.set_meta("disk", d)
	h.set_meta("sink", 0.0)
	h.set_meta("spin", randf_range(-0.6, 0.6))
	h.position = from_disk(d) - Vector2(0, 40)
	h.scale = Vector2.ONE * h.base_scale * (0.55 if big else 0.9)
	var plume := Brew.TABLE[h.species_id][h.kind if h.kind in ["leaf", "flower"] else ("stem" if h.species_id == "willow" else "leaf")].dye as Color
	dye.plume(d, plume, 14 if big else 7)
	h.set_meta("dye", plume)
	bubbles.splash(d, 1.0 if big else 0.6)
	splashed.emit(1.0 if big else 0.55)

func add_water(amount: float) -> void:
	brew.add_water(amount)

func stir(gp: Vector2, gvel: Vector2, delta: float) -> void:
	var lr := liquid_radii()
	var d := to_disk(to_local(gp))
	if d.length() > 1.1:
		return
	var v := (gvel / global_scale) / lr
	var r2 := maxf(d.length_squared(), 0.06)
	var w := (d.x * v.y - d.y * v.x) / r2         # + is clockwise on screen: sunwise
	w = clampf(w, -9.0, 9.0)
	brew.vortex = lerpf(brew.vortex, w * 0.8, clampf(delta * 2.2, 0.0, 1.0))
	stir_speed = maxf(stir_speed, absf(w))
	dye.wake(d, v)
	if v.length() > 0.6:
		bubbles.ripple(d, clampf(v.length() * 0.15, 0.2, 1.0))

## The skimmer drawn gently over the top lifts the scum it passes through,
## up to what its dish will hold. Swept fast, it only stirs. Returns how much
## it lifted.
const SKIM_FAST := 2.6          # liquid radii a second
func skim(gp: Vector2, gvel: Vector2, delta: float, room: float) -> float:
	if brew.water < 0.03:
		return 0.0
	var d := to_disk(to_local(gp))
	if d.length() > 1.05:
		return 0.0
	var v := (gvel / global_scale) / liquid_radii()
	# how fast across the screen, in pot-widths (up and down the same as across)
	var speed := (gvel / global_scale).length() / liquid_radii().x
	if speed > SKIM_FAST:
		stir(gp, gvel, delta)
		return 0.0
	var k := clampf(delta * (1.2 + speed * 1.5), 0.0, 0.5) * clampf(room * 5.0, 0.0, 1.0)
	var got := brew.skim(scum_layer.take_near(d, 0.32, k))
	if speed > 0.25:
		dye.wake(d, v * 0.3)
		if randf() < delta * 3.0:
			bubbles.ripple(d, 0.4)
	return got

func fill_from(amount: float) -> float:
	return brew.take(amount)

func empty_out() -> void:
	brew.reset()
	for f in floaters.get_children():
		f.queue_free()
	scum_layer.patches.clear()
	scum_layer.queue_redraw()
	dye.clear_to(Brew.CLEAR)

# ---------------------------------------------------------------- loop
var on_screen := true

func set_on_screen(v: bool) -> void:
	if v == on_screen:
		return
	on_screen = v
	dye_vp.render_target_update_mode = SubViewport.UPDATE_ALWAYS if v else SubViewport.UPDATE_DISABLED
	dye.set_process(v)
	scum_layer.set_process(v)
	bubbles.set_process(v)
	wisps.set_process(v)
	wall.set_process(v)

func _process(delta: float) -> void:
	t += delta
	if Device.shake > 0.3:
		brew.vortex += Device.shake * randf_range(-2.0, 2.0)
	brew.step(delta, fire, stir_speed)
	stir_speed = move_toward(stir_speed, 0.0, delta * 4.0)
	var target_d := lerpf(70.0, 6.0, clampf(brew.water / 1.2, 0.0, 1.0))
	_level_d = lerpf(_level_d, target_d, clampf(delta * 3.0, 0.0, 1.0))
	var lc := liquid_center()
	var lr := liquid_radii()
	var vis := brew.water > 0.02
	mask.visible = vis
	if vis:
		var poly := PackedVector2Array()
		for i in 48:
			var a := TAU * i / 48.0
			poly.append(lc + Vector2(cos(a) * lr.x, sin(a) * lr.y))
		mask.polygon = poly
		surface.position = lc
		surface.scale = Vector2(lr.x * 2.0 / DYE_SIZE.x, lr.y * 2.0 / DYE_SIZE.y)
	_swirl += brew.vortex * delta
	_glow = move_toward(_glow, 0.0, delta * 0.8)
	mat.set_shader_parameter("thick", brew.thickness())
	mat.set_shader_parameter("glow", _glow)
	mat.set_shader_parameter("glow_col", _glow_col)
	mat.set_shader_parameter("swirl", _swirl)
	mat.set_shader_parameter("fire", fire)
	mat.set_shader_parameter("boil", smoothstep(0.85, 1.0, brew.temp))
	mat.set_shader_parameter("t_time", t)
	# floaters orbit, bob and slowly sink, bleeding colour as they give up their virtue
	for f in floaters.get_children():
		var h := f as Herb
		var d: Vector2 = h.get_meta("disk")
		var r := d.length()
		var w := brew.vortex * (1.0 - r * r * 0.5)
		d = d.rotated(w * delta)
		d += Vector2(randf_range(-1, 1), randf_range(-1, 1)) * delta * 0.05 * (0.3 + brew.temp)
		d.x += Device.tilt * delta * 0.35
		if d.length() > 0.82:
			d = d.normalized() * 0.82
		h.set_meta("disk", d)
		var sink: float = h.get_meta("sink")
		sink = minf(1.0, sink + delta * (0.02 + brew.temp * 0.03))
		h.set_meta("sink", sink)
		var target := from_disk(d) + Vector2(0, sin(t * 2.0 + d.x * 5.0) * 2.5)
		h.position = h.position.lerp(target, clampf(delta * 6.0, 0.0, 1.0))
		h.rotation += (float(h.get_meta("spin")) + w * 0.8) * delta
		h.freshness = maxf(0.0, h.freshness - delta * 0.02 * (0.3 + brew.temp))
		var liquid := brew.color()
		h.modulate = Color.WHITE.lerp(liquid, sink * 0.75)
		h.modulate.a = 1.0 - smoothstep(0.75, 1.0, sink)
		if randf() < delta * (0.6 + brew.temp * 3.0) * (1.0 - sink):
			dye.drip(d, h.get_meta("dye"))
		if sink >= 1.0:
			h.queue_free()
	# heat shows as bubbles and steam
	bubbles.rate = maxf(0.0, brew.temp - 0.5) * 70.0 * (1.0 if vis else 0.0)
	steam.emitting = vis and brew.temp > 0.45
	steam.modulate.a = clampf((brew.temp - 0.45) / 0.5, 0.05, 1.0)
	steam.position = lc + Vector2(0, -6)
	steam.emission_rect_extents = Vector2(lr.x * 0.7, lr.y * 0.3)
	rotation = tip_angle

signal reaction(kind: String)
var smoke: CPUParticles2D
var flare: CPUParticles2D

func _on_reacted(kind: String) -> void:
	match kind:
		"fizz":
			for i in 40:
				bubbles.items.append({"p": Vector2(randf_range(-0.8, 0.8), randf_range(-0.6, 0.6)), "r": randf_range(2.0, 5.0), "age": 0.0, "life": randf_range(0.2, 0.9)})
			bubbles.ring(Vector2.ZERO, Color(1, 1, 0.9))
		"curdle":
			for i in 18:
				dye.plume(Vector2(randf_range(-0.6, 0.6), randf_range(-0.5, 0.5)), Color("e8e0c8"), 2)
		"flash":
			_glow = 1.0
			_glow_col = Color(1, 1, 1)
			bubbles.ring(Vector2.ZERO, Color(1, 1, 1))
		"smoke":
			if smoke == null:
				smoke = CPUParticles2D.new()
				smoke.amount = 24
				smoke.lifetime = 3.0
				smoke.one_shot = true
				smoke.explosiveness = 0.6
				smoke.texture = _blob(64)
				smoke.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
				smoke.emission_rect_extents = Vector2(120, 20)
				smoke.direction = Vector2(0, -1)
				smoke.spread = 20.0
				smoke.initial_velocity_min = 40.0
				smoke.initial_velocity_max = 90.0
				smoke.gravity = Vector2(10, -20)
				smoke.scale_amount_min = 1.5
				smoke.scale_amount_max = 3.0
				var rr := Gradient.new()
				rr.set_color(0, Color(0.15, 0.17, 0.12, 0.0))
				rr.add_point(0.15, Color(0.15, 0.17, 0.12, 0.45))
				rr.set_color(rr.get_point_count() - 1, Color(0.2, 0.2, 0.18, 0.0))
				smoke.color_ramp = rr
				smoke.z_index = 3
				add_child(smoke)
			smoke.position = liquid_center() + Vector2(0, -10)
			smoke.restart()
			smoke.emitting = true
		"flare":
			# the spirit catches: a sheet of blue flame runs over the brew
			_glow = 1.0
			_glow_col = Color(0.45, 0.65, 1.0)
			if flare == null:
				flare = CPUParticles2D.new()
				flare.amount = 70
				flare.lifetime = 1.1
				flare.one_shot = true
				flare.explosiveness = 0.75
				flare.texture = _blob(48)
				flare.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
				flare.direction = Vector2(0, -1)
				flare.spread = 14.0
				flare.initial_velocity_min = 140.0
				flare.initial_velocity_max = 320.0
				flare.gravity = Vector2(0, -60)
				flare.scale_amount_min = 0.8
				flare.scale_amount_max = 2.2
				var fr := Gradient.new()
				fr.set_color(0, Color(0.7, 0.85, 1.0, 0.9))
				fr.add_point(0.4, Color(0.35, 0.5, 1.0, 0.6))
				fr.set_color(fr.get_point_count() - 1, Color(0.2, 0.2, 0.6, 0.0))
				flare.color_ramp = fr
				flare.z_index = 4
				add_child(flare)
			flare.emission_rect_extents = liquid_radii() * Vector2(0.85, 0.4)
			flare.position = liquid_center() + Vector2(0, -6)
			flare.restart()
			flare.emitting = true
			bubbles.ring(Vector2.ZERO, _glow_col)
	reaction.emit(kind)

func _on_woke(v: String) -> void:
	_glow = 1.0
	_glow_col = Brew.VIRTUES[v][3]
	bubbles.ring(Vector2.ZERO, _glow_col)
	woke.emit(v)

# ================================================================== pieces
class InnerWall extends Node2D:
	var c
	func _process(_d: float) -> void:
		queue_redraw()
	func _draw() -> void:
		var oc: Vector2 = c.open_center()
		var r: Vector2 = c.open_radii() * Vector2(0.99, 0.98)
		var poly := PackedVector2Array()
		for i in 48:
			var a := TAU * i / 48.0
			poly.append(oc + Vector2(cos(a) * r.x, sin(a) * r.y))
		draw_colored_polygon(poly, Color("17130f"))
		# the far wall catches a little firelight
		var band := PackedVector2Array()
		for i in 25:
			var a := PI + PI * i / 24.0
			band.append(oc + Vector2(cos(a) * r.x, sin(a) * r.y))
		for i in range(24, -1, -1):
			var a := PI + PI * i / 24.0
			band.append(oc + Vector2(cos(a) * r.x * 0.97, sin(a) * r.y * 0.8 + 6.0))
		var f: float = c.fire
		draw_colored_polygon(band, Color(0.13, 0.1, 0.08).lerp(Color(0.3, 0.17, 0.09), f * 0.5))

class DyePainter extends Node2D:
	## Paints the brew's colour into a canvas that is never cleared: each frame
	## the base colour is laid thinly over everything, so plumes of ingredient
	## colour stretch, swirl and slowly dissolve into it.
	var c
	var parts: Array = []        # {p: disk, v: disk vel, col, a, s, life}
	var wakes: Array = []
	var blob: Texture2D
	var _first := true
	var _clear_to := Color(-1, 0, 0)
	func _ready() -> void:
		blob = Cauldron._blob(64)
	func plume(d: Vector2, col: Color, n: int) -> void:
		for i in n:
			var a := randf() * TAU
			parts.append({"p": d + Vector2(cos(a), sin(a)) * randf() * 0.06, "v": Vector2(cos(a), sin(a)) * randf_range(0.15, 0.5),
				"col": col, "a": randf_range(0.5, 0.8), "s": randf_range(0.7, 1.4), "life": randf_range(3.0, 6.0)})
	func drip(d: Vector2, col: Color) -> void:
		parts.append({"p": d + Vector2(randf_range(-0.03, 0.03), randf_range(-0.03, 0.03)), "v": Vector2(randf_range(-0.05, 0.05), randf_range(-0.05, 0.05)),
			"col": col, "a": randf_range(0.25, 0.45), "s": randf_range(0.4, 0.9), "life": randf_range(2.0, 4.0)})
	func wake(d: Vector2, v: Vector2) -> void:
		wakes.append({"p": d, "v": v, "life": 0.4})
	func clear_to(col: Color) -> void:
		_clear_to = col
	func _process(delta: float) -> void:
		var vortex: float = c.brew.vortex
		var temp: float = c.brew.temp
		var thick: float = c.brew.thickness()
		for p in parts:
			var d: Vector2 = p.p
			var r := d.length()
			# solid-ish swirl that slows at the wall, plus wakes behind the ladle
			var flow := Vector2(-d.y, d.x) * vortex * (1.0 - r * r * 0.6)
			for w in wakes:
				var dd: float = d.distance_to(w.p)
				if dd < 0.35:
					flow += w.v * (1.0 - dd / 0.35) * 0.9
			# convection when hot: a slow roll from the centre out
			flow += d.normalized() * temp * temp * 0.06 * sin(c.t * 0.7 + r * 6.0)
			# tip the tablet and the brew runs to the low side
			flow.x += Device.tilt * 0.25
			p.v = p.v.lerp(flow, clampf(delta * (3.0 - thick * 2.0), 0.0, 1.0))
			p.p = d + p.v * delta
			if p.p.length() > 0.98:
				p.p = p.p.normalized() * 0.98
				p.v *= 0.3
			p.life -= delta
		parts = parts.filter(func(p): return p.life > 0.0)
		if parts.size() > 420:
			parts = parts.slice(parts.size() - 420)
		for w in wakes:
			w.life -= delta
		wakes = wakes.filter(func(w): return w.life > 0.0)
		queue_redraw()
	func _draw() -> void:
		var sz := Vector2(Cauldron.DYE_SIZE)
		var base: Color = c.brew.color()
		if _first or _clear_to.r >= 0.0:
			draw_rect(Rect2(Vector2.ZERO, sz), base if _first else _clear_to)
			_first = false
			_clear_to = Color(-1, 0, 0)
		else:
			var k := clampf(get_process_delta_time() * 0.9, 0.0, 0.25)
			draw_rect(Rect2(Vector2.ZERO, sz), Color(base, k))
		for p in parts:
			var q := (Vector2(p.p) + Vector2.ONE) * 0.5 * sz
			var fade: float = clampf(p.life / 1.5, 0.0, 1.0)
			var col: Color = p.col
			col.a = p.a * fade * 0.5
			var speed: float = Vector2(p.v).length()
			var stretch := 1.0 + clampf(speed * 4.0, 0.0, 2.5)
			var s: float = p.s * 22.0
			draw_set_transform(q, Vector2(p.v).angle() if speed > 0.01 else 0.0, Vector2(stretch, 1.0 / sqrt(stretch)))
			draw_texture_rect(blob, Rect2(Vector2(-s, -s * 0.5), Vector2(s * 2.0, s)), false, col)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class ScumLayer extends Node2D:
	## The grey froth a simmer throws up out of the muck: patches that come
	## up in the middle where the heat rises, drift out to the wall and ride
	## the swirl, until they're skimmed off or beaten back in.
	var c
	var patches: Array = []      # {p: disk, a: amount, s: seed}
	var _drawn := 0.0
	func total() -> float:
		var n := 0.0
		for q in patches:
			n += q.a
		return n
	## Take a share of every patch within rad of d (disk units).
	func take_near(d: Vector2, rad: float, k: float) -> float:
		var got := 0.0
		for q in patches:
			var dd := (q.p as Vector2).distance_to(d)
			if dd < rad:
				var x: float = q.a * k * (1.0 - 0.5 * dd / rad)
				q.a -= x
				got += x
		return got
	func _process(delta: float) -> void:
		var b: Brew = c.brew
		var tot := total()
		if b.scum > tot + 0.003:
			# more coming up: it gathers on the youngest patch, or starts another
			# (a lot at once, after a night or a reload, is spread over many)
			var more := b.scum - tot
			while more > 0.0001:
				if patches.is_empty() or (patches[patches.size() - 1].a > 0.035 and patches.size() < 16):
					var ang := randf() * TAU
					var far := randf_range(0.0, 0.3) if more < 0.05 else randf_range(0.5, 0.82)
					patches.append({"p": Vector2(cos(ang), sin(ang)) * far, "a": 0.0, "s": randi()})
				var q: Dictionary = patches[patches.size() - 1] if patches.size() < 16 else patches[randi() % patches.size()]
				var add := minf(more, maxf(0.0001, 0.04 - q.a)) if patches.size() < 16 else more
				q.a += add
				more -= add
		elif tot > b.scum + 0.0005 and tot > 0.0:
			# beaten back in, or taken off with the brew
			var k := b.scum / tot
			for q in patches:
				q.a *= k
		if patches.is_empty():
			if _drawn > 0.0:
				_drawn = 0.0
				queue_redraw()
			return
		var calm := 1.0 - clampf(absf(b.vortex) / 2.5, 0.0, 1.0)
		for q in patches:
			var d: Vector2 = q.p
			var r := d.length()
			d = d.rotated(b.vortex * delta * (1.0 - r * r * 0.5))
			# out to the wall, where scum always gathers
			if r < 0.78:
				var out := d / r if r > 0.01 else Vector2.RIGHT.rotated(float(q.s % 628) * 0.01)
				d += out * delta * 0.06 * (0.25 + calm)
			d.x += Device.tilt * delta * 0.3
			if d.length() > 0.84:
				d = d.normalized() * 0.84
			q.p = d
		patches = patches.filter(func(q): return q.a > 0.0006)
		_drawn = tot
		queue_redraw()
	func _draw() -> void:
		var lr: Vector2 = c.liquid_radii()
		var squash := lr.y / lr.x
		var base: Color = c.brew.color()
		var froth := Color("a3967a").lerp(base, 0.15)
		var under := Color("7c7058").lerp(base, 0.15)
		var fleck := Color("e4dbc2")
		var rng := RandomNumberGenerator.new()
		for q in patches:
			var a: float = q.a
			var cp: Vector2 = c.from_disk(q.p)
			var rad := 10.0 + sqrt(a) * 95.0
			var alpha := clampf(a * 35.0, 0.25, 0.92)
			rng.seed = q.s
			# a dull skin under the froth
			draw_set_transform(cp, 0.0, Vector2(1.0, squash))
			draw_circle(Vector2.ZERO, rad * 0.85, Color(under, alpha * 0.35), true, -1.0, true)
			var n := 5 + mini(int(a * 120.0), 9)
			for i in n:
				var o := Vector2(rng.randf_range(-1, 1), rng.randf_range(-1, 1)) * rad * 0.7
				var br := rad * rng.randf_range(0.25, 0.5)
				draw_set_transform(cp + Vector2(o.x, o.y * squash), 0.0, Vector2(1.0, squash))
				draw_circle(Vector2.ZERO, br, Color(froth, alpha * 0.8), true, -1.0, true)
				draw_circle(Vector2(-br * 0.25, -br * 0.3), br * 0.45, Color(fleck, alpha * 0.35), true, -1.0, true)
			# the little bubbles caught in it
			for i in mini(3 + int(a * 60.0), 10):
				var o2 := Vector2(rng.randf_range(-1, 1), rng.randf_range(-1, 1)) * rad * 0.75
				draw_set_transform(cp + Vector2(o2.x, o2.y * squash), 0.0, Vector2(1.0, squash))
				draw_arc(Vector2.ZERO, rng.randf_range(1.5, 3.5), 0, TAU, 8, Color(1, 1, 1, alpha * 0.55), 1.0, true)
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

class Bubbles extends Node2D:
	## Bubbles grow with the heat, pop slowly when the brew is thick; splashes
	## and ripple rings.
	var c
	var rate := 0.0
	var items: Array = []        # {p, r, age, life}
	var rings: Array = []        # {p, age, life, col, big}
	var drops: Array = []
	var _acc := 0.0
	func splash(d: Vector2, strength: float) -> void:
		rings.append({"p": d, "age": 0.0, "life": 0.9, "col": Color(1, 1, 1, 0.5), "big": 0.4 * strength})
		for i in int(10 * strength):
			var a := randf_range(PI * 1.1, PI * 1.9)
			drops.append({"p": c.from_disk(d), "v": Vector2(cos(a) * randf_range(40, 160), sin(a) * randf_range(120, 300) * strength), "life": 0.7})
	func ripple(d: Vector2, strength: float) -> void:
		if rings.size() < 14 and randf() < 0.25:
			rings.append({"p": d, "age": 0.0, "life": 0.7, "col": Color(1, 1, 1, 0.22 * strength), "big": 0.18})
	func ring(d: Vector2, col: Color) -> void:
		rings.append({"p": d, "age": 0.0, "life": 1.6, "col": Color(col, 0.9), "big": 1.3})
	func _process(delta: float) -> void:
		var thick: float = c.brew.thickness()
		var temp: float = c.brew.temp
		_acc += rate * delta
		while _acc >= 1.0:
			_acc -= 1.0
			var a := randf() * TAU
			var rr := sqrt(randf()) * 0.85
			var big := lerpf(0.4, 1.0, smoothstep(0.75, 1.0, temp)) * (1.0 + thick * 1.2)
			items.append({"p": Vector2(cos(a), sin(a)) * rr, "r": randf_range(2.0, 6.0) * big, "age": 0.0, "life": randf_range(0.25, 0.7) * (1.0 + thick * 2.5)})
		for b in items:
			b.age += delta
			b.p = Vector2(b.p).rotated(c.brew.vortex * delta)
		var popped := items.filter(func(b): return b.age >= b.life)
		for b in popped:
			if b.r > 7.0:
				rings.append({"p": b.p, "age": 0.0, "life": 0.4, "col": Color(1, 1, 1, 0.3), "big": b.r * 0.012})
		items = items.filter(func(b): return b.age < b.life)
		for r in rings:
			r.age += delta
		rings = rings.filter(func(r): return r.age < r.life)
		for d in drops:
			d.v.y += 900.0 * delta
			d.p += d.v * delta
			d.life -= delta
		drops = drops.filter(func(d): return d.life > 0.0)
		queue_redraw()
	func _draw() -> void:
		var lr: Vector2 = c.liquid_radii()
		var squash := lr.y / lr.x
		var base: Color = c.brew.color()
		for b in items:
			var q: Vector2 = c.from_disk(b.p)
			var k: float = b.age / b.life
			var rad: float = b.r * (0.4 + 0.6 * sqrt(k))
			var dome := base.lightened(0.25)
			draw_set_transform(q, 0.0, Vector2(1.0, squash * 1.4))
			draw_circle(Vector2.ZERO, rad, Color(dome, 0.55), true, -1.0, true)
			draw_arc(Vector2.ZERO, rad, 0, TAU, 16, Color(1, 1, 1, 0.35), 1.2, true)
			draw_circle(Vector2(-rad * 0.35, -rad * 0.35), rad * 0.28, Color(1, 1, 1, 0.7), true, -1.0, true)
			draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
		for r in rings:
			var q2: Vector2 = c.from_disk(r.p)
			var k2: float = r.age / r.life
			var col: Color = r.col
			col.a *= (1.0 - k2)
			var rad2: float = lr.x * r.big * (0.15 + k2)
			draw_set_transform(q2, 0.0, Vector2(1.0, squash))
			draw_arc(Vector2.ZERO, rad2, 0, TAU, 40, col, 2.5, true)
			draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
		for d in drops:
			draw_circle(d.p, 3.0, Color(base.lightened(0.3), clampf(d.life * 2.0, 0.0, 1.0)), true, -1.0, true)

class Wisps extends Node2D:
	## A coloured thread of scent rises for every virtue that is awake; a
	## fainter, flickering one for a virtue that is nearly there.
	var c
	var shown := {}              # virtue -> alpha
	func _process(delta: float) -> void:
		var b: Brew = c.brew
		for v in Brew.VIRTUES:
			var target := 0.0
			if b.awake.has(v):
				target = clampf(0.55 + b.awake[v] * 0.6, 0.0, 1.0)
			else:
				var n := b.nearness(v)
				if n > 0.35:
					target = (n - 0.35) * 0.5 * (0.6 + 0.4 * sin(c.t * 9.0 + n * 20.0))
			var cur: float = shown.get(v, 0.0)
			shown[v] = move_toward(cur, target, delta * 0.8)
		var bane: float = b.bane
		shown["bane"] = move_toward(shown.get("bane", 0.0), clampf((bane - 0.12) * 1.5, 0.0, 0.8), delta * 0.5)
		queue_redraw()
	func _draw() -> void:
		var lc: Vector2 = c.liquid_center()
		var lr: Vector2 = c.liquid_radii()
		var i := 0
		for v in shown:
			var a: float = shown[v]
			if a < 0.02:
				i += 1
				continue
			var col: Color = Color("2c3a22") if v == "bane" else Brew.VIRTUES[v][3]
			var ox := sin(i * 2.4) * lr.x * 0.45
			var base := lc + Vector2(ox, -lr.y * 0.1)
			var pts := PackedVector2Array()
			var cols := PackedColorArray()
			var tt: float = c.t
			var n := 26
			for k in n:
				var u := float(k) / (n - 1)
				var y := -u * 330.0
				var x := 0.0
				match v:
					"sleep":
						x = sin(tt * 0.7 + u * 5.0 + i) * 40.0 * u
					"soothing":
						x = sin(tt * 1.0 + u * 4.0 + i) * 24.0 * u
					"courage":
						x = sin(tt * 6.0 + u * 13.0 + i) * 12.0 * u + sin(tt * 11.0 + u * 30.0) * 4.0 * u
					"cleansing":
						x = sin(tt * 1.6 + u * 2.0 + i) * 8.0 * u
					"binding":
						x = sin(tt * 2.2 + u * 16.0 + i) * 14.0 * u
					"clarity":
						x = sin(tt * 0.9 + u * 3.0 + i) * 6.0 * u
					"warming":
						x = sin(tt * 1.4 + u * 6.0 + i) * 26.0 * u
					"vigour":
						x = (fmod(u * 9.0 + tt * 1.5, 2.0) - 1.0) * 16.0 * u
					"bane":
						x = sin(tt * 0.5 + u * 3.0 + i) * 50.0 * u
						y = -u * 160.0
				pts.append(base + Vector2(x, y))
				var fade := sin(u * PI) * a
				cols.append(Color(col, fade * (0.9 if v != "bane" else 0.7)))
			var soft := PackedColorArray()
			for k in cols.size():
				soft.append(Color(cols[k], cols[k].a * 0.3))
			draw_polyline_colors(pts, soft, 22.0 if v == "bane" else 16.0, true)
			draw_polyline_colors(pts, cols, 10.0 if v == "bane" else 6.0, true)
			var hl := PackedColorArray()
			for k in cols.size():
				hl.append(Color(col.lightened(0.5), cols[k].a * 0.8))
			if v != "bane":
				draw_polyline_colors(pts, hl, 1.6, true)
			if v == "clarity":
				for k in 4:
					var u2 := fmod(tt * 0.25 + k * 0.25, 1.0)
					var sp := pts[int(u2 * (pts.size() - 1))]
					draw_circle(sp + Vector2(sin(tt * 3.0 + k) * 8.0, 0), 2.2, Color(1, 1, 0.9, a * sin(u2 * PI)), true, -1.0, true)
			i += 1
