extends Node2D
## The workshop: the greenhouse bench (six unlabelled pots, three lookalike
## pairs, a sun beam crossing through the day, the harvest) and, through the
## post on the right, the hearth room with the cauldron.

const DAY_LEN := 300.0
const BENCH_V := 0.665
const WATER_SPEED := 230.0
const GRAVITY := 1500.0
const POT_SCALE := 0.72
const HOLD_TIME := 0.32
const SLOP := 18.0

var vs := Vector2(1920, 1200)
var world: Node2D
var world_w := 2800.0
var garden_w := 2800.0
var hearth: Hearth
var shop: Shop
var lane: Lane
var river: River
var cat: Cat
var stove: Stove
var loupe: Loupe
var butterflies: Butterflies
var birds: Birds
var burn_fx: CPUParticles2D
var _frost_hurt: Array = []        # what the last frost blackened, for the morning
var _frost_said := -1              # the day the evening warning was given
var announced_crosses := {}        # crosses already greeted when they first came up
var weather: Weather
var pail: Pail
var _pail_grab := Vector2.ZERO
var season := "spring"
# the view through the glasshouse windows, by season
const GLASS_BG := {"spring": "res://assets/art/bg_garden_spring.jpg", "summer": "res://assets/art/bg_garden.jpg",
	"autumn": "res://assets/art/bg_garden_autumn.jpg", "winter": "res://assets/art/bg_garden_winter.jpg"}
var _glass_season := "spring"
var potion_stream
var paper: Paper
var senses: Senses
var rack: Rack
var gnote
var nav
var _glide := NAN
var _last_world := Vector2.ZERO
var _scratch_vol := -80.0
var _basket_grab := Vector2.ZERO
var _zoom := 1.0
var day := 1
var _save_t := 0.0
var _loaded := false
var _zoom_active := false
var _zoom_base := Vector2.ZERO
var bg: Sprite2D
var bg_scale := 1.0
var bench_y := 950.0
var shaft: Polygon2D
var moon_shaft: Polygon2D
var candle_light: PointLight2D
var moon_light: PointLight2D
var dust: CPUParticles2D
var puddles
var pots: Array = []          # [{pot, plant, slot}]
var slots: Array = []
var herbs_node: Node2D
var herbs: Array = []
var basket: Basket
var can: WateringCan
var shears: Shears
var brush: Brush
var packets: Array = []
var water: CPUParticles2D
var splash: CPUParticles2D
var sparkle: CPUParticles2D
var soil_fx: CPUParticles2D
var stream
var night: CanvasModulate
var ui: CanvasLayer
var moon
var settings_btn
var settings_card
var hold_ring: HoldRing
var skep: Sprite2D
var bees: Bees
var _honey_day := -100      # when a comb was last taken
var cellar: Cellar
var in_cellar := false          # down the ladder
var fade: ColorRect            # black, for going up and down
var _amb_vol := {}             # where each ambient loop's volume has got to
var carried_lb: CarriedLadybird
var _slug_day := -1           # the day the slugs last came up
var _slug_eaten := 0          # leaves they had in the glasshouse last night
var _slug_said := -1
var woozy: Woozy
const TASTE_FROM := 0.5        # holding a loose herb still: the ring starts
const TASTE_AT := 1.6          # and here it's in your mouth
var font_hand: Font
var players := {}
var _owl_t := 40.0
var _drip_t := 4.0
var pour_player: AudioStreamPlayer
var _potion_pouring := false
var touches := {}
var sleeping := false
var day_t := 0.05
var pan_vel := 0.0
var _water_vol := -80.0
var _t := 0.0

func _ready() -> void:
	Genome.ensure_twins()
	randomize()
	font_hand = load("res://assets/fonts/caveat.ttf")
	_build()
	_build_audio()
	get_viewport().size_changed.connect(_layout)
	_layout()
	if not SaveGame.load_into(self):
		# a new beginning: a letter waiting on the mat
		shop.mail.append({"lines": ["To whoever has the house now:", "", "The glasshouse is yours, and all", "that grows in it. The herbal is on", "the counter; trust it less than", "your own nose. The village will", "come to the door. Be kind to", "them, and careful.", "", "                  - E. W."], "verdict": "letter"})
		shop._rebuild_mail()
	cat.setup(self)
	cat.place(cat.wanted_spot())
	_ladybirds_morning()
	_loaded = true

func _notification(what: int) -> void:
	if not _loaded:
		return
	if what == NOTIFICATION_APPLICATION_PAUSED or what == NOTIFICATION_WM_CLOSE_REQUEST or what == NOTIFICATION_APPLICATION_FOCUS_OUT:
		SaveGame.save(self)

## Seeds folded into a thank-you note.
func gift_seeds(species: String) -> void:
	var found := false
	for sp in packets:
		if sp.species_id == species and not sp.wild and not sp.dodgy and not found:
			sp.seeds += 3
			sp.press()
			found = true
	if not found and Genome.SPECIES.has(species):
		_add_packet(species, 3)
		_layout_packets()
	_play("seeds", -6.0)

## Bought from the pedlar's basket: into his packet if there is one already.
func buy_packet(id: String) -> void:
	for sp in packets:
		if sp.species_id == id and sp.dodgy and not sp.wild:
			sp.seeds += 3
			sp.press()
			return
	var np := _add_packet(id, 3)
	np.dodgy = true
	_layout_packets()

func _add_packet(id: String, seeds: int, wild := false) -> SeedPacket:
	var sp := SeedPacket.new()
	sp.species_id = id
	sp.seeds = seeds
	sp.wild = wild
	sp.font = font_hand
	sp.z_index = 3
	world.add_child(sp)
	packets.append(sp)
	return sp

func _layout_packets() -> void:
	var gap := minf(122.0, 600.0 / maxf(1.0, packets.size() - 1))
	for i in packets.size():
		var p: SeedPacket = packets[i]
		p.position = Vector2(100.0 + i * gap, bench_y + 2.0)
		p.lean = [-0.08, 0.05, -0.03, 0.06, -0.05][i % 5]
		p.set_meta("rest", p.position)

## Seeds from a ripe pod go into a plain paper of their own: the same kind
## tops up its paper; a cross is something new.
## Every plant you can touch: the potted ones and the wild ones in the lane.
func _plants() -> Array:
	var out := []
	for e in pots:
		out.append(e.plant)
	out.append_array(lane.plants())
	out.append_array(river.plants())
	out.append_array(cellar.plants())
	return out

func _harvest_seeds(cross: Dictionary, wild := false) -> void:
	var a: String = cross.get("a", "")
	var b: String = cross.get("b", "")
	if a == "" or b == "":
		return
	var id := a
	if a != b:
		# the same cross made twice gives the same kind of seed
		for k in Genome.SPECIES:
			var gg: Dictionary = Genome.SPECIES[k]
			if gg.has("parents") and ((gg.parents[0] == a and gg.parents[1] == b) or (gg.parents[0] == b and gg.parents[1] == a)):
				id = k
		if id == a:
			id = Genome.make_hybrid(a, b)
	# whatever you gather yourself goes in plain paper: it is only what you say it is
	var as_wild := true
	for sp in packets:
		if sp.species_id == id and sp.wild == as_wild:
			sp.seeds += 3
			sp.press()
			_play("seeds", -4.0)
			return
	_add_packet(id, 3, as_wild)
	_layout_packets()
	_play("seeds", -2.0)
	_play("chime", -10.0, 1.3)

func _restore_herb(sv: Dictionary) -> Herb:
	var h := Herb.new()
	herbs_node.add_child(h)
	h.restore(sv)
	h.surface = _surface_y
	h.landed.connect(func(_h, s): _play("rustle%d" % (randi() % 3 + 1), lerpf(-24.0, -10.0, clampf(s / 900.0, 0, 1)), 1.4))
	herbs.append(h)
	return h

# ================================================================== building
func _dot(radius: int, col := Color.WHITE) -> Texture2D:
	var gt := GradientTexture2D.new()
	gt.width = radius * 2
	gt.height = radius * 2
	gt.fill = GradientTexture2D.FILL_RADIAL
	gt.fill_from = Vector2(0.5, 0.5)
	gt.fill_to = Vector2(1.0, 0.5)
	var gr := Gradient.new()
	gr.set_color(0, col)
	gr.set_color(1, Color(col, 0.0))
	gt.gradient = gr
	return gt

func _fade_ramp() -> Gradient:
	var ramp := Gradient.new()
	ramp.set_color(0, Color(1, 1, 1, 0))
	ramp.add_point(0.25, Color(1, 1, 1, 1))
	ramp.add_point(0.7, Color(1, 1, 1, 1))
	ramp.set_color(ramp.get_point_count() - 1, Color(1, 1, 1, 0))
	return ramp

func _particles(amount: int, life: float, tex: Texture2D) -> CPUParticles2D:
	var p := CPUParticles2D.new()
	p.amount = amount
	p.lifetime = life
	p.texture = tex
	p.emitting = false
	return p

