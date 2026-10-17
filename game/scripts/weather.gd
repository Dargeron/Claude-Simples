class_name Weather
extends Node2D
## The day's weather: fair, rain, a morning mist, or in winter snow. Rain runs down the
## glasshouse panes and falls slantwise across the lane; mist lies in the lane
## and fogs the glass until the sun burns it off. Rain dims the light the
## plants live on, waters the wild ones, and keeps all but the most anxious
## villager at home.

var g
var today := "fair"
var rain := 0.0                # eased intensity 0..1
var snow := 0.0
var mist := 0.0
var winter := false            # frost at the edges of the glass
var _frost_drawn := false
var _was_active := false
var t := 0.0
var glass: Glass
var fall: Fall
var fog: Fog
var rain_player: AudioStreamPlayer
var glass_player: AudioStreamPlayer
# a summer storm: the rain heavier, lightning, and thunder rolling after it
var storm := false
var flash := 0.0
var _flash_t := 6.0
var _thunder_t := -1.0
var _thunder_near := false
var _flash_layer: CanvasLayer
var _flash_rect: ColorRect
var thunder_players: Array = []

func build(garden) -> void:
	g = garden
	glass = Glass.new()
	glass.w = self
	glass.z_index = -5
	add_child(glass)
	fall = Fall.new()
	fall.w = self
	fall.z_index = 8
	add_child(fall)
	fog = Fog.new()
	fog.w = self
	fog.z_index = 7
	add_child(fog)
	rain_player = _loop("rain_loop")
	glass_player = _loop("rain_glass")
	for n in ["thunder1", "thunder2"]:
		var tp := AudioStreamPlayer.new()
		tp.stream = load("res://assets/audio/%s.ogg" % n)
		add_child(tp)
		thunder_players.append(tp)
	_flash_layer = CanvasLayer.new()
	_flash_layer.layer = 5
	add_child(_flash_layer)
	_flash_rect = ColorRect.new()
	_flash_rect.mouse_filter = Control.MOUSE_FILTER_IGNORE
	_flash_rect.color = Color(0.9, 0.93, 1.0, 0.0)
	var add_mat := CanvasItemMaterial.new()
	add_mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	_flash_rect.material = add_mat
	_flash_rect.visible = false
	_flash_layer.add_child(_flash_rect)

func _loop(n: String) -> AudioStreamPlayer:
	var p := AudioStreamPlayer.new()
	var st: AudioStreamOggVorbis = load("res://assets/audio/%s.ogg" % n)
	st.loop = true
	p.stream = st
	p.volume_db = -80.0
	add_child(p)
	p.play()
	return p

## A new morning: what kind of day is it?
func roll(season := "spring") -> void:
	winter = season == "winter"
	var chance := Seasons.weather_chance(season)
	var r := randf()
	var acc := 0.0
	for k in chance:
		acc += chance[k]
		if r <= acc:
			today = k
			storm = today == "rain" and season in ["summer", "autumn"] and randf() < 0.35
			return
	today = "fair"
	storm = false

## 0 dry .. 1 pouring: how much the sky is weighing on the day right now.
func wet() -> float:
	return rain

## A gentle grey over everything when it rains.
func tint() -> Color:
	var c := Color.WHITE.lerp(Color(0.66, 0.7, 0.8), rain)
	c = c.lerp(Color(0.86, 0.9, 1.0), snow)
	return c.lerp(Color(0.94, 0.95, 0.98), mist * 0.6)

func _process(delta: float) -> void:
	t += delta
	# rain comes and goes in heavier and lighter spells through the day
	var want_rain := 0.0
	if today == "rain":
		want_rain = 0.65 + 0.35 * sin(t * 0.21) * sin(t * 0.07 + 1.0)
		if storm:
			want_rain = maxf(want_rain, 0.85)
	rain = move_toward(rain, want_rain, delta * 0.25)
	snow = move_toward(snow, (0.7 + 0.3 * sin(t * 0.13)) if today == "snow" else 0.0, delta * 0.2)
	var want_mist: float = (1.0 - smoothstep(0.15, 0.4, g.day_t)) if today == "mist" else 0.0
	mist = move_toward(mist, want_mist, delta * 0.2)
	# where you stand decides what you hear: drumming on the glass, the open
	# lane, or a muffled patter through the cottage walls
	var cx: float = -g.world.position.x / g.world.scale.x + g.vs.x * 0.5
	var outside := 1.0 if cx > g.lane.ox and cx < g.world_w else 0.0
	var in_glass := 1.0 if cx < g.garden_w else 0.0
	var rv := rain * (1.0 if outside > 0.0 else (0.04 if g.in_cellar else 0.25))
	Snd.set_vol(rain_player, linear_to_db(maxf(rv, 0.0001)) - 4.0 if rv > 0.01 else -80.0)
	var gv := rain * in_glass
	Snd.set_vol(glass_player, linear_to_db(maxf(gv, 0.0001)) - 2.0 if gv > 0.01 else -80.0)
	var active := rain > 0.001 or mist > 0.001 or snow > 0.001
	if active:
		glass.queue_redraw()
		fall.queue_redraw()
		fog.queue_redraw()
	elif winter != _frost_drawn or _was_active:
		# frost alone doesn't move: draw it once
		glass.queue_redraw()
		fall.queue_redraw()
		fog.queue_redraw()
	_frost_drawn = winter
	_was_active = active
	_update_storm(delta, outside, in_glass)
	glass.visible = rain > 0.001 or mist > 0.001 or winter
	fall.visible = rain > 0.001 or snow > 0.001
	fog.visible = mist > 0.001

