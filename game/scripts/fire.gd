class_name Fire
extends Node2D
## A wood fire on the hearth. Logs are fuel; the bellows blow it up for a few
## seconds. Its intensity heats whatever hangs above and lights the room.

signal crackled(strength: float)

var fuel := 1.0               # roughly logs' worth of wood left
var intensity := 0.5
var boost := 0.0              # from the bellows, fades fast
var embers := 1.0             # what's left to revive when the wood is gone
var logs: Array = []          # visual logs: {ang, len, off, burn, seed}
var flames: CPUParticles2D
var tongues: CPUParticles2D
var sparks: CPUParticles2D
var light: PointLight2D
var glow: Sprite2D
var t := 0.0
var dark := 0.0               # how dark the room is, 0 day .. 1 night
var _crackle := 0.0
var _tongues: Array = []
var on_screen := true

func _ready() -> void:
	var add := CanvasItemMaterial.new()
	add.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	glow = Sprite2D.new()
	glow.texture = _radial(256, Color(1.0, 0.55, 0.2, 0.55))
	glow.material = add
	glow.scale = Vector2(3.2, 1.6)
	glow.position = Vector2(0, -40)
	add_child(glow)
	# small licks of light that break off the tongues
	flames = _flame_particles(22, 0.7, 40.0, 0.32)
	flames.material = add
	add_child(flames)
	tongues = _flame_particles(10, 0.5, 26.0, 0.22)
	tongues.material = add
	add_child(tongues)
	for i in 9:
		_tongues.append({"x": (i - 4) * 17.0 + randf_range(-5, 5), "h": randf_range(0.6, 1.15), "w": randf_range(16, 26), "ph": randf() * TAU, "sp": randf_range(5.0, 9.0)})
	sparks = CPUParticles2D.new()
	sparks.amount = 24
	sparks.lifetime = 1.6
	sparks.texture = _radial(8, Color(1, 0.8, 0.4))
	sparks.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	sparks.emission_rect_extents = Vector2(70, 8)
	sparks.direction = Vector2(0, -1)
	sparks.spread = 30.0
	sparks.initial_velocity_min = 60.0
	sparks.initial_velocity_max = 190.0
	sparks.gravity = Vector2(0, -40)
	sparks.angular_velocity_min = -200
	sparks.angular_velocity_max = 200
	sparks.scale_amount_min = 0.4
	sparks.scale_amount_max = 1.0
	var sr := Gradient.new()
	sr.set_color(0, Color(1, 0.9, 0.5, 1))
	sr.set_color(1, Color(1, 0.3, 0.1, 0))
	sparks.color_ramp = sr
	sparks.material = add
	sparks.position = Vector2(0, -20)
	add_child(sparks)
	light = PointLight2D.new()
	light.texture = _radial(512, Color.WHITE, true)
	light.texture_scale = 4.5
	light.color = Color(1.0, 0.62, 0.3)
	light.energy = 0.8
	light.position = Vector2(0, -80)
	light.blend_mode = Light2D.BLEND_MODE_ADD
	add_child(light)
	for i in 2:
		add_log(true)

func _flame_particles(n: int, life: float, w: float, s: float) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = n
	p.lifetime = life
	p.texture = _radial(64, Color.WHITE)
	p.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	p.emission_rect_extents = Vector2(w * 2.0, 6)
	p.direction = Vector2(0, -1)
	p.spread = 12.0
	p.initial_velocity_min = 70.0
	p.initial_velocity_max = 140.0
	p.gravity = Vector2(0, -120)
	p.scale_amount_min = 0.7 * s
	p.scale_amount_max = 1.3 * s
	var sc := Curve.new()
	sc.add_point(Vector2(0, 1.0))
	sc.add_point(Vector2(0.5, 0.75))
	sc.add_point(Vector2(1, 0.1))
	p.scale_amount_curve = sc
	var ramp := Gradient.new()
	ramp.set_color(0, Color(1.0, 0.95, 0.7, 0.0))
	ramp.add_point(0.08, Color(1.0, 0.85, 0.45, 0.9))
	ramp.add_point(0.45, Color(1.0, 0.5, 0.15, 0.7))
	ramp.set_color(ramp.get_point_count() - 1, Color(0.6, 0.12, 0.05, 0.0))
	p.color_ramp = ramp
	p.position = Vector2(0, -14)
	p.emitting = true
	return p