func _build() -> void:
	night = CanvasModulate.new()
	add_child(night)
	world = Node2D.new()
	add_child(world)

	bg = Sprite2D.new()
	bg.texture = load(GLASS_BG[season])
	bg.centered = false
	bg.z_index = -10
	world.add_child(bg)

	var add_mat := CanvasItemMaterial.new()
	add_mat.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	shaft = Polygon2D.new()
	shaft.material = add_mat
	shaft.z_index = -5
	var gt := GradientTexture2D.new()
	gt.width = 256
	gt.height = 256
	gt.fill_from = Vector2(0.5, 0.0)
	gt.fill_to = Vector2(0.5, 1.0)
	var gr := Gradient.new()
	gr.set_color(0, Color(1.0, 0.9, 0.65, 0.32))
	gr.set_color(1, Color(1.0, 0.9, 0.65, 0.06))
	gt.gradient = gr
	shaft.texture = gt
	world.add_child(shaft)
	moon_shaft = Polygon2D.new()
	moon_shaft.material = add_mat
	moon_shaft.z_index = -5
	moon_shaft.texture = gt
	moon_shaft.color = Color(0.55, 0.65, 1.0)
	moon_shaft.modulate.a = 0.0
	world.add_child(moon_shaft)
	# moonlight that still shows through the night's darkness: a light, stretched into a shaft
	moon_light = PointLight2D.new()
	var mg := GradientTexture2D.new()
	mg.width = 256
	mg.height = 256
	mg.fill = GradientTexture2D.FILL_RADIAL
	mg.fill_from = Vector2(0.5, 0.5)
	mg.fill_to = Vector2(1.0, 0.5)
	var mgr := Gradient.new()
	mgr.set_color(0, Color(1, 1, 1, 0.9))
	mgr.add_point(0.5, Color(1, 1, 1, 0.45))
	mgr.set_color(mgr.get_point_count() - 1, Color(1, 1, 1, 0.0))
	mg.gradient = mgr
	moon_light.texture = mg
	Bottle.light_tex = mg
	# the candle on the mantel: by night it is what you see the room by
	candle_light = PointLight2D.new()
	candle_light.texture = mg
	candle_light.color = Color(1.0, 0.72, 0.42)
	candle_light.energy = 0.0
	candle_light.blend_mode = Light2D.BLEND_MODE_ADD
	candle_light.scale = Vector2(4.2, 3.6)
	world.add_child(candle_light)
	moon_light.color = Color(0.62, 0.72, 1.0)
	moon_light.energy = 0.0
	moon_light.blend_mode = Light2D.BLEND_MODE_ADD
	moon_light.rotation = 0.5
	moon_light.scale = Vector2(1.6, 4.6)
	world.add_child(moon_light)

	dust = _particles(50, 9.0, _dot(8))
	dust.preprocess = 9.0
	dust.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	dust.spread = 180.0
	dust.initial_velocity_min = 4.0
	dust.initial_velocity_max = 12.0
	dust.gravity = Vector2(2, -3)
	dust.scale_amount_min = 0.25
	dust.scale_amount_max = 0.6
	dust.color = Color(1.0, 0.95, 0.8, 0.55)
	dust.color_ramp = _fade_ramp()
	dust.material = add_mat
	dust.z_index = -4
	dust.emitting = true
	world.add_child(dust)

	puddles = Props.Puddles.new()
	puddles.z_index = -1
	world.add_child(puddles)

	var ids := ["lace", "lace2", "sage", "sage2", "bell", "bell2"]
	ids.shuffle()
	for i in ids.size():
		var pot := Pot.new()
		pot.scale = Vector2.ONE * POT_SCALE
		pot.moisture = randf_range(0.45, 0.9)
		world.add_child(pot)
		var plant := Plant.new()
		plant.scale = Vector2.ONE * POT_SCALE
		plant.z_index = 1
		plant.set_species(ids[i], randf_range(0.95, 1.35), randi() % 100000 + 1)
		world.add_child(plant)
		plant.rustled.connect(_on_rustle)
		plant.perked.connect(_on_perked.bind(plant))
		plant.dosed.connect(_on_dosed.bind(plant))
		plant.aphid_off.connect(_on_aphid_off)
		plant.ladybird_left.connect(_on_ladybird_left)
		pot.dripped.connect(_on_drip)
		pots.append({"pot": pot, "plant": plant, "slot": i})

	herbs_node = Node2D.new()
	herbs_node.z_index = 4
	world.add_child(herbs_node)

	basket = Basket.new()
	basket.z_index = 3
	world.add_child(basket)

	for id in ["lace", "sage", "bell", "lion"]:
		_add_packet(id, 3)

	stream = Props.Stream.new()
	stream.z_index = 6
	world.add_child(stream)

	water = _particles(90, 0.9, _dot(10, Color(0.85, 0.94, 1.0)))
	water.spread = 9.0
	water.initial_velocity_min = WATER_SPEED * 0.92
	water.initial_velocity_max = WATER_SPEED * 1.06
	water.gravity = Vector2(0, GRAVITY)
	water.scale_amount_min = 0.3
	water.scale_amount_max = 0.6
	water.color = Color(0.78, 0.9, 1.0, 0.85)
	water.z_index = 6
	world.add_child(water)

	splash = _particles(40, 0.45, _dot(8, Color(0.85, 0.94, 1.0)))
	splash.direction = Vector2(0, -1)
	splash.spread = 70.0
	splash.initial_velocity_min = 60.0
	splash.initial_velocity_max = 170.0
	splash.gravity = Vector2(0, 900)
	splash.scale_amount_min = 0.2
	splash.scale_amount_max = 0.45
	splash.color = Color(0.85, 0.94, 1.0, 0.8)
	splash.z_index = 6
	world.add_child(splash)

	sparkle = _particles(60, 1.6, _dot(10, Color(1.0, 0.97, 0.75)))
	sparkle.one_shot = true
	sparkle.explosiveness = 0.75
	sparkle.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	sparkle.direction = Vector2(0, -1)
	sparkle.spread = 40.0
	sparkle.initial_velocity_min = 40.0
	sparkle.initial_velocity_max = 120.0
	sparkle.gravity = Vector2(0, -30)
	sparkle.scale_amount_min = 0.25
	sparkle.scale_amount_max = 0.8
	sparkle.color_ramp = _fade_ramp()
	sparkle.material = add_mat
	sparkle.z_index = 8
	world.add_child(sparkle)

	soil_fx = _particles(36, 0.8, _dot(6, Color(0.36, 0.24, 0.14)))
	soil_fx.one_shot = true
	soil_fx.explosiveness = 0.9
	soil_fx.direction = Vector2(0, -1)
	soil_fx.spread = 70.0
	soil_fx.initial_velocity_min = 90.0
	soil_fx.initial_velocity_max = 260.0
	soil_fx.gravity = Vector2(0, 1000)
	soil_fx.scale_amount_min = 0.3
	soil_fx.scale_amount_max = 0.8
	soil_fx.z_index = 6
	world.add_child(soil_fx)

	can = WateringCan.new()
	can.z_index = 7
	can.scale = Vector2.ONE * 0.66
	world.add_child(can)
	can.picked_up.connect(func(): _play("clunk", -16.0, 1.25); _buzz(12))
	can.set_down.connect(func(): _play("clunk", -6.0); _buzz(28))
	can.pour_started.connect(func(): _buzz(18))

	shears = Shears.new()
	shears.z_index = 7
	shears.scale = Vector2.ONE * 0.8
	world.add_child(shears)
	shears.snipped.connect(_on_snip)
	shears.picked_up.connect(func(): _play("snip", -18.0, 1.4))
	shears.set_down.connect(func(): _play("clunk", -14.0, 1.6))
	can.surface = _tool_surface_y
	shears.surface = _tool_surface_y

	brush = Brush.new()
	brush.z_index = 7
	brush.scale = Vector2.ONE * 0.9
	world.add_child(brush)
	brush.surface = _tool_surface_y
	brush.picked_up.connect(func(): _play("rustle1", -18.0, 1.8))
	brush.dusted.connect(func(gp):
		sparkle.global_position = gp
		sparkle.emission_rect_extents = Vector2(20, 20)
		sparkle.color = Color(1.0, 0.88, 0.4)
		sparkle.restart()
		sparkle.emitting = true
		_play("rustle2", -14.0, 2.0)
		_buzz(12))

	hearth = Hearth.new()
	world.add_child(hearth)
	hearth.build(self, 2800.0, 1.0)
	shop = Shop.new()
	world.add_child(shop)
	shop.build(self, 5600.0, 1.0)
	lane = Lane.new()
	world.add_child(lane)
	lane.build(self, 8000.0, 1.0)
	river = River.new()
	world.add_child(river)
	river.build(self, 11000.0, 1.0)
	cellar = Cellar.new()
	world.add_child(cellar)
	cellar.build(self, 16000.0, 1.0)
	cat = Cat.new()
	cat.z_index = 1
	world.add_child(cat)
	stove = Stove.new()
	stove.g = self
	stove.z_index = 1
	world.add_child(stove)
	loupe = Loupe.new()
	loupe.z_index = 2
	world.add_child(loupe)
	loupe.setup(self)
	butterflies = Butterflies.new()
	butterflies.z_index = 6
	world.add_child(butterflies)
	butterflies.setup(self)
	birds = Birds.new()
	birds.z_index = 2
	world.add_child(birds)
	birds.setup(self)
	skep = Sprite2D.new()
	skep.texture = load("res://assets/art/skep.png")
	skep.offset = Vector2(-skep.texture.get_width() * 0.5, -skep.texture.get_height())
	skep.centered = false
	skep.z_index = -1
	world.add_child(skep)
	bees = Bees.new()
	bees.z_index = 2
	world.add_child(bees)
	bees.setup(self)
	burn_fx = _particles(40, 0.9, _dot(10))
	burn_fx.one_shot = true
	burn_fx.explosiveness = 0.85
	burn_fx.direction = Vector2(0, -1)
	burn_fx.spread = 25.0
	burn_fx.initial_velocity_min = 120.0
	burn_fx.initial_velocity_max = 320.0
	burn_fx.gravity = Vector2(0, -200)
	burn_fx.z_index = 4
	var bm := CanvasItemMaterial.new()
	bm.blend_mode = CanvasItemMaterial.BLEND_MODE_ADD
	burn_fx.material = bm
	burn_fx.emitting = false
	world.add_child(burn_fx)
	weather = Weather.new()
	world.add_child(weather)
	weather.build(self)
	pail = Pail.new()
	pail.z_index = 2
	pail.surface = _floor_y
	world.add_child(pail)

	potion_stream = Props.Stream.new()
	potion_stream.z_index = 6
	world.add_child(potion_stream)

	var fx_layer := CanvasLayer.new()
	fx_layer.layer = 1
	add_child(fx_layer)
	woozy = Woozy.new()
	woozy.position = Vector2.ZERO
	woozy.size = vs
	fx_layer.add_child(woozy)
	senses = Senses.new()
	senses.font = font_hand
	fx_layer.add_child(senses)
	ui = CanvasLayer.new()
	ui.layer = 2
	add_child(ui)
	moon = Props.MoonButton.new()
	ui.add_child(moon)
	settings_btn = Props.SettingsButton.new()
	ui.add_child(settings_btn)
	settings_card = Props.SettingsCard.new()
	settings_card.font = font_hand
	settings_card.visible = false
	settings_card.z_index = 20
	ui.add_child(settings_card)
	nav = Props.RoomNav.new()
	ui.add_child(nav)
	hold_ring = HoldRing.new()
	ui.add_child(hold_ring)
	fade = ColorRect.new()
	fade.color = Color(0.02, 0.015, 0.01, 0.0)
	fade.mouse_filter = Control.MOUSE_FILTER_IGNORE
	fade.visible = false
	ui.add_child(fade)
	carried_lb = CarriedLadybird.new()
	carried_lb.visible = false
	ui.add_child(carried_lb)
	paper = Paper.new()
	paper.font = font_hand
	ui.add_child(paper)
	paper.closed.connect(func(): _play("page", -10.0, 0.9))

	gnote = Props.WallNote.new()
	gnote.font = font_hand
	gnote.w = 300.0
	gnote.h = 262.0
	gnote.size = 25
	gnote.lines = ["Hold a leaf to pick it.", "Shears snip; pull to uproot.", "Dry them on the pole.", "Brush pollen flower to flower.", "Tap a loose leaf to smell it;", "hold it still to taste it.", "The moon ends the day."]
	gnote.rotation = -0.025
	gnote.z_index = -5
	world.add_child(gnote)

	rack = Rack.new()
	rack.z_index = 3
	world.add_child(rack)
	rack.hung.connect(func(_h): _play("rustle1", -8.0, 0.8); _buzz(15))

func _build_audio() -> void:
	Settings.load_settings()
	Settings.ensure_buses()
	# music on its own bus; every other sound, made now or later, on the other
	get_tree().node_added.connect(_on_node_added)
	for n in ["purr", "chime", "clunk", "drip", "splash", "rustle1", "rustle2", "rustle3", "seeds", "pop", "night", "morning", "snip", "snap", "thunk", "pull", "wicker",
			"crackle1", "crackle2", "crackle3", "plop", "whoosh", "creak", "knock", "cork", "uncork", "clink", "hiss", "logdrop", "wake", "sleep",
			"crunch", "page", "chop", "knock_door", "coins", "sip", "fizz", "owl"]:
		var p := AudioStreamPlayer.new()
		p.stream = load("res://assets/audio/%s.ogg" % n)
		p.max_polyphony = 4
		add_child(p)
		players[n] = p
	var amb := AudioStreamPlayer.new()
	var s: AudioStreamOggVorbis = load("res://assets/audio/ambience.ogg")
	s.loop = true
	amb.stream = s
	amb.volume_db = -8.0
	add_child(amb)
	amb.play()
	players["amb"] = amb
	# the night has its own sounds: crickets in the warm months, wind in winter
	for n2 in ["night_summer", "night_winter", "brook_loop"]:
		var np := AudioStreamPlayer.new()
		var ns: AudioStreamOggVorbis = load("res://assets/audio/%s.ogg" % n2)
		ns.loop = true
		np.stream = ns
		np.volume_db = -80.0
		add_child(np)
		np.play()
		players[n2] = np
	pour_player = AudioStreamPlayer.new()
	var ps: AudioStreamOggVorbis = load("res://assets/audio/pour_loop.ogg")
	ps.loop = true
	pour_player.stream = ps
	pour_player.volume_db = -80.0
	add_child(pour_player)
	pour_player.play()
	var scr := AudioStreamPlayer.new()
	var ss: AudioStreamOggVorbis = load("res://assets/audio/scratch_loop.ogg")
	ss.loop = true
	scr.stream = ss
	scr.volume_db = -80.0
	add_child(scr)
	scr.play()
	players["scratch_loop"] = scr
	for n in ["music_pad", "music_harp", "music_flute", "music_bells"]:
		var mp := AudioStreamPlayer.new()
		var ms: AudioStreamOggVorbis = load("res://assets/audio/%s.ogg" % n)
		ms.loop = true
		mp.stream = ms
		mp.volume_db = -80.0
		add_child(mp)
		players[n] = mp
	for n in get_tree().root.find_children("*", "AudioStreamPlayer", true, false):
		_set_bus.call_deferred(n)
	Settings.apply()
	for n in ["music_pad", "music_harp", "music_flute", "music_bells"]:
		players[n].play()

func _play(n: String, db := 0.0, pitch := 1.0) -> void:
	var p: AudioStreamPlayer = players[n]
	if absf(p.volume_db - db) > 0.1:
		p.volume_db = db
	p.pitch_scale = pitch * randf_range(0.95, 1.05)
	p.play()

func _on_node_added(n: Node) -> void:
	if n is AudioStreamPlayer or n is AudioStreamPlayer2D:
		_set_bus.call_deferred(n)

func _set_bus(n: Node) -> void:
	if not is_instance_valid(n):
		return
	var music: bool = String(n.name).begins_with("music") or (n.stream != null and String(n.stream.resource_path).get_file().begins_with("music"))
	n.bus = "Music" if music else "Sfx"

func _buzz(ms: int) -> void:
	if OS.has_feature("mobile") and Settings.buzz:
		Input.vibrate_handheld(ms, 0.4)