## Lightning now and then while the storm is at its height, and the
## thunder after it: close and cracking, or far off and rolling.
func _update_storm(delta: float, outside: float, in_glass: float) -> void:
	if storm and today == "rain" and rain > 0.5 and not g.sleeping:
		_flash_t -= delta
		if _flash_t <= 0.0:
			_flash_t = randf_range(9.0, 28.0)
			_thunder_near = randf() < 0.4
			flash = 1.0
			_thunder_t = randf_range(0.2, 0.8) if _thunder_near else randf_range(1.2, 3.0)
	if _thunder_t > 0.0:
		_thunder_t -= delta
		if _thunder_t <= 0.0:
			var tp: AudioStreamPlayer = thunder_players[0 if _thunder_near else 1]
			# heard through the walls indoors, open-air outside
			tp.volume_db = (-4.0 if outside > 0.0 else (-8.0 if in_glass > 0.0 else (-22.0 if g.in_cellar else -13.0))) - (0.0 if _thunder_near else 4.0)
			tp.pitch_scale = randf_range(0.85, 1.05)
			tp.play()
			g._buzz(60 if _thunder_near else 25)
	if flash > 0.0:
		flash = maxf(0.0, flash - delta * 3.2)
		# a double flicker, as lightning has
		var k := flash * (0.6 + 0.4 * absf(sin(flash * 18.0)))
		var room := 1.0 if outside > 0.0 else (0.75 if in_glass > 0.0 else (0.0 if g.in_cellar else 0.3))
		_flash_rect.size = g.vs
		_flash_rect.color.a = k * 0.45 * room
		_flash_rect.visible = true
	elif _flash_rect.visible:
		_flash_rect.visible = false

## Visible span of world x, so nothing is drawn off screen.
func view() -> Vector2:
	var z: float = g.world.scale.x
	var x0: float = -g.world.position.x / z
	return Vector2(x0 - 50.0, x0 + g.vs.x / z + 50.0)