static func _radial(px: int, col: Color, hard := false) -> Texture2D:
	var gt := GradientTexture2D.new()
	gt.width = px
	gt.height = px
	gt.fill = GradientTexture2D.FILL_RADIAL
	gt.fill_from = Vector2(0.5, 0.5)
	gt.fill_to = Vector2(1.0, 0.5)
	var gr := Gradient.new()
	gr.set_color(0, col)
	if hard:
		gr.add_point(0.35, Color(col, 0.6))
	gr.set_color(gr.get_point_count() - 1, Color(col, 0.0))
	gt.gradient = gr
	return gt

func add_log(quiet := false) -> void:
	fuel = minf(3.5, fuel + 1.0)
	embers = 1.0
	logs.append({"ang": randf_range(-0.35, 0.35) + (0.0 if logs.size() % 2 == 0 else PI), "len": randf_range(150, 190),
		"off": Vector2(randf_range(-30, 30), -8.0 - (logs.size() % 3) * 14.0), "burn": 0.0, "seed": randi()})
	if logs.size() > 4:
		logs.pop_front()
	if not quiet:
		sparks.restart()
		sparks.emitting = true
		crackled.emit(1.0)

func blow(amount: float) -> void:
	boost = minf(0.6, boost + amount)
	if embers > 0.05 or fuel > 0.0:
		sparks.emitting = true
		crackled.emit(0.6)

func _process(delta: float) -> void:
	t += delta
	boost = move_toward(boost, 0.0, delta * 0.22)
	var base := 0.0
	if fuel > 0.0:
		base = clampf(0.28 + 0.3 * fuel, 0.0, 0.9)
	var revive := boost if (fuel > 0.0 or embers > 0.05) else 0.0
	var target := clampf(base + revive, 0.0, 1.15)
	intensity = lerpf(intensity, target, clampf(delta * (2.5 if target > intensity else 0.5), 0.0, 1.0))
	fuel = maxf(0.0, fuel - delta * 0.006 * (0.4 + intensity))
	if fuel <= 0.0:
		embers = maxf(0.0, embers - delta * 0.02)
	var burned := 1.0 - clampf(fuel / maxf(1.0, logs.size()), 0.0, 1.0)
	for l in logs:
		l.burn = burned
	if fuel <= 0.0 and embers <= 0.0:
		logs.clear()
	var k := intensity
	flames.modulate.a = clampf(0.25 + k, 0.0, 1.0)
	flames.emitting = k > 0.04
	flames.initial_velocity_max = 90.0 + 120.0 * k
	flames.scale_amount_max = 0.9 + 0.8 * k
	tongues.emitting = k > 0.35
	tongues.modulate.a = clampf((k - 0.3) * 1.5, 0.05, 1.0)
	sparks.modulate.a = clampf(k * 0.6 + boost, 0.05, 1.0)
	var flick := 0.85 + 0.15 * sin(t * 13.0) * sin(t * 7.3 + 1.0)
	light.energy = (0.04 + 0.45 * dark + k * (0.12 + 1.5 * dark)) * flick
	glow.modulate.a = clampf(0.1 + k * 0.5, 0.0, 1.0) * flick * (0.5 + 0.5 * dark)
	glow.scale = Vector2(2.6 + k * 1.2, 1.3 + k * 0.8)
	_crackle -= delta
	if _crackle <= 0.0 and k > 0.2 and on_screen:
		_crackle = randf_range(0.4, 2.4) / (0.5 + k)
		crackled.emit(randf_range(0.2, 0.6) * k)
	if on_screen:
		queue_redraw()

func _draw() -> void:
	# ash bed
	draw_colored_polygon(Pot.ellipse(Vector2(0, 6), 150, 20), Color(0.28, 0.25, 0.23))
	draw_colored_polygon(Pot.ellipse(Vector2(-10, 3), 110, 12), Color(0.42, 0.39, 0.36))
	var heat: float = clampf(intensity + embers * 0.3, 0.0, 1.0)
	for i in 14:
		var x := sin(i * 7.31) * 110.0
		var y := 2.0 + cos(i * 3.7) * 8.0
		var g := 0.5 + 0.5 * sin(t * (2.0 + i * 0.3) + i)
		draw_circle(Vector2(x, y), 4.0 + (i % 3) * 2.0, Color(1.0, 0.35 + g * 0.3, 0.1, heat * (0.3 + 0.5 * g)), true, -1.0, true)
	for l in logs:
		_draw_log(l, heat)
	_draw_flames()