# ================================================================== layout
func _layout() -> void:
	vs = get_viewport_rect().size
	var tex := bg.texture.get_size()
	bg_scale = vs.y / tex.y
	bg.scale = Vector2.ONE * bg_scale
	garden_w = tex.x * bg_scale
	hearth.layout(garden_w, vs.y / Hearth.REF_H)
	shop.layout(garden_w + hearth.width(), vs.y / Shop.REF_H)
	lane.layout(garden_w + hearth.width() + shop.width(), vs.y / Lane.REF_H)
	river.layout(lane.ox + lane.width(), vs.y / Lane.REF_H)
	world_w = river.ox + river.width()
	skep.position = lane.at(Bees.SKEP_AT)
	skep.scale = Vector2.ONE * lane.s
	cellar.layout(world_w + 800.0, vs.y / Cellar.REF_H_C)
	fade.size = vs
	if cat.g != null and cat.spot != "":
		cat.place(cat.spot)
	stove.position = Vector2(garden_w - 330.0, vs.y - 26.0)
	loupe.rest_pos = Vector2(170.0, 470.0) * bg_scale / 0.893
	if not loupe.held:
		loupe.position = loupe.rest_pos
	stove.scale = Vector2.ONE * Stove.SCALE * bg_scale / 0.893
	pail.home = hearth.at(Vector2(560, Hearth.FLOOR_Y - 10))
	pail.scale = Vector2.ONE * hearth.s * 0.5
	if not pail.has_meta("placed"):
		pail.position = pail.home
		pail.set_meta("placed", true)
	bench_y = vs.y * BENCH_V
	slots.clear()
	var x0 := 790.0
	var x1 := garden_w - 1060.0
	for i in pots.size():
		slots.append(lerpf(x0, x1, float(i) / (pots.size() - 1)))
	for e in pots:
		_place_pot(e, slots[e.slot])
	if not basket.has_meta("placed"):
		basket.position = Vector2(garden_w - 830.0, bench_y)
		basket.set_meta("placed", true)
	basket.floor_y = bench_y
	if not can.has_meta("placed"):
		can.rest_pos = Vector2(garden_w - 540.0, bench_y - 393.0 * 0.5 * can.scale.y + 6.0)
		can.position = can.rest_pos
		can.set_meta("placed", true)
	if not shears.has_meta("placed"):
		shears.rest_pos = Vector2(garden_w - 170.0, bench_y - 30.0)
		shears.position = shears.rest_pos
		shears.set_meta("placed", true)
	_layout_packets()
	brush.rest_pos = Vector2(250.0, bench_y + 8.0)
	if not brush.held and not brush.has_meta("placed"):
		brush.position = brush.rest_pos
		brush.set_meta("placed", true)
	puddles.bench_y = bench_y
	rack.position = Vector2(300.0, vs.y * 0.145)
	gnote.position = Vector2(garden_w - 330.0, vs.y * 0.3)
	dust.emission_rect_extents = Vector2(400, vs.y * 0.3)
	moon.position = Vector2(vs.x - 110, 40)
	settings_btn.position = Vector2(vs.x - 190, 48)
	nav.position = Vector2(vs.x * 0.5, 54)
	_clamp_world()

func _place_pot(e: Dictionary, x: float) -> void:
	var pot: Pot = e.pot
	pot.position = Vector2(x, bench_y - Pot.BODY_H * POT_SCALE)
	e.plant.position = pot.position + Vector2(0, Pot.SOIL_Y * POT_SCALE)

func _clamp_world() -> void:
	if in_cellar:
		world.position.x = clampf(world.position.x, minf(-cellar.ox, vs.x - cellar.ox - cellar.width()), -cellar.ox)
		return
	world.position.x = clampf(world.position.x, minf(0.0, vs.x - world_w), 0.0)

func wpos(p: Vector2) -> Vector2:
	return world.get_global_transform().affine_inverse() * p

func _tool_surface_y(x: float) -> float:
	if x < garden_w:
		return bench_y
	if x >= world_w:
		return cellar.surface_y(x)
	if x >= river.ox:
		return river.surface_y(x)
	if x >= lane.ox:
		return lane.surface_y(x)
	if x >= shop.ox:
		return shop.surface_y(x)
	return hearth.surface_y(x)

## Where something set down on the floor rests: the bench in the
## glasshouse, the flagstones indoors, the verge outside.
func _floor_y(x: float) -> float:
	if x < garden_w:
		return vs.y - 30.0
	if x >= world_w:
		return cellar.surface_y(x)
	if x >= river.ox:
		return river.surface_y(x)
	if x >= lane.ox:
		return lane.surface_y(x)
	if x >= shop.ox:
		return Shop.FLOOR_Y * shop.s
	return Hearth.FLOOR_Y * hearth.s - 10.0

## Where a loose thing comes to rest at world x.
func _surface_y(x: float) -> float:
	if x < garden_w:
		return bench_y + 14.0
	if x >= world_w:
		return cellar.surface_y(x)
	if x >= river.ox:
		return river.surface_y(x)
	if x >= lane.ox:
		return lane.surface_y(x)
	if x >= shop.ox:
		return shop.surface_y(x)
	return hearth.surface_y(x)

# ================================================================== input
func _unhandled_input(event: InputEvent) -> void:
	if settings_card.visible:
		# the settings card takes every touch until it is closed; fingers
		# already holding something still let go
		if event is InputEventScreenTouch and not event.pressed and touches.has(event.index):
			_up(event.index, event.position)
		elif event is InputEventScreenTouch and event.pressed:
			settings_card.tap(event.position)
			_play("page", -18.0, 1.3)
		return
	if paper.is_open():
		# a finger that was already holding something when the paper opened
		# still lets go of it
		if event is InputEventScreenTouch and not event.pressed and touches.has(event.index):
			_up(event.index, event.position)
		paper.handle(event)
		return
	if event is InputEventScreenTouch:
		if event.pressed:
			_down(event.index, event.position)
		else:
			if event.canceled and touches.has(event.index):
				touches[event.index]["canceled"] = true
			_up(event.index, event.position)
	elif event is InputEventScreenDrag:
		_move(event.index, event.position)

func _down(i: int, p: Vector2) -> void:
	var wp := wpos(p)
	var t := {"pos": p, "prev": p, "start": p, "vel": Vector2.ZERO, "role": "pan", "time": 0.0}
	touches[i] = t
	pan_vel = 0.0
	if sleeping:
		t.role = "none"
		return
	if moon.hit(p):
		t.role = "moon"
		return
	if settings_btn.hit(p):
		t.role = "none"
		settings_card.open(vs)
		_play("page", -14.0)
		return
	var room: int = nav.hit(p)
	if room >= 0:
		t.role = "none"
		_go_room(room)
		return
	if not can.held and can.hit(world.to_global(wp)):
		t.role = "can"
		can.grab(world.to_global(wp), i)
		return
	if not shears.held and shears.hit(world.to_global(wp)):
		t.role = "shears"
		shears.grab(world.to_global(wp))
		return
	if not brush.held and brush.hit(world.to_global(wp)):
		t.role = "brush_tool"
		brush.grab(world.to_global(wp))
		return
	if shop.read_mail(world.to_global(wp)):
		t.role = "none"
		_play("page", -6.0)
		return
	if shop.read_order(world.to_global(wp)):
		t.role = "none"
		return
	if shop.buy_hit(world.to_global(wp)):
		# bought on letting go, so a swipe that starts on the shelf buys nothing
		t.role = "buy"
		t.buy_at = world.to_global(wp)
		return
	if shop.herbal_hit(world.to_global(wp)):
		t.role = "herbal"
		return
	if not pail.held and pail.body_hit(world.to_global(wp)):
		t.role = "pail"
		pail.held = true
		pail.resting = false
		pail.z_index = 6
		_pail_grab = pail.position - wp
		_play("knock", -14.0, 0.8)
		return
	if hearth.board.hit(world.to_global(wp)):
		t.role = "board"
		t.start_gp = world.to_global(wp)
		return
	for k in range(herbs.size() - 1, -1, -1):
		var h: Herb = herbs[k]
		if not h.held and h.hit(world.to_global(wp)):
			t.role = "herb"
			t.herb = h
			t.loose = true
			if h.hung:
				rack.unhang(h)
			elif h.in_basket:
				basket.release(h)
			h.lift()
			_play("rustle%d" % (randi() % 3 + 1), -14.0, 1.3)
			return
	if not loupe.held and loupe.hit(world.to_global(wp)):
		t.role = "loupe"
		loupe.grab(world.to_global(wp))
		_play("clink", -16.0, 1.6)
		return
	if hearth.claim(t, wp):
		return
	if basket.hit(world.to_global(wp)):
		t.role = "basket"
		_basket_grab = basket.position - wp
		basket.z_index = 6
		_play("wicker", -12.0, 1.2)
		return
	for k in range(packets.size() - 1, -1, -1):
		var sp: SeedPacket = packets[k]
		if sp.hit(world.to_global(wp)):
			t.role = "packet"
			t.packet = sp
			sp.z_index = 9
			return
	# plants: a held finger picks a leaf or flower, pulling up at the base uproots
	var gp := world.to_global(wp)
	if _skep_hit(gp):
		t.role = "skep"
		return
	if in_cellar and cellar.ladder_hit(gp):
		t.role = "ladder"
		return
	if _take_ladybird(gp):
		t.role = "ladybird"
		carried_lb.position = p
		carried_lb.visible = true
		return
	if _pick_slug(gp):
		t.role = "none"
		return
	var best_plant: Plant = null
	var best_part := {}
	var best_kind := ""
	var best_d := 1e9
	var brush_plant: Plant = null
	var base_plant: Plant = null
	for pl in _plants():
		var plant: Plant = pl
		if not plant.alive:
			continue
		if plant.near_base(gp):
			base_plant = plant
		if not plant.bounds().has_point(plant.to_local(gp)):
			continue
		if brush_plant == null or absf(plant.global_position.x - gp.x) < absf(brush_plant.global_position.x - gp.x):
			brush_plant = plant
		var fl := plant.find_flower(gp)
		if not fl.is_empty():
			var df: float = plant.to_global(fl.pos).distance_to(gp)
			if df < best_d:
				best_d = df
				best_plant = plant
				best_part = fl
				best_kind = "flower"
		var lf := plant.find_leaf(gp)
		if not lf.is_empty():
			var dl: float = plant.to_global(lf.pos + Vector2(sin(lf.ang), -cos(lf.ang)) * lf.s * 0.5).distance_to(gp)
			if dl < best_d:
				best_d = dl
				best_plant = plant
				best_part = lf
				best_kind = "leaf"
	if base_plant != null:
		t.role = "touch_plant"
		t.plant = base_plant
		t.flower = {}
		t.leaf = {}
		t.base = true
		return
	if best_plant == null and cat.hit(world.to_global(wp)):
		t.role = "cat"
		return
	if best_plant != null or brush_plant != null:
		t.role = "touch_plant"
		t.plant = best_plant if best_plant != null else brush_plant
		t.flower = best_part if best_kind == "flower" else {}
		t.leaf = best_part if best_kind == "leaf" else {}
		t.base = false
		return
	for e in pots:
		var pot: Pot = e.pot
		if pot.body_hit(world.to_global(wp)):
			t.role = "pot"
			t.entry = e
			t.grab_dx = pot.position.x - wp.x
			pot.z_index = 5
			e.plant.z_index = 6
			_play("thunk", -16.0, 1.3)
			return

func _move(i: int, p: Vector2) -> void:
	if not touches.has(i):
		return
	var t: Dictionary = touches[i]
	var d: Vector2 = p - t.pos
	t.pos = p
	var wp := wpos(p)
	if t.role in ["cat", "buy", "trapdoor", "ladder", "skep", "almanac"] and (p - t.start).length() > SLOP:
		# not a stroke or a purchase after all: a swipe across the room
		t.role = "pan"
	match t.role:
		"pan":
			if not _zoom_active:
				_glide = NAN
				world.position.x += d.x
				_clamp_world()
		"can":
			can.drag(world.to_global(wp))
		"loupe":
			loupe.drag(world.to_global(wp))
		"shears":
			shears.drag(world.to_global(wp))
		"brush_tool":
			brush.drag(world.to_global(wp))
		"herb":
			var h: Herb = t.herb
			h.global_position = world.to_global(wp) + Vector2(0, -20)
		"ladybird":
			carried_lb.position = p
		"pail":
			pail.position = wp + _pail_grab
			pail.rotation = lerp_angle(pail.rotation, clampf((p - t.prev).x * 0.01, -0.2, 0.2), 0.3)
		"packet":
			var sp: SeedPacket = t.packet
			sp.position = wp + Vector2(0, 60)
		"pot":
			var e: Dictionary = t.entry
			var x: float = clampf(wp.x + t.grab_dx, 120.0, world_w - 120.0)
			_place_pot(e, x)
			e.pot.position.y -= 18.0
			e.plant.position.y -= 18.0
		"ladle", "bottle", "wood", "bellows", "cauldron", "crock", "crock_taste", "store", "alembic_lamp", "jar_taste", "pestle", "mortar", "notebook", "glass", "instrument", "trapdoor", "skimmer", "steep_jar", "almanac":
			hearth.move(t, wp)
		"board":
			if (p - t.start).length() > SLOP:
				var bi: Herb = hearth.board.item
				if bi and bi.hit(t.start_gp):
					hearth.board.release_item()
					bi.lift()
					t.role = "herb"
					t.herb = bi
					bi.global_position = world.to_global(wp) + Vector2(0, -20)
				else:
					t.role = "none"
		"basket":
			var np := wp + _basket_grab
			var dd := np - basket.position
			basket.position = np
			for h in basket.items:
				h.position += dd
		"touch_plant":
			var moved: float = (p - t.start).length()
			var up: float = t.start.y - p.y
			if t.base:
				var plant: Plant = t.plant
				if up > absf(p.x - t.start.x) * 0.8:
					plant.pull = clampf(up / 130.0, 0.0, 1.0)
					if up > 130.0:
						plant.pull = 0.0
						_uproot(plant)
						t.role = "brush"
				elif moved > SLOP:
					plant.pull = 0.0
					t.role = "brush"
			elif moved > SLOP:
				t.role = "brush"