class Glass extends Node2D:
	## Drops running down the glasshouse panes, behind the plants.
	var w
	var drops: Array = []
	func _ensure() -> void:
		if not drops.is_empty():
			return
		var rng := RandomNumberGenerator.new()
		rng.seed = 11
		for i in 240:
			drops.append({"x": rng.randf(), "y": rng.randf(), "v": rng.randf_range(0.015, 0.06), "r": rng.randf_range(2.5, 6.0), "ph": rng.randf() * TAU, "trail": rng.randf_range(30.0, 110.0)})
	func _draw() -> void:
		var g = w.g
		var vw: Vector2 = w.view()
		if vw.x > g.garden_w:
			return
		_ensure()
		var top := 20.0
		var bot: float = g.bench_y - 70.0
		if w.winter:
			_frost(Vector2(-200.0, g.garden_w + 200.0), top, bot)
		var k: float = w.rain
		# the panes go grey and a little blurred with wet
		if k > 0.0 or w.mist > 0.0:
			var a: float = 0.1 * k + 0.22 * w.mist
			draw_rect(Rect2(Vector2(maxf(0.0, vw.x), top), Vector2(minf(g.garden_w, vw.y) - maxf(0.0, vw.x), bot - top)), Color(0.85, 0.88, 0.92, a))
		if k <= 0.01:
			return
		var dt := get_process_delta_time()
		var n := int(drops.size() * clampf(k * 1.2, 0.0, 1.0))
		for i in n:
			var d: Dictionary = drops[i]
			# drops hesitate, then run
			var run := 0.5 + 0.5 * sin(w.t * 1.3 + d.ph)
			d.y += d.v * dt * (0.3 + run * 1.5)
			if d.y > 1.0:
				d.y = 0.0
				d.x = randf()
			var x: float = d.x * g.garden_w + sin(d.y * 20.0 + d.ph) * 3.0
			if x < vw.x or x > vw.y:
				continue
			var y: float = lerpf(top, bot, d.y)
			# a wet trail, then the bead: dark below where it bends the light, bright above
			draw_line(Vector2(x, y - d.trail), Vector2(x, y), Color(0.75, 0.82, 0.88, 0.22 * k), d.r * 0.8, true)
			draw_circle(Vector2(x, y + d.r * 0.25), d.r * 1.05, Color(0.2, 0.26, 0.3, 0.35 * k), true, -1.0, true)
			draw_circle(Vector2(x, y), d.r, Color(0.82, 0.9, 0.95, 0.55 * k), true, -1.0, true)
			draw_circle(Vector2(x - d.r * 0.3, y - d.r * 0.35), d.r * 0.38, Color(1, 1, 1, 0.85 * k), true, -1.0, true)

	## Frost in from the bottom and the corners of the glass, and fern-like
	## feathers of it climbing the panes.
	var frost_blob: Texture2D
	func _frost(vw: Vector2, top: float, bot: float) -> void:
		var g = w.g
		if frost_blob == null:
			frost_blob = Cauldron._blob(96)
		var rng := RandomNumberGenerator.new()
		rng.seed = 5
		var x0: float = maxf(0.0, vw.x)
		var x1: float = minf(g.garden_w, vw.y)
		# a white bloom along the sill
		var x := 0.0
		while x < g.garden_w:
			var r := rng.randf_range(60.0, 120.0)
			if x > x0 - 150.0 and x < x1 + 150.0:
				draw_texture_rect(frost_blob, Rect2(Vector2(x - r, bot - r * 0.7), Vector2(r * 2.0, r * 1.2)), false, Color(0.96, 0.98, 1.0, 0.55))
			x += r * 0.9
		x = 0.0
		while x < g.garden_w:
			var px := x + rng.randf_range(0.0, 50.0)
			x += rng.randf_range(30.0, 70.0)
			if px < vw.x - 100.0 or px > vw.y + 100.0:
				continue
			var base := Vector2(px, bot - rng.randf_range(0.0, 30.0))
			var ang := -PI * 0.5 + rng.randf_range(-0.7, 0.7)
			var ln := rng.randf_range(50.0, 150.0)
			var tip := base + Vector2(cos(ang), sin(ang)) * ln
			draw_line(base + Vector2(1, 1), tip + Vector2(1, 1), Color(0.45, 0.55, 0.65, 0.25), 2.4, true)
			draw_line(base, tip, Color(0.97, 0.99, 1.0, 0.85), 2.0, true)
			for j in 6:
				var u := (j + 1) / 7.0
				var q := base.lerp(tip, u)
				for sd in [-1.0, 1.0]:
					var a2: float = ang + sd * 0.75
					var e := q + Vector2(cos(a2), sin(a2)) * ln * 0.28 * (1.0 - u)
					draw_line(q + Vector2(1, 1), e + Vector2(1, 1), Color(0.45, 0.55, 0.65, 0.2), 1.6, true)
					draw_line(q, e, Color(0.97, 0.99, 1.0, 0.75), 1.4, true)