## Gouache flames: layered tongues that sway and flicker with the intensity.
func _draw_flames() -> void:
	var k := intensity
	if k < 0.03:
		return
	var n := 0
	for tg in _tongues:
		n += 1
		if n > 3 + int(k * 7.0):
			break
		var flick := 0.75 + 0.25 * sin(t * tg.sp + tg.ph) * sin(t * tg.sp * 0.63 + 1.3)
		var hgt: float = (40.0 + 150.0 * k) * tg.h * flick
		var w: float = tg.w * (0.6 + 0.5 * k)
		var base := Vector2(tg.x * (0.7 + 0.4 * k), -14.0)
		for layer in 3:
			var sc := [1.0, 0.68, 0.38][layer] as float
			var col := [Color(0.85, 0.22, 0.06, 0.55), Color(1.0, 0.55, 0.12, 0.75), Color(1.0, 0.9, 0.55, 0.9)][layer] as Color
			var pts := PackedVector2Array()
			var m := 12
			for i in m + 1:
				var u := float(i) / m
				var hw := w * sc * pow(sin(PI * (1.0 - u * 0.98)), 0.7) * pow(1.0 - u, 0.35)
				var sway := sin(t * 3.1 + tg.ph + u * 3.5) * 10.0 * u * u + sin(t * 7.0 + tg.ph) * 3.0 * u
				pts.append(base + Vector2(-hw + sway, -u * hgt * sc - (1.0 - sc) * 4.0))
			for i in range(m - 1, -1, -1):
				var u := float(i) / m
				var hw := w * sc * pow(sin(PI * (1.0 - u * 0.98)), 0.7) * pow(1.0 - u, 0.35)
				var sway := sin(t * 3.1 + tg.ph + u * 3.5) * 10.0 * u * u + sin(t * 7.0 + tg.ph) * 3.0 * u
				pts.append(base + Vector2(hw + sway, -u * hgt * sc - (1.0 - sc) * 4.0))
			draw_colored_polygon(pts, col)

const LOG_TEX := preload("res://assets/art/log.png")

func _draw_log(l: Dictionary, heat: float) -> void:
	var dir := Vector2(cos(l.ang), sin(l.ang) * 0.25)
	var len: float = l.len * (1.0 - l.burn * 0.35)
	var c: Vector2 = l.off
	# the painted log, its sawn end towards whichever side it was laid; it
	# blackens and shrinks as it burns
	var flip := dir.x < 0.0
	var rot := atan2(-dir.y, -dir.x) if flip else atan2(dir.y, dir.x)
	var hgt: float = len * LOG_TEX.get_height() / LOG_TEX.get_width() * 0.85 * (1.0 - l.burn * 0.25)
	var char_k := clampf(l.burn * 1.3, 0.0, 1.0)
	var tint := Color(0.78, 0.72, 0.66).lerp(Color(0.16, 0.12, 0.1), char_k)
	# the fire's own light on it
	tint = tint.lerp(Color(1.0, 0.62, 0.3), heat * 0.25 * (1.0 - char_k))
	draw_set_transform(c, rot, Vector2(-1.0 if flip else 1.0, 1.0))
	draw_texture_rect(LOG_TEX, Rect2(Vector2(-len * 0.5, -hgt * 0.5), Vector2(len, hgt)), false, tint)
	# glowing cracks
	var rng := RandomNumberGenerator.new()
	rng.seed = l.seed
	for i in 7:
		var u := rng.randf_range(-0.4, 0.3)
		var p := Vector2(u * len, rng.randf_range(-hgt * 0.3, hgt * 0.3))
		var g := 0.5 + 0.5 * sin(t * rng.randf_range(1.5, 4.0) + i)
		draw_line(p, p + Vector2(rng.randf_range(8, 20), rng.randf_range(-2, 2)), Color(1.0, 0.45 + 0.3 * g, 0.12, heat * (0.3 + 0.7 * l.burn) * (0.4 + 0.6 * g)), 2.5, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