func _up(i: int, p: Vector2) -> void:
	if not touches.has(i):
		return
	var t: Dictionary = touches[i]
	var wp := wpos(p)
	if t.has("plant") and t.plant != null:
		t.plant.pull = 0.0
	match t.role:
		"pan":
			pan_vel = t.vel.x
		"cat":
			if (p - t.start).length() < SLOP * 2.0:
				cat.pet()
		"loupe":
			loupe.release()
			_play("clink", -18.0, 1.3)
		"buy":
			if not t.get("canceled", false):
				shop.buy(t.buy_at)
		"can":
			can.release()
		"shears":
			shears.release()
		"brush_tool":
			brush.release()
		"ladybird":
			carried_lb.visible = false
			_set_ladybird_down(world.to_global(wp))
		"ladder":
			if (p - t.start).length() < SLOP * 2.0 and not t.get("canceled", false):
				go_up()
		"skep":
			if (p - t.start).length() < SLOP * 2.0 and not t.get("canceled", false):
				_take_honey()
		"herb":
			var h: Herb = t.herb
			if t.get("loose", false) and t.time < 0.3 and (p - t.start).length() < SLOP:
				senses.sniff(h)
				_play("rustle1", -16.0, 1.5)
			h.drop(t.vel / world.global_scale.x)
			if shop.give_specimen(h):
				pass
			elif shop.give_herb(h):
				pass
			elif in_cellar and h.kind == "plant" and Genome.SPECIES.get(h.species_id, {}).get("fungus", false) and cellar.tray_at(h.global_position) >= 0 \
					and h.freshness >= 0.3 and h.prep.get("dried", 0.0) <= 0.0 and h.prep.get("chop", 0.0) <= 0.0 and h.prep.get("ground", 0.0) <= 0.0:
				var ti := cellar.tray_at(h.global_position)
				cellar.bury(ti, h.species_id)
				herbs.erase(h)
				h.queue_free()
				_play("rustle2", -6.0, 0.7)
				_buzz(20)
				senses.say(["Buried in the straw, foot and all."], 3.5)
			elif not in_cellar and hearth.jar_catching(h.global_position) != null:
				var jar: SteepJar = hearth.jar_catching(h.global_position)
				if jar.add_herb(h):
					herbs.erase(h)
					h.queue_free()
					_play("plop", -12.0, 1.2)
					_buzz(12)
				elif jar.corked:
					senses.say(["It's corked."], 2.5)
				else:
					senses.say(["No room for more in that one."], 2.5)
			elif basket.catches(h.global_position):
				basket.accept(h)
				_play("wicker", -6.0)
				_buzz(15)
			elif pail.catches(h.global_position) and not pail.held:
				herbs.erase(h)
				pail.add_herb(h)
				h.queue_free()
				_play("plop", -14.0, 0.8)
				_buzz(12)
			elif h.kind in ["plant", "sprig"] and not (t.time < 0.3 and (p - t.start).length() < SLOP) and _try_transplant(h):
				pass
			elif hearth.mortar.catches(h.global_position) and not hearth.mortar.held:
				herbs.erase(h)
				hearth.mortar.add(h)
				_play("knock", -14.0, 0.8)
				_buzz(15)
			elif hearth.board.catches(h.global_position):
				if hearth.board.item and hearth.board.item != h:
					var old: Herb = hearth.board.release_item()
					old.lift()
					old.drop(Vector2(randf_range(-200, 200), -300))
				hearth.board.place(h)
				_play("rustle2", -10.0, 0.9)
			elif hearth.glass.catches(h.global_position) and not hearth.notebook.over_cover(h.global_position):
				if hearth.glass.herb == null:
					herbs.erase(h)
					hearth.glass.take(h)
			elif hearth.notebook.catches(h.global_position):
				herbs.erase(h)
				paper.press(h)
				h.queue_free()
				_play("page", -6.0)
				_buzz(25)
			elif rack.nearest_free(h.global_position) >= 0 and h.global_position.y < rack.global_position.y + 380.0:
				rack.hang(h, rack.nearest_free(h.global_position))
			elif hearth.in_flames(h.global_position) and not hearth.cauldron.in_opening(h.global_position):
				_burn_herb(h)
			elif hearth.cauldron.in_opening(h.global_position):
				_into_cauldron(h)
		"pail":
			pail.held = false
			pail.z_index = 2
			var under := _pot_under(pail.to_global(pail.open_center()))
			if not under.is_empty() and pail.mass > 0.02:
				_tip_pail(under)
			else:
				pail.vel = Vector2.ZERO
				var tw0 := create_tween()
				tw0.tween_property(pail, "rotation", 0.0, 0.2)
		"packet":
			var sp: SeedPacket = t.packet
			sp.z_index = 3
			if sp.wild and t.time < 0.35 and (p - t.start).length() < SLOP:
				paper.open_label(sp)
			else:
				_try_sow(sp, wp)
			var tw := create_tween().set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
			tw.tween_property(sp, "position", sp.get_meta("rest"), 0.4)
		"pot":
			_drop_pot(t.entry)
		"moon":
			if t.time < 0.8 and moon.hit(p) and not t.get("canceled", false):
				_sleep()
		"herbal":
			if (p - t.start).length() < SLOP:
				paper.open_herbal()
				_play("page", -8.0, 0.8)
		"ladle", "bottle", "wood", "bellows", "cauldron", "crock", "crock_taste", "store", "alembic_lamp", "jar_taste", "pestle", "mortar", "notebook", "glass", "instrument", "trapdoor", "skimmer", "steep_jar", "almanac":
			hearth.up(t, wp, t.vel / world.global_scale.x)
		"board":
			if (p - t.start).length() <= SLOP:
				hearth.board.chop(world.to_global(wp))
		"basket":
			basket.z_index = 3
			var y0 := basket.position.y
			var y1 := _surface_y(basket.position.x)
			var tw := create_tween().set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT)
			tw.tween_method(func(y: float):
				var dy := y - basket.position.y
				basket.position.y = y
				for h in basket.items:
					h.position.y += dy, y0, y1, 0.35)
			tw.tween_callback(func(): _play("wicker", -8.0, 0.9); _buzz(20))
	touches.erase(i)
	hold_ring.progress = 0.0

func _drop_pot(e: Dictionary) -> void:
	var x: float = e.pot.position.x
	var best := -1
	var bd := 1e9
	for s in slots.size():
		var used := false
		for o in pots:
			if o != e and o.slot == s:
				used = true
		if not used and absf(slots[s] - x) < bd:
			bd = absf(slots[s] - x)
			best = s
	if best >= 0:
		e.slot = best
	var target_x: float = slots[e.slot]
	var tw := create_tween().set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tw.tween_method(func(x2: float): _place_pot(e, x2), e.pot.position.x, target_x, 0.25)
	tw.tween_callback(func():
		e.pot.z_index = 0
		e.plant.z_index = 1
		_play("thunk", -8.0)
		_buzz(25))

# ================================================================== harvest
func _into_cauldron(h: Herb) -> void:
	herbs.erase(h)
	hearth.cauldron.drop_in(h)

## The pot whose soil is under a point, if any.
func _pot_under(gp: Vector2) -> Dictionary:
	for e in pots:
		var pot: Pot = e.pot
		if pot.soil_contains_x(gp.x) and gp.y < pot.soil_world_y() and gp.y > pot.soil_world_y() - 500.0:
			return e
	return {}

## Tip the pail out over a pot: compost (or scraps) on the soil.
func _tip_pail(e: Dictionary) -> void:
	var pot: Pot = e.pot
	var tw := create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	tw.tween_property(pail, "rotation", -1.3, 0.3)
	tw.tween_callback(func():
		pot.add_compost(pail.empty_out())
		soil_fx.global_position = Vector2(pot.global_position.x, pot.soil_world_y())
		soil_fx.restart()
		soil_fx.emitting = true
		_play("pull", -8.0, 0.8)
		_buzz(30))
	tw.tween_interval(0.25)
	tw.tween_property(pail, "rotation", 0.0, 0.35)
	tw.tween_callback(func(): pail.resting = false)

## How much good is in what was just picked: the hour, the moon, the rain, and
## whether the plant's flowers were lately pinched off (see Lore).
func _vitalise(h: Herb, plant: Plant) -> void:
	var pinched := day - int(plant.get_meta("pinched", -99)) <= 1
	var r := Lore.vitality(h.species_id, h.kind, day_t, moon.phase(), weather.rain, pinched)
	h.prep["vital"] = r.vital
	for e in pots:
		if e.plant == plant:
			var pot: Pot = e.pot
			if pot.compost > 0.05:
				h.prep["vital"] = r.vital * (1.0 + 0.15 * minf(pot.compost, 1.0))
				if pot.taint > 0.01:
					h.prep["taint"] = pot.taint * minf(pot.compost, 1.0)
	if r.bane_k != 1.0:
		h.prep["bane_k"] = r.bane_k
	if h.kind == "flower":
		plant.set_meta("pinched", day)

## A piece of a plant of this kind, as if picked from one: for things the
## village brings to the door to be named. kind: leaf, flower, sprig or plant.
func make_specimen(species: String, kind: String, gp: Vector2) -> Herb:
	if not Genome.SPECIES.has(species):
		return null
	var p := Plant.new()
	p.set_species(species, 1.3, randi() % 100000 + 1)
	p.wind = 0.0
	p._pose()
	var d := {}
	match kind:
		"leaf":
			if not p._leaves.is_empty():
				d = p.pick_leaf(p._leaves[randi() % p._leaves.size()])
		"flower":
			if not p._flowers.is_empty():
				d = p.pick_flower(p._flowers[randi() % p._flowers.size()])
		"sprig":
			# a stem with its leaves (and flowers, if it has them) from near the top
			var best: Dictionary = {}
			var best_score := -1
			for n in p.nodes:
				if n.depth < 1:
					continue
				var score := _sprig_score(n)
				if score > best_score:
					best_score = score
					best = n
			if not best.is_empty():
				d = p.cut_node(best)
		_:
			d = p.uproot()
	if d.is_empty():
		d = p.uproot()
	p.free()
	var h := _spawn_herb(d, POT_SCALE)
	h.global_position = gp
	h.vel = Vector2(randf_range(-40, 40), 0)
	return h

## A good sprig to show someone: one with a flower on it, and leaves.
func _sprig_score(n: Dictionary) -> int:
	var score := 0
	var stack := [n]
	while not stack.is_empty():
		var m: Dictionary = stack.pop_back()
		score += m.leaves.size()
		if not m.flower.is_empty():
			score += 100
		for k in m.kids:
			stack.append(k)
	return score

func _spawn_herb(d: Dictionary, sc := POT_SCALE) -> Herb:
	var h := Herb.new()
	herbs_node.add_child(h)
	h.setup(d, sc)
	h.surface = _surface_y
	h.landed.connect(func(_h, s): _play("rustle%d" % (randi() % 3 + 1), lerpf(-24.0, -10.0, clampf(s / 900.0, 0, 1)), 1.4))
	herbs.append(h)
	return h

func _pick(t: Dictionary) -> void:
	var plant: Plant = t.plant
	var d := {}
	if not t.flower.is_empty() and t.flower.ref.has("seed"):
		_harvest_seeds(plant.take_seeds(t.flower), plant.has_meta("wild"))
		t.role = "none"
		_buzz(25)
		return
	if not t.flower.is_empty():
		d = plant.pick_flower(t.flower)
	elif not t.leaf.is_empty():
		d = plant.pick_leaf(t.leaf)
	else:
		return
	var h := _spawn_herb(d, plant.scale.x)
	_vitalise(h, plant)
	h.lift()
	t.role = "herb"
	t.herb = h
	_play("snap", -4.0)
	_buzz(22)
	if not plant.has_meta("wild") and not plant.picked_once:
		# the first thing picked from a plant you raised: a little glint
		plant.picked_once = true
		_glint(h.global_position, Color(1.0, 0.93, 0.6))
		_play("chime", -14.0, 1.25)