class Fall extends Node2D:
	## Rain falling across the lane, in front of everything.
	var w
	var streaks: Array = []
	var splashes: Array = []
	## As many streaks as the outdoors is wide: the lane and the river both.
	func _ensure(span_k: float) -> void:
		var count := int(480 * span_k)
		if streaks.size() == count:
			return
		streaks.clear()
		var rng := RandomNumberGenerator.new()
		rng.seed = 23
		for i in count:
			streaks.append({"x": rng.randf(), "y": rng.randf(), "l": rng.randf_range(40.0, 95.0), "v": rng.randf_range(1.1, 1.6), "a": rng.randf_range(0.3, 0.6)})
	func _draw() -> void:
		var g = w.g
		var vw: Vector2 = w.view()
		var x0: float = g.lane.ox
		var x1: float = g.world_w
		if vw.y < x0:
			return
		var span_k: float = maxf(1.0, (x1 - x0) / maxf(1.0, g.lane.width()))
		_ensure(span_k)
		var dt := get_process_delta_time()
		var h: float = g.vs.y
		if w.snow > 0.001:
			_snow(vw, x0, x1, h, dt, span_k)
		var k: float = w.rain
		var slant := Vector2(-0.28, 1.0).normalized()
		var n := int(streaks.size() * k)
		for i in n:
			var s: Dictionary = streaks[i]
			s.y += s.v * dt * 1.4
			if s.y > 1.0:
				s.y -= 1.0
				s.x = randf()
				if randf() < 0.35:
					splashes.append({"p": Vector2(x0 + s.x * (x1 - x0), h * randf_range(0.82, 0.98)), "a": 0.0})
			var p := Vector2(x0 + s.x * (x1 - x0) + s.y * 180.0, s.y * (h + 80.0) - 40.0)
			if p.x < vw.x or p.x > vw.y:
				continue
			draw_line(p + Vector2(1.5, 0), p + Vector2(1.5, 0) + slant * s.l, Color(0.2, 0.25, 0.32, s.a * k * 0.3), 1.6, true)
			draw_line(p, p + slant * s.l, Color(0.88, 0.92, 1.0, s.a * k), 2.0, true)
		for sp in splashes:
			sp.a += dt * 3.0
		if k <= 0.001:
			splashes.clear()
			return
		splashes = splashes.filter(func(sp): return sp.a < 1.0)
		for sp in splashes:
			var pp: Vector2 = sp.p
			if pp.x < vw.x or pp.x > vw.y:
				continue
			var r: float = 3.0 + sp.a * 10.0
			draw_arc(pp, r, PI * 1.05, PI * 1.95, 8, Color(0.9, 0.94, 1.0, (1.0 - sp.a) * 0.5 * k), 1.4, true)

	var flakes: Array = []
	func _snow(vw: Vector2, x0: float, x1: float, h: float, dt: float, span_k: float) -> void:
		var count := int(420 * span_k)
		if flakes.size() != count:
			flakes.clear()
			var rng := RandomNumberGenerator.new()
			rng.seed = 41
			for i in count:
				flakes.append({"x": rng.randf(), "y": rng.randf(), "r": rng.randf_range(2.5, 6.0), "v": rng.randf_range(0.05, 0.12), "ph": rng.randf() * TAU})
		var n := int(flakes.size() * w.snow)
		for i in n:
			var f: Dictionary = flakes[i]
			f.y += f.v * dt * (0.6 + f.r * 0.15)
			if f.y > 1.0:
				f.y -= 1.0
				f.x = randf()
			var p := Vector2(x0 + f.x * (x1 - x0) + sin(w.t * 0.8 + f.ph) * 30.0, f.y * (h + 40.0) - 20.0)
			if p.x < vw.x or p.x > vw.y:
				continue
			draw_circle(p + Vector2(0.8, 1.2), f.r, Color(0.4, 0.48, 0.6, 0.25), true, -1.0, true)
			draw_circle(p, f.r, Color(1, 1, 1, 0.92), true, -1.0, true)

class Fog extends Node2D:
	## A low morning mist over the lane, thickest along the hedge.
	var w
	var band: GradientTexture2D
	var blob: Texture2D
	func _ready() -> void:
		band = GradientTexture2D.new()
		band.width = 4
		band.height = 128
		band.fill_from = Vector2(0, 0)
		band.fill_to = Vector2(0, 1)
		var gr := Gradient.new()
		gr.set_color(0, Color(0.95, 0.96, 0.98, 0.0))
		gr.add_point(0.45, Color(0.95, 0.96, 0.98, 0.75))
		gr.add_point(0.75, Color(0.95, 0.96, 0.98, 0.5))
		gr.set_color(gr.get_point_count() - 1, Color(0.95, 0.96, 0.98, 0.15))
		band.gradient = gr
		blob = Cauldron._blob(128)
	func _draw() -> void:
		var g = w.g
		var vw: Vector2 = w.view()
		var x0: float = maxf(g.lane.ox, vw.x)
		var x1: float = minf(g.world_w, vw.y)
		if x1 <= x0:
			return
		var m: float = w.mist
		var h: float = g.vs.y
		draw_texture_rect(band, Rect2(Vector2(x0, h * 0.25), Vector2(x1 - x0, h * 0.75)), false, Color(1, 1, 1, m * 0.85))
		# slow drifting wisps, spaced evenly along the whole of the outdoors
		var span: float = g.world_w - g.lane.ox + 800.0
		for i in int(ceil(span / 410.0)):
			var cx: float = fmod(i * 410.0 + w.t * (10.0 + (i % 5) * 4.0), span) + g.lane.ox - 400.0
			if cx < vw.x - 400.0 or cx > vw.y + 400.0:
				continue
			var cy := h * (0.5 + 0.08 * sin(i * 1.7))
			draw_texture_rect(blob, Rect2(Vector2(cx - 300.0, cy - 90.0), Vector2(600.0, 180.0)), false, Color(1, 1, 1, m * 0.35))