## A leaf thrown on the fire under the pot: it goes up in its own way.
func _burn_herb(h: Herb) -> void:
	var fl := Genome.flame_of(h.species_id)
	herbs.erase(h)
	h.queue_free()
	burn_fx.global_position = hearth.flames_global()
	burn_fx.color = fl[1]
	burn_fx.restart()
	burn_fx.emitting = true
	hearth.fire.blow(0.25)
	_play("crackle%d" % (randi() % 3 + 1), -6.0, 1.2)
	_play("fizz", -18.0, 0.8)
	_buzz(20)
	senses.say([fl[0]], 4.0)

## A loose herb chewed, to see what it is. It's gone after, and if it was a
## bad one the room swims a while and you have to sit down.
func _taste_herb(h: Herb) -> void:
	if not is_instance_valid(h):
		return
	var part := "root" if h.kind == "plant" else ("flower" if h.kind == "flower" else "leaf")
	var row: Dictionary = Brew.TABLE.get(h.species_id, {})
	var r: Dictionary = row.get(part, row.get("leaf", {}))
	var bane: float = float(r.get("bane", 0.0)) * float(h.prep.get("bane_k", 1.0))
	if h.prep.get("dried", 0.0) > 0.5:
		bane *= 0.8
	var out: Array = []
	if h.prep.get("dried", 0.0) > 0.5:
		out.append("Dry, and slow to give up its taste:")
	out.append(Genome.taste_of(h.species_id))
	if bane >= 0.25:
		out.append("Your mouth goes numb, and the room")
		out.append("swims. You sit down until it passes.")
		woozy.start(14.0 + 22.0 * minf(bane, 1.5), clampf(0.45 + bane * 0.4, 0.0, 1.0))
		day_t = minf(0.97, day_t + 0.05 * minf(bane, 2.0))
		_buzz(60)
	elif bane >= 0.08:
		out.append("A tingle on the tongue, then nothing.")
	herbs.erase(h)
	h.queue_free()
	_play("crunch", -12.0, 1.4)
	senses.say(out, 5.0 if bane >= 0.25 else 4.0)

func _glint(gp: Vector2, col: Color) -> void:
	sparkle.emission_rect_extents = Vector2(18, 18)
	sparkle.global_position = gp
	sparkle.color = col
	sparkle.restart()
	sparkle.emitting = true

## A cross of your own making, showing above the soil for the first time.
func _announce_crosses() -> void:
	if nav.current != 0 or paper.is_open() or sleeping:
		return
	for e in pots:
		var pl: Plant = e.plant
		if pl.alive and not pl.announced and pl.species_id.begins_with("x") and pl.clock > 0.15:
			pl.announced = true
			if announced_crosses.has(pl.species_id):
				continue
			announced_crosses[pl.species_id] = true
			_glint(e.pot.global_position + Vector2(0, -120.0 * e.pot.global_scale.y), Color(0.85, 1.0, 0.75))
			_play("chime", -10.0, 0.9)
			senses.say(["Something new is coming up.", "Nobody has grown this before."], 4.0)
			return

func _on_snip(tip: Vector2) -> void:
	_play("snip", -4.0)
	_buzz(30)
	var best_plant: Plant = null
	var best := {}
	for pl in _plants():
		var plant: Plant = pl
		if not plant.alive:
			continue
		var n := plant.find_stem(tip, 30.0 / plant.scale.x)
		if not n.is_empty():
			best_plant = plant
			best = n
	if best_plant == null:
		_snip_bark(tip)
		return
	if best == best_plant.root_node:
		_uproot(best_plant)
		return
	var d := best_plant.cut_node(best)
	_vitalise(_spawn_herb(d, best_plant.scale.x), best_plant)

## Shears scored down the old willow's trunk: a strip of bark comes away,
## once a day. It is what the village takes for aches and fevers.
func _snip_bark(tip: Vector2) -> void:
	if not river.willow_hit(tip):
		return
	if not river.take_bark(day):
		_play("thunk", -16.0, 1.4)
		return
	var d := {"kind": "sprig", "species": "willow", "pos": tip,
		"stems": [{"a": Vector2.ZERO, "b": Vector2(0, -140), "w": 16.0, "depth": 1, "ang": 0.0}],
		"leaves": [], "flowers": []}
	var h := _spawn_herb(d, 0.8)
	h.vel = Vector2(randf_range(-60, 60), -260)
	h.resting = false
	_play("pull", -10.0, 1.6)

func _uproot(plant: Plant) -> void:
	if not plant.alive:
		return
	var d := plant.uproot()
	var h := _spawn_herb(d, plant.scale.x)
	_vitalise(h, plant)
	h.vel = Vector2(randf_range(-80, 80), -520)
	for e in pots:
		if e.plant == plant:
			e.pot.empty = true
	soil_fx.global_position = plant.global_position
	soil_fx.restart()
	soil_fx.emitting = true
	_play("pull", -2.0)
	_buzz(45)

func _try_sow(sp: SeedPacket, wp: Vector2) -> void:
	for e in pots:
		var pot: Pot = e.pot
		var plant: Plant = e.plant
		if plant.alive:
			continue
		if absf(pot.position.x - wp.x) < 150.0 and absf(pot.position.y - wp.y) < 240.0:
			if sp.seeds <= 0:
				_play("rustle3", -10.0, 1.6)
				return
			sp.seeds -= 1
			# packets are never quite pure: now and then the lookalike comes up,
			# and the pedlar's are worse than the seed man's
			var id: String = sp.species_id
			if not sp.wild and randf() < (0.4 if sp.dodgy else 0.2) and Genome.SPECIES.has(id + "2"):
				id += "2"
			plant.set_species(id, 0.0, randi() % 100000 + 1)
			pot.fill()
			pot.moisture = maxf(pot.moisture, 0.6)
			_play("seeds", -4.0)
			_play("pop", -12.0, 1.3)
			_buzz(20)
			return

## A clear night or a snowy one in winter: the frost gets in through the
## glass, unless the stove is banked up for the night.
func frost_coming() -> bool:
	return season == "winter" and weather.today in ["fair", "snow"]

func _frost_night() -> void:
	_frost_hurt = []
	if not frost_coming() or stove.banked():
		return
	for e in pots:
		var pl: Plant = e.plant
		if not pl.alive or not pl.g.get("tender", false):
			continue
		if pl.clock < 0.35:
			# a seedling does not come through it
			pl.alive = false
			pl.clear_visitors()
			e.pot.empty = true
		else:
			pl.frost_bite(0.45)
		_frost_hurt.append(pl.species_id)

## Slugs come up out of the damp after dark on wet evenings, onto the lower
## leaves. Pick them off by hand before bed, or they eat a leaf apiece in the
## night. None in winter.
func _slugs_out() -> void:
	_slug_day = day
	if season == "winter":
		return
	var wet: bool = weather.today in ["rain", "mist"] or weather.storm
	for e in pots:
		var pl: Plant = e.plant
		if not pl.alive or pl.clock < 0.4 or e.pot.empty:
			continue
		var sodden: bool = e.pot.moisture > 0.95     # overwatered: they love it
		if randf() < (0.4 if wet else (0.2 if sodden else 0.0)):
			pl.slug_up(randi_range(1, 2))
	for pl in lane.plants() + river.plants():
		var p: Plant = pl
		if p.alive and p.clock > 0.4 and randf() < (0.3 if wet else 0.04):
			p.slug_up(1)

func _slug_watch() -> void:
	if not sleeping and day_t >= 0.72 and _slug_day != day:
		_slugs_out()
	if nav.current != 0 or paper.is_open() or sleeping:
		return
	if _slug_eaten > 0:
		_slug_eaten = 0
		senses.say(["Something has been at the leaves", "in the night. Silver trails", "all over the bench."], 5.0)
	elif _slug_said != day and day_t > 0.74 and pots.any(func(e): return not e.plant.slugs.is_empty()):
		_slug_said = day
		senses.say(["Slugs, up on the wet leaves.", "Pick them off before bed."], 4.5)

## The skep by the door: the dome, not the stool.
func _skep_hit(gp: Vector2) -> bool:
	if skep == null:
		return false
	var lp := skep.to_local(gp)
	var sz := skep.texture.get_size()
	return absf(lp.x) < sz.x * 0.45 and lp.y < -sz.y * 0.35 and lp.y > -sz.y * 0.98

## A comb of honey from the skep, in the warm months, no more than one a week.
func _take_honey() -> void:
	if not (season in ["spring", "summer"]):
		senses.say(["Leave them their winter store."], 3.0)
		_play("knock", -20.0, 1.6)
		return
	if day - _honey_day < 7:
		senses.say(["Not yet. They're busy."], 3.0)
		_play("knock", -20.0, 1.6)
		return
	_honey_day = day
	hearth.gift_stores({"honey": 1})
	senses.say(["A comb of honey. They let you", "take it. It's on the mantel."], 4.0)
	_buzz(25)

## Overnight, after a fair day in spring or summer, what the bees carried
## sets seed in the wild plants: mostly from their own kind, now and then from
## a neighbour of another kind. A pod picked out there may be anything.
func _bees_pollinate() -> void:
	if not (season in ["spring", "summer"]) or weather.today != "fair":
		return
	var wild: Array = (lane.plants() + river.plants()).filter(func(pl): return pl.alive and not Genome.SPECIES.get(pl.species_id, {}).get("fungus", false))
	var open: Array = []           # [plant, flower dict]
	for pl in wild:
		var p: Plant = pl
		for n in p.nodes:
			var fl: Dictionary = n.flower
			if not fl.is_empty() and not fl.get("cut", false) and not fl.has("seed") and not fl.has("pollen") and p._grow_frac(fl.birth, 0.2) > 0.5:
				open.append([p, fl])
	if open.size() < 2:
		return
	for o in open:
		if randf() > 0.22:
			continue
		var p: Plant = o[0]
		var same: Array = open.filter(func(x): return x[0] != p and x[0].species_id == p.species_id)
		var r := randf()
		var sp: String = p.species_id                 # its own pollen, or its kind's
		if r < 0.18:
			var other: Plant = open[randi() % open.size()][0]
			if other != p:
				sp = other.species_id                 # a neighbour's: a cross
		elif not same.is_empty():
			sp = same[randi() % same.size()][0].species_id
		o[1]["pollen"] = sp

## Ladybirds: on fair spring and summer days one or two sit about the wild
## plants in the lane and by the river. One will walk onto your finger; set
## it down on a plant with greenfly and it eats them, one by one.
func _ladybirds_morning() -> void:
	for pl in lane.plants() + river.plants():
		var p: Plant = pl
		p.ladybirds = p.ladybirds.filter(func(lb): return lb.fed)
	if not (season in ["spring", "summer"]) or weather.today != "fair":
		return
	var wild := (lane.plants() + river.plants()).filter(func(pl): return pl.alive and pl.clock > 0.5 and not Genome.SPECIES.get(pl.species_id, {}).get("fungus", false))
	wild.shuffle()
	for i in mini(randi_range(1, 2), wild.size()):
		(wild[i] as Plant).ladybird_sit()

func _take_ladybird(gp: Vector2) -> bool:
	for pl in _plants():
		var p: Plant = pl
		if not p.alive or p.ladybirds.is_empty():
			continue
		var i := p.ladybird_at(gp)
		if i >= 0:
			p.ladybird_off(i)
			_play("rustle1", -20.0, 1.8)
			_buzz(8)
			return true
	return false

func _set_ladybird_down(gp: Vector2) -> void:
	for pl in _plants():
		var p: Plant = pl
		if p.alive and p.bounds().has_point(p.to_local(gp)):
			p.ladybird_land(gp)
			if not p.aphids.is_empty():
				senses.say(["It sets about the greenfly", "at once."], 3.5)
			return
	_on_ladybird_left(gp)
	senses.say(["It opens its wings and is gone."], 3.0)

func _on_ladybird_left(gp: Vector2) -> void:
	_glint(gp, Color(0.9, 0.3, 0.2))
	_play("whoosh", -24.0, 2.0)

## A slug under the finger is picked off and flicked away.
func _pick_slug(gp: Vector2) -> bool:
	for pl in _plants():
		var p: Plant = pl
		if not p.alive or p.slugs.is_empty():
			continue
		var i := p.slug_at(gp)
		if i >= 0:
			var at := p.slug_off(i)
			_play("pull", -16.0, 1.6)
			_buzz(14)
			_glint(at, Color(0.85, 0.88, 0.95))
			return true
	return false

## A word at dusk if it will freeze, and in the morning if it did.
func _frost_thoughts() -> void:
	if nav.current != 0 or paper.is_open() or sleeping:
		return
	if not _frost_hurt.is_empty():
		_frost_hurt = []
		senses.say(["The frost got in last night.", "The tender ones are blackened", "at the edges."], 5.0)
	elif frost_coming() and day_t > 0.68 and _frost_said != day and not stove.burning():
		_frost_said = day
		senses.say(["The panes are icing over.", "It will freeze hard tonight."], 5.0)

## The year turns outside the glass.
func set_glass_season(s: String) -> void:
	if s == _glass_season or not GLASS_BG.has(s):
		return
	_glass_season = s
	bg.texture = load(GLASS_BG[s])

## A whole plant, roots and all, let go over an empty pot: it is set in the
## soil and takes, if it has not wilted too far. It comes up the same plant,
## set back by the move, and sulks for a day or two. Some kinds (the mints,
## the sages) root from a fresh sprig too, and come up small but the same.
func _try_transplant(h: Herb) -> bool:
	var gg: Dictionary = Genome.SPECIES[h.species_id]
	if gg.get("tree", false) or gg.get("fungus", false) or h.freshness < 0.3:
		return false
	# dried, chopped or pounded, it is medicine now, not a plant
	if h.prep.get("dried", 0.0) > 0.0 or h.prep.get("chop", 0.0) > 0.0 or h.prep.get("ground", 0.0) > 0.0:
		return false
	var cutting: bool = h.kind == "sprig"
	if cutting and (not gg.get("cutting", false) or h.freshness < 0.55):
		return false
	var rp: Vector2 = h.to_global(h.data.get("root_at", Vector2.ZERO)) if not cutting else h.global_position
	for e in pots:
		var pot: Pot = e.pot
		var plant: Plant = e.plant
		if plant.alive:
			continue
		var sy := pot.soil_world_y()
		var near := false
		for q in [rp, h.global_position]:
			if pot.soil_contains_x(q.x) and q.y < sy + 30.0 * pot.global_scale.y and q.y > sy - 420.0 * pot.global_scale.y:
				near = true
		if not near:
			continue
		if cutting:
			plant.set_species(h.species_id, 0.18, int(h.data.get("seed", -1)))
			plant.stress = 0.15
		else:
			# the same plant, with whatever had been picked from it still gone
			plant.set_species(h.species_id, h.data.get("clock", 0.6), int(h.data.get("seed", -1)))
			plant.cuts_restore(h.data.get("cuts", []))
			plant.taken = h.data.get("taken", 0.0)
			plant.stress = clampf(0.35 + (1.0 - h.freshness) * 0.65, 0.0, 1.0)
		plant.moisture = pot.moisture
		pot.fill()
		pot.moisture = maxf(pot.moisture, 0.5)
		herbs.erase(h)
		h.queue_free()
		soil_fx.global_position = Vector2(pot.global_position.x, sy)
		soil_fx.restart()
		soil_fx.emitting = true
		_play("pull", -8.0, 0.8)
		_play("pop", -14.0, 1.1)
		_buzz(30)
		return true
	return false

# ================================================================== loop
func _process(delta: float) -> void:
	_t += delta
	moon.day = day
	Device.update(delta)
	var fingers := []
	for i in touches:
		var t: Dictionary = touches[i]
		t.vel = t.vel.lerp((t.pos - t.prev) / maxf(delta, 0.001), 0.5)
		t.prev = t.pos
		t.time += delta
		if t.role == "moon" and t.time > 0.8:
			# holding the moon for a long while starts the workshop afresh
			hold_ring.position = t.pos
			hold_ring.progress = clampf((t.time - 0.8) / 3.0, 0.0, 1.0)
			if t.time > 3.8:
				SaveGame.wipe()
				_loaded = false
				get_tree().reload_current_scene()
				return
		if t.role == "touch_plant":
			hold_ring.position = t.pos
			hold_ring.progress = clampf(t.time / HOLD_TIME, 0.0, 1.0) if (not t.flower.is_empty() or not t.leaf.is_empty()) else 0.0
			if t.time >= HOLD_TIME and (not t.flower.is_empty() or not t.leaf.is_empty()):
				hold_ring.progress = 0.0
				_pick(t)
		if t.role == "herb" and t.get("loose", false) and not t.get("no_taste", false):
			# held quite still: bring it to your mouth
			if (t.pos - t.start).length() > SLOP:
				t.no_taste = true
				hold_ring.progress = 0.0
			elif t.time > TASTE_FROM:
				hold_ring.position = t.pos
				hold_ring.progress = clampf((t.time - TASTE_FROM) / (TASTE_AT - TASTE_FROM), 0.0, 1.0)
				if t.time >= TASTE_AT:
					hold_ring.progress = 0.0
					t.no_taste = true
					_taste_herb(t.herb)
					t.role = "spent"
		if t.role == "brush" or t.role == "touch_plant":
			fingers.append({"pos": world.to_global(wpos(t.pos)), "vel": t.vel})
		if t.role in ["herb", "can", "shears", "packet", "pot", "bottle", "wood", "basket", "brush_tool", "pail", "mortar", "store", "loupe", "ladybird", "instrument", "skimmer", "steep_jar"]:
			_edge_pan(t.pos.x, delta)
	if not touches.values().any(func(t): return t.role == "pan") and not _zoom_active:
		world.position.x += pan_vel * delta
		pan_vel *= pow(0.04, delta)
		_clamp_world()
	_update_zoom(delta)
	_update_nav(delta)
	_cull()
	_update_music(delta)
	_day(delta)
	for e in pots:
		var plant: Plant = e.plant
		var pot: Pot = e.pot
		plant.set_fingers(fingers)
		plant.moisture = pot.moisture
		plant.richness = (1.0 + 0.5 * minf(pot.compost, 1.0)) * (0.45 if pot.rootbound() else 1.0)
		var beam := exp(-pow((plant.position.x - _sun_x()) / 520.0, 2.0)) * (1.0 - weather.rain * 0.8)
		plant.light = 0.55 + 0.45 * beam
		plant.lean_target = clampf((_sun_x() - plant.position.x) / 2400.0, -0.18, 0.18)
	for pl in lane.plants():
		pl.set_fingers(fingers)
	for pl in river.plants():
		pl.set_fingers(fingers)
	for pl in cellar.plants():
		pl.set_fingers(fingers)
	_keep_in_cellar()
	var near := []
	for tt in touches.values():
		near.append({"pos": wpos(tt.pos)})
	butterflies.set_fingers(near)
	birds.set_fingers(near)
	lane.tend(delta)
	river.tend(delta)
	cellar.tend(delta)
	_update_water(delta)
	_frost_thoughts()
	_slug_watch()
	_announce_crosses()
	stove.on_screen = stove.position.x + world.position.x > -400.0 and stove.position.x + world.position.x < vs.x + 400.0
	_update_potions(delta)
	_update_brush()
	_save_t += delta
	if _save_t > 20.0 and _loaded:
		_save_t = 0.0
		SaveGame.save(self)
	rack.age(delta, _sun_x())
	# the pen scratches while you write
	var writing: bool = paper.is_open() and not paper._stroke.is_empty()
	_scratch_vol = lerpf(_scratch_vol, -16.0 if writing else -80.0, clampf(delta * 12.0, 0.0, 1.0))
	Snd.set_vol(players.scratch_loop, _scratch_vol)
	# herbs falling into the pot, or onto the fire under it
	for h in herbs.duplicate():
		if not h.held and not h.resting and not h.in_basket and h.vel.y > 0.0 and hearth.cauldron.catches(h.global_position):
			_into_cauldron(h)
		elif not h.held and not h.in_basket and hearth.in_flames(h.global_position) and not hearth.cauldron.in_opening(h.global_position):
			_burn_herb(h)

func _room_x(i: int) -> float:
	match i:
		0:
			return 0.0
		1:
			return -(garden_w + 200.0)
		2:
			return -(shop.ox + shop.width() - vs.x)
		3:
			return -(lane.ox + 150.0)
		_:
			return -(river.ox + 150.0)

func _go_room(i: int) -> void:
	if fade.visible:
		return
	if in_cellar:
		# up the ladder first, and straight there
		_through_trapdoor(false, clampf(_room_x(i), minf(0.0, vs.x - world_w), 0.0))
		return
	_glide = clampf(_room_x(i), minf(0.0, vs.x - world_w), 0.0)
	pan_vel = 0.0
	_play("page", -18.0, 1.4)

## Anything thrown out of the cellar's ends (into the dark between it and the
## river, where no view reaches) comes back to its floor.
func _keep_in_cellar() -> void:
	var x0 := cellar.ox + 60.0
	var x1 := cellar.ox + cellar.width() - 60.0
	for h in herbs:
		if not h.held and h.position.x > world_w and (h.position.x < x0 or h.position.x > x1):
			h.position.x = clampf(h.position.x, x0, x1)
			h.vel.x = 0.0
	for w in hearth.woods:
		if not w.held and w.position.x > world_w and (w.position.x < x0 or w.position.x > x1):
			w.position.x = clampf(w.position.x, x0, x1)
			w.vel.x = 0.0

## Down the ladder to the cellar, or back up: a moment of dark between.
func go_down() -> void:
	if in_cellar or sleeping:
		return
	_through_trapdoor(true, -(cellar.ox + 120.0))

func go_up() -> void:
	if not in_cellar:
		return
	_through_trapdoor(false, clampf(-(hearth.at(Hearth.TRAPDOOR).x - vs.x * 0.5), minf(0.0, vs.x - world_w), 0.0))

func _through_trapdoor(down: bool, to_x: float) -> void:
	if fade.visible:
		return
	_glide = NAN
	pan_vel = 0.0
	fade.visible = true
	fade.color.a = 0.0
	_play("creak", -10.0, 0.9 if down else 1.1)
	var tw := create_tween()
	tw.tween_property(fade, "color:a", 1.0, 0.25)
	tw.tween_callback(func():
		in_cellar = down
		_glide = NAN
		pan_vel = 0.0
		world.position.x = to_x
		_clamp_world()
		_play("thunk", -16.0, 0.8))
	tw.tween_property(fade, "color:a", 0.0, 0.35)
	tw.tween_callback(func(): fade.visible = false)

func _update_nav(delta: float) -> void:
	if not is_nan(_glide) and not _zoom_active:
		world.position.x = lerpf(world.position.x, _glide, 1.0 - exp(-delta * 6.0))
		if absf(world.position.x - _glide) < 1.0:
			world.position.x = _glide
			_glide = NAN
	var cx := -world.position.x + vs.x * 0.5
	nav.current = 0 if cx < garden_w else (1 if cx < shop.ox else (2 if cx < lane.ox else (3 if cx < river.ox else 4)))
	if in_cellar:
		nav.current = 1
	if nav.current == 2 and shop.basket.visible:
		var bx: float = shop.basket.get_global_transform_with_canvas().origin.x
		if bx > 100.0 and bx < vs.x - 100.0:
			shop.basket_seen = true
	nav.alert = 2 if nav.current != 2 and (shop.waiting() or not shop.mail.is_empty() or not shop.basket_seen) else -1
	# anything held keeps to its finger while the room slides underneath
	if world.position != _last_world:
		for i in touches:
			var t: Dictionary = touches[i]
			if t.role in ["herb", "can", "shears", "bottle", "wood", "basket", "mortar", "packet", "brush_tool", "pot", "pail", "loupe", "instrument", "skimmer", "steep_jar"]:
				_move(i, t.pos)
	_last_world = world.position

## The camera leans in over the pot while you stir, and back out when you let go.
func _update_zoom(delta: float) -> void:
	var want := 1.3 if hearth.ladle.held else 1.0
	_zoom = lerpf(_zoom, want, 1.0 - exp(-delta * 4.0))
	if absf(_zoom - 1.0) < 0.002 and want == 1.0:
		_zoom = 1.0
	if _zoom > 1.0:
		if not _zoom_active:
			_zoom_active = true
			_zoom_base = world.position
			pan_vel = 0.0
		var c := hearth.cauldron
		var a := c.position + c.open_center() * c.scale
		var sc := _zoom_base + a
		world.scale = Vector2.ONE * _zoom
		world.position = sc - a * _zoom
	elif _zoom_active:
		_zoom_active = false
		world.scale = Vector2.ONE
		world.position = _zoom_base

## The score: a pad always, the harp by the hearth, a flute when a virtue is
## close to waking, bells while one is awake.
func _update_music(delta: float) -> void:
	var b: Brew = hearth.cauldron.brew
	var near := 0.0
	for v in Brew.VIRTUES:
		near = maxf(near, b.nearness(v) if not b.awake.has(v) else 0.0)
	var room: int = nav.current
	var night_k := 1.0 - clampf((night.color.r + night.color.g + night.color.b) / 3.0, 0.0, 1.0)
	var want := {
		"music_pad": -17.0 - night_k * 4.0,
		"music_harp": -15.0 if room == 1 else -26.0,
		"music_flute": (-13.0 if near > 0.45 else -80.0) if room == 1 else -80.0,
		"music_bells": (-15.0 if not b.awake.is_empty() else -80.0) if room == 1 else -80.0,
	}
	# the birds by day, fewer in winter and hushed by rain; crickets or wind by night
	var dayk := 1.0 - night_k * 1.6
	var wet: float = weather.rain + weather.snow * 0.5
	var season_k := 0.45 if season == "winter" else 1.0
	want["amb"] = linear_to_db(maxf(0.0001, clampf(dayk, 0.0, 1.0) * season_k * (1.0 - wet * 0.7) * (0.25 if in_cellar else 1.0))) - 8.0
	want["night_summer"] = (linear_to_db(maxf(0.0001, clampf(night_k * 1.8 - 0.3, 0.0, 1.0) * (1.0 - wet))) - 10.0) if season in ["summer", "spring", "autumn"] and not in_cellar else -80.0
	want["night_winter"] = (linear_to_db(maxf(0.0001, 0.35 + 0.65 * clampf(night_k * 1.6, 0.0, 1.0))) - 14.0) if season == "winter" and not in_cellar else -80.0
	# the brook, heard from the far end of the lane and loud on the bank; half
	# frozen and quieter in winter
	var cx := -world.position.x / world.scale.x + vs.x * 0.5 / world.scale.x
	var near_river := 0.0 if in_cellar else clampf((cx - (river.ox - 1400.0)) / 1700.0, 0.0, 1.0)
	want["brook_loop"] = linear_to_db(maxf(0.0001, near_river * near_river * (0.45 if season == "winter" else 1.0))) - 11.0
	# a drip now and then in the cellar
	if in_cellar:
		_drip_t -= delta
		if _drip_t <= 0.0:
			_drip_t = randf_range(3.5, 9.0)
			_play("drip", -22.0, randf_range(0.8, 1.15))
	_owl_t -= delta
	if _owl_t <= 0.0:
		_owl_t = randf_range(35.0, 90.0)
		if night_k > 0.35 and weather.rain < 0.2 and not in_cellar:
			_play("owl", -16.0, randf_range(0.92, 1.05))
	for k in want:
		var p: AudioStreamPlayer = players[k]
		var target: float = want[k]
		var v: float = _amb_vol.get(k, p.volume_db)
		if target > v and v < -40.0:
			v = -40.0
		var speed := 8.0 if target > v else 5.0
		if target <= -79.0 and v < -45.0:
			v = -80.0
		else:
			v = move_toward(v, target, delta * speed)
		_amb_vol[k] = v
		Snd.set_vol(p, v, not k.begins_with("music"))

## Only what's near the screen is posed and drawn; the rest keeps living.
func _cull() -> void:
	var z: float = world.scale.x
	var x0 := -world.position.x / z - 500.0
	var x1 := x0 + vs.x / z + 1000.0
	for pl in _plants():
		var px: float = pl.position.x
		pl.on_screen = px > x0 and px < x1
	var hx := hearth.cauldron.position.x
	var hot := hx > x0 - 300.0 and hx < x1 + 300.0
	hearth.cauldron.set_on_screen(hot)
	hearth.fire.on_screen = hot
	var kx := hearth.crock.position.x
	hearth.crock.on_screen = kx > x0 - 300.0 and kx < x1 + 300.0
	var ax := hearth.alembic.position.x
	hearth.alembic.on_screen = ax > x0 - 300.0 and ax < x1 + 300.0

func _edge_pan(x: float, delta: float) -> void:
	if _zoom_active:
		return
	if x > vs.x - 150.0:
		world.position.x -= 700.0 * delta * (x - (vs.x - 150.0)) / 150.0
	elif x < 150.0:
		world.position.x += 700.0 * delta * (150.0 - x) / 150.0
	_clamp_world()

func _sun_x() -> float:
	return lerpf(-200.0, garden_w + 200.0, day_t)

func _day(delta: float) -> void:
	if not sleeping:
		day_t = minf(1.0, day_t + delta / DAY_LEN)
	var sx := _sun_x()
	var top := 0.0
	shaft.polygon = PackedVector2Array([Vector2(sx - 380, top), Vector2(sx - 40, top), Vector2(sx + 380, bench_y + 10), Vector2(sx - 40, bench_y + 10)])
	shaft.uv = PackedVector2Array([Vector2(0, 0), Vector2(256, 0), Vector2(256, 256), Vector2(0, 256)])
	dust.position = Vector2(sx + 60, vs.y * 0.45)
	var warm := Color(1.0, 0.95, 0.88).lerp(Color.WHITE, smoothstep(0.0, 0.25, day_t))
	warm = warm.lerp(Color(1.0, 0.86, 0.72), smoothstep(0.7, 0.9, day_t))
	warm = warm.lerp(Color(0.66, 0.66, 0.84), smoothstep(0.9, 1.0, day_t))
	if not sleeping:
		night.color = warm * weather.tint() * Seasons.tint(season)
	# no sunbeam through a rainy sky
	shaft.modulate.a = (0.85 + 0.15 * sin(_t * 0.4)) * (1.0 - smoothstep(0.85, 1.0, day_t)) * (1.0 - weather.rain * 0.9)
	# by night, cold moonlight slants in through the glass instead
	var mx := garden_w * 0.62
	moon_shaft.polygon = PackedVector2Array([Vector2(mx + 260, 0), Vector2(mx + 560, 0), Vector2(mx + 120, bench_y + 10), Vector2(mx - 260, bench_y + 10)])
	moon_shaft.uv = shaft.uv
	var nk := 1.0 - clampf((night.color.r + night.color.g + night.color.b) / 3.0 * 1.25, 0.0, 1.0)
	# a full moon floods the glasshouse; a thin one barely silvers it
	var illum := lerpf(0.25, 1.0, (1.0 - cos(moon.phase() * TAU)) * 0.5)
	moon_shaft.modulate.a = clampf(nk * 2.2, 0.0, 0.9) * illum * (1.0 - weather.rain)
	moon_light.position = Vector2(mx + 160, bench_y * 0.5)
	moon_light.energy = clampf(nk * 1.4, 0.0, 0.75) * illum * (1.0 - weather.rain)
	candle_light.position = hearth.at(Vector2(2018, 150))
	# the dusk is short and the night shorter: the candle tells from the first dimming
	candle_light.energy = clampf(nk * 3.5, 0.0, 0.8) * (0.92 + 0.08 * sin(_t * 9.0) * sin(_t * 3.7))
	candle_light.visible = candle_light.energy > 0.01
	Bottle.night = clampf(nk * 4.0, 0.0, 1.0)

func _update_water(delta: float) -> void:
	var sp := can.spout_global()
	var soil_y: float = pots[0].pot.soil_world_y()
	if can.held:
		var pr := can.predict(WateringCan.POUR_TILT)
		var aim := _landing(pr[0], pr[1] * WATER_SPEED, soil_y)
		var want := false
		for e in pots:
			if absf(aim.x - e.pot.global_position.x) < Pot.SOIL_RX * POT_SCALE + 90.0 and pr[0].y < soil_y - 20.0 and pr[0].y > soil_y - 700.0:
				want = true
		var c := hearth.cauldron
		var surf_y := c.to_global(c.liquid_center()).y
		var aim_c := _landing(pr[0], pr[1] * WATER_SPEED, surf_y)
		if c.in_opening(Vector2(aim_c.x, c.to_global(c.open_center()).y)) and pr[0].y < surf_y - 40.0 and pr[0].y > surf_y - 700.0 and c.brew.water < 1.2:
			want = true
		can.want_pour = want
	water.global_position = sp
	water.direction = can.spout_dir()
	water.emitting = can.pouring
	_water_vol = lerpf(_water_vol, -4.0 if can.pouring else (-12.0 if _potion_pouring else -60.0), clampf(delta * 6.0, 0.0, 1.0))
	Snd.set_vol(pour_player, _water_vol)
	var v0 := can.spout_dir() * WATER_SPEED
	stream.set_pour(world.to_local(sp), v0, GRAVITY, can.pouring, delta)
	if not can.pouring:
		splash.emitting = false
		return
	var cc := hearth.cauldron
	var cs_y := cc.to_global(cc.liquid_center()).y
	var land_c := _landing(sp, v0, cs_y)
	if cc.in_opening(Vector2(land_c.x, cc.to_global(cc.open_center()).y)) and sp.y < cs_y:
		cc.add_water(0.12 * delta)
		cc.bubbles.ripple(cc.to_disk(cc.to_local(land_c)), 0.8)
		splash.global_position = land_c
		stream.land_y = world.to_local(land_c).y
		splash.emitting = true
		return
	var land := _landing(sp, v0, soil_y)
	var hit_pot: Pot = null
	for e in pots:
		if e.pot.soil_contains_x(land.x):
			hit_pot = e.pot
	if hit_pot:
		hit_pot.water(0.34 * delta)
		splash.global_position = Vector2(land.x, soil_y)
	else:
		var wx := world.to_local(sp).x
		var by := world.to_global(Vector2(0, _surface_y(wx) - (14.0 if wx < garden_w else 0.0))).y
		land = _landing(sp, v0, by)
		if world.to_local(land).x < garden_w:
			puddles.add(world.to_local(land).x, delta)
		splash.global_position = Vector2(land.x, by)
	stream.land_y = world.to_local(splash.global_position).y
	splash.emitting = true

## The pollen brush: dust it on one plant's flower, touch it to another's.
func _update_brush() -> void:
	if not brush.held:
		return
	var tip := brush.tip_global()
	for pl in _plants():
		var plant: Plant = pl
		if not plant.alive:
			continue
		var f := plant.find_flower(tip)
		if f.is_empty() or f.s < 0.7 or f.ref.has("seed") or plant.g.get("fungus", false):
			continue
		if brush.pollen.is_empty():
			brush.take(plant.species_id, plant.g.flower.color, plant)
		elif brush.pollen.plant != plant and not f.ref.has("pollen"):
			plant.pollinate(f, brush.pollen.species)
			brush.clear()
			sparkle.global_position = tip
			sparkle.color = Color(1.0, 0.95, 0.7)
			sparkle.restart()
			sparkle.emitting = true
			_play("chime", -12.0, 1.5)
			_buzz(25)
		return

## A full bottle held still over a pot uncorks and pours its brew on the plant.
func _update_potions(delta: float) -> void:
	var any := false
	var soil_y: float = pots[0].pot.soil_world_y()
	for bt in hearth.bottles:
		var b: Bottle = bt
		var target: Dictionary = {}
		var to_crock := false
		var to_pail := false
		var to_still := false
		if b.held and b.level > 0.0 and not b.want_dip:
			var m := b.mouth_global()
			if not b.content.is_empty() and hearth.alembic.vol_in < Alembic.CAP_IN - 0.01 and hearth.alembic.above_cap(b.global_position + Vector2(0, -90.0 * b.global_scale.y)):
				to_still = true
				target = {"still": true}
			elif not b.content.is_empty() and not pail.held and pail.above(b.global_position + Vector2(0, -90.0 * b.global_scale.y), 1.3):
				to_pail = true
				target = {"pail": true}
			# judged from the bottle's upright middle, so it stays put as it tips
			if not b.content.is_empty() and not b.has_meta("from_crock") and hearth.crock.above(b.global_position + Vector2(0, -90.0 * b.global_scale.y), 1.5):
				to_crock = true
				target = {"crock": true}
			for e in pots:
				if absf(m.x - e.pot.global_position.x) < Pot.SOIL_RX * POT_SCALE + 60.0 and m.y < soil_y - 30.0 and m.y > soil_y - 600.0:
					target = e
					to_crock = false
					to_pail = false
					to_still = false
		var still := false
		for i in touches:
			var t: Dictionary = touches[i]
			if t.role == "bottle" and t.obj == b and t.vel.length() < 160.0:
				still = true
		if not target.is_empty() and still:
			b.set_meta("still", float(b.get_meta("still", 0.0)) + delta)
		elif target.is_empty():
			b.set_meta("still", 0.0)
		b.want_pour = not target.is_empty() and float(b.get_meta("still", 0.0)) > 0.35
		if b.pouring and to_still:
			any = true
			var sc := b.content.duplicate()
			var sa := b.pour_out(delta)
			hearth.alembic.pour_in(sc, sa)
			potion_stream.col = sc.get("color", Color(0.8, 0.9, 1.0))
			potion_stream.set_pour(world.to_local(b.mouth_global()), Vector2(0.35, 0.2).normalized() * 160.0, GRAVITY, true, delta)
			potion_stream.land_y = world.to_local(hearth.alembic.to_global(hearth.alembic._tex(Alembic.CAP))).y
		elif b.pouring and to_pail:
			any = true
			var pc := b.content.duplicate()
			var pa := b.pour_out(delta)
			pail.add_liquid(pc, pa)
			potion_stream.col = pc.get("color", Color(0.8, 0.9, 1.0))
			potion_stream.set_pour(world.to_local(b.mouth_global()), Vector2(0.35, 0.2).normalized() * 160.0, GRAVITY, true, delta)
			potion_stream.land_y = world.to_local(pail.to_global(pail.open_center())).y
		elif b.pouring and to_crock:
			any = true
			var kc := b.content.duplicate()
			var amt0 := b.pour_out(delta)
			hearth.crock.pour_in(kc, amt0)
			potion_stream.col = kc.get("color", Color(0.8, 0.9, 1.0))
			potion_stream.set_pour(world.to_local(b.mouth_global()), Vector2(0.35, 0.2).normalized() * 160.0, GRAVITY, true, delta)
			potion_stream.land_y = world.to_local(hearth.crock.to_global(hearth.crock.liquid_center())).y
		elif b.pouring and not target.is_empty():
			any = true
			var content := b.content.duplicate()
			var amt := b.pour_out(delta)
			var plant: Plant = target.plant
			var pot: Pot = target.pot
			pot.water(amt * 0.8)
			if plant.alive and not content.is_empty():
				plant.apply_potion(content, amt)
			var m2 := b.mouth_global()
			var v0 := Vector2(0.35, 0.2).normalized() * 160.0
			potion_stream.col = content.get("color", Color(0.8, 0.9, 1.0))
			potion_stream.set_pour(world.to_local(m2), v0, GRAVITY, true, delta)
			potion_stream.land_y = world.to_local(Vector2(0, soil_y)).y
	_potion_pouring = any
	if not any:
		potion_stream.set_pour(potion_stream.p0, potion_stream.v0, GRAVITY, false, delta)

func _landing(p0: Vector2, v0: Vector2, y: float) -> Vector2:
	var dy := y - p0.y
	var disc := v0.y * v0.y + 2.0 * GRAVITY * dy
	if disc < 0.0:
		return Vector2(p0.x, y)
	var tt := (-v0.y + sqrt(disc)) / GRAVITY
	return Vector2(p0.x + v0.x * tt, y)

# ================================================================== events
func _on_rustle(strength: float) -> void:
	_play("rustle%d" % (randi() % 3 + 1), lerpf(-18.0, -4.0, strength))

func _on_perked(plant: Plant) -> void:
	_play("chime", -6.0)
	sparkle.color = Color(1.0, 0.97, 0.75)
	var b := plant.bounds()
	sparkle.global_position = plant.to_global(b.get_center())
	sparkle.emission_rect_extents = b.size * 0.4 * POT_SCALE
	sparkle.restart()
	sparkle.emitting = true
	_buzz(40)

func _on_dosed(effect: String, plant: Plant) -> void:
	var b := plant.bounds()
	sparkle.global_position = plant.to_global(b.get_center())
	sparkle.emission_rect_extents = b.size * 0.4 * POT_SCALE
	if effect == "bane":
		sparkle.color = Color(0.25, 0.3, 0.15)
		_play("sleep", -6.0, 0.7)
	else:
		sparkle.color = Brew.VIRTUES[effect][3]
		_play("chime", -8.0, 0.9 + randf() * 0.2)
	sparkle.restart()
	sparkle.emitting = true
	_buzz(30)

func _on_aphid_off(gp: Vector2) -> void:
	soil_fx.global_position = gp
	_play("rustle%d" % (randi() % 3 + 1), -16.0, 1.8)

func _on_drip(p: Vector2) -> void:
	puddles.add(world.to_local(p).x, 0.25)
	_play("drip", -14.0)

func _sleep() -> void:
	if sleeping:
		return
	sleeping = true
	if can.held:
		can.release()
	_play("night", -6.0)
	var tw := create_tween()
	tw.tween_property(night, "color", Color(0.3, 0.34, 0.58), 1.2)
	tw.tween_callback(func():
		lane.set_growth_speed(38.0)
		river.set_growth_speed(38.0)
		for e in pots:
			e.plant.growth_speed = 38.0 * Seasons.growth(season)
			var tw2 := create_tween()
			tw2.tween_property(e.pot, "moisture", maxf(0.0, e.pot.moisture - 0.4), 2.6)
		# whatever has lain limp on the floor a night already crumbles to nothing
		var gone := []
		for h in herbs:
			if not h.in_basket:
				if h.freshness <= 0.0 and h.prep.get("dried", 0.0) < 0.5 and not h.held:
					gone.append(h)
				h.freshness = maxf(0.0, h.freshness - 0.35)
		for h in gone:
			herbs.erase(h)
			h.queue_free()
		# overnight the fire burns down and the brew steeps as it cools
		var f := hearth.fire
		for k in 90:
			hearth.cauldron.brew.step(2.0, f.intensity * (1.0 - k / 90.0), 0.0)
		f.fuel = maxf(0.0, f.fuel - 1.6)
		rack.age(300.0, 0.0)
		hearth.crock.ferment()
		for j in hearth.jars:
			j.night()
		pail.night()
		for e in pots:
			e.pot.night()
		f.embers = 0.6 if f.fuel <= 0.0 else 1.0
		shop.night()
		# slugs come up unseen if you went to bed early (they eat at dawn,
		# after the night's growing, so the gaps show in the morning)
		if _slug_day != day:
			_slugs_out()
		_frost_night()
		stove.dawn()
		day += 1
		season = Seasons.of_day(day)
		set_glass_season(season)
		shop.morning(day)
		lane.set_season(season)
		var wet: bool = weather.today in ["rain", "mist"]
		_bees_pollinate()
		lane.night(wet)
		cellar.night()
		river.set_season(season)
		river.night(wet)
		weather.roll(season)
		for e in pots:
			var pl: Plant = e.plant
			pl.ripen()
			if pl.alive and pl.clock > 0.6 and randf() < (0.35 if pl.aphids.is_empty() else 0.15):
				pl.infest(randi_range(3, 7)))
	tw.tween_interval(2.6)
	tw.tween_callback(func():
		_ladybirds_morning()
		for e in pots:
			e.plant.growth_speed = Seasons.growth(season)
			_slug_eaten += e.plant.slugs_feed()
		for pl in lane.plants() + river.plants():
			(pl as Plant).slugs_feed()
		lane.set_growth_speed(1.0)
		river.set_growth_speed(1.0)
		day_t = 0.0
		_play("morning", -4.0))
	tw.tween_property(night, "color", Color(1.0, 0.95, 0.88), 1.4)
	tw.tween_callback(func():
		sleeping = false
		SaveGame.save(self))

# ================================================================== helpers
class HoldRing extends Node2D:
	var progress := 0.0
	func _process(_d: float) -> void:
		queue_redraw()
	func _draw() -> void:
		if progress <= 0.02:
			return
		draw_arc(Vector2.ZERO, 52.0, 0, TAU, 48, Color(0.15, 0.1, 0.05, 0.35), 9.0, true)
		draw_arc(Vector2.ZERO, 52.0, -PI / 2, -PI / 2 + TAU * progress, 48, Color(1, 0.96, 0.8, 0.95), 6.0, true)

class Basket extends Node2D:
	## A woven basket. Herbs dropped over it settle inside and stay fresh.
	const W := 230.0
	const H := 120.0
	var floor_y := 0.0
	var items: Array = []
	var front: Node2D
	func _ready() -> void:
		front = Front.new()
		front.basket = self
		front.z_index = 2
		add_child(front)
	func hit(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return absf(lp.x) < W * 0.5 and lp.y > -H + 10.0 and lp.y < 4.0
	func catches(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return absf(lp.x) < W * 0.62 and lp.y > -H - 160.0 and lp.y < 10.0
	func accept(h: Herb) -> void:
		h.in_basket = true
		h.resting = true
		h.held = false
		h.z_index = 0
		h.vel = Vector2.ZERO
		items.append(h)
		var slot := items.size() - 1
		var big := h.kind in ["sprig", "plant"]
		var x := ((slot * 3) % 7 - 3) * 22.0 + randf_range(-8, 8)
		var sc := (0.42 if h.kind == "plant" else 0.6 if big else 0.85) * h.base_scale
		var rot := randf_range(-0.35, 0.35) + x * 0.004
		var y := -H - 4.0 - mini(slot / 7, 3) * 6.0
		if big:
			# stand it in the basket, bottom just above the floor
			y = maxf(-H + 10.0, -16.0 - h.lowest_for(rot, sc))
		var tw := h.create_tween().set_parallel(true).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
		tw.tween_property(h, "global_position", to_global(Vector2(x, y)), 0.35)
		tw.tween_property(h, "scale", Vector2.ONE * sc, 0.35)
		tw.tween_property(h, "rotation", rot, 0.35)
	func release(h: Herb) -> void:
		items.erase(h)
		h.scale = Vector2.ONE * h.base_scale
	func _draw() -> void:
		# back rim and dark inside
		draw_colored_polygon(Pot.ellipse(Vector2(0, -H), W * 0.5, 26.0), Color("6b4a26"))
		draw_colored_polygon(Pot.ellipse(Vector2(0, -H + 4), W * 0.5 - 10, 19.0), Color("3a2614"))
		draw_arc(Vector2(0, -H), W * 0.42, PI * 1.08, PI * 1.92, 30, Color("8a6236"), 9.0, true)
		draw_arc(Vector2(0, -H), W * 0.42, PI * 1.08, PI * 1.92, 30, Color("b88a52"), 3.0, true)
	func _process(_d: float) -> void:
		pass
	class Front extends Node2D:
		var basket
		func _draw() -> void:
			var W2: float = 230.0
			var H2: float = 120.0
			var body := PackedVector2Array()
			for p in Pot.ellipse(Vector2(0, -H2), W2 * 0.5, 26.0, 0.0, PI, 24):
				body.append(p)
			body.append(Vector2(-W2 * 0.4, 0))
			body.append(Vector2(W2 * 0.4, 0))
			body.reverse()
			var poly := PackedVector2Array([Vector2(-W2 * 0.5, -H2), Vector2(-W2 * 0.4, 0), Vector2(W2 * 0.4, 0), Vector2(W2 * 0.5, -H2)])
			var lip := Pot.ellipse(Vector2(0, -H2), W2 * 0.5, 26.0, 0.0, PI, 24)
			var shape := PackedVector2Array()
			shape.append_array(lip)
			shape.append(Vector2(-W2 * 0.4, 0))
			shape.append(Vector2(W2 * 0.4, 0))
			draw_colored_polygon(PackedVector2Array([Vector2(-W2 * 0.4 + 10, 2), Vector2(W2 * 0.4 + 30, 2), Vector2(W2 * 0.4 + 18, 12), Vector2(-W2 * 0.4, 12)]), Color(0.2, 0.1, 0.05, 0.25))
			draw_colored_polygon(shape, Color("a67a44"))
			# weave: horizontal withies and vertical stakes
			for r in 7:
				var y := -H2 + 14.0 + r * 16.0
				var half := lerpf(W2 * 0.5, W2 * 0.4, (y + H2) / H2) - 2.0
				var col := Color("c49a5e") if r % 2 == 0 else Color("8e6634")
				draw_line(Vector2(-half, y), Vector2(half, y), col, 9.0, true)
			for k in 9:
				var u := (k - 4) / 4.0
				draw_line(Vector2(u * W2 * 0.47, -H2 + 18), Vector2(u * W2 * 0.39, -2), Color(0.35, 0.22, 0.1, 0.45), 2.0, true)
			draw_colored_polygon(PackedVector2Array([Vector2(W2 * 0.12, -H2 + 18), Vector2(W2 * 0.5, -H2), Vector2(W2 * 0.4, 0), Vector2(W2 * 0.1, 0)]), Color(0.3, 0.15, 0.05, 0.22))
			draw_polyline(lip, Color("d8b07a"), 6.0, true)
			draw_polyline(lip, Color("7a5228"), 2.0, true)

## The ladybird on your fingertip as you carry it, a little above the finger
## so you can see it.
class CarriedLadybird extends Node2D:
	var t := 0.0
	func _process(delta: float) -> void:
		if visible:
			t += delta
			queue_redraw()
	func _draw() -> void:
		Plant.draw_ladybird(self, Vector2(0, -46), -PI * 0.5 + sin(t * 2.0) * 0.4, t, 1.8)
