class_name Hearth
extends Node2D
## The room beside the greenhouse: worktable, hearth, cauldron, fire, bellows,
## the wood pile and a table of empty bottles. Sits at the world origin; its
## contents are laid out from x = ox.

const REF_H := 1200.0
# layout in background pixels at 1200 high, measured from bg_hearth.jpg
const CAULDRON_AT := Vector2(1681, 643)
const FIRE_AT := Vector2(1681, 905)
const BELLOWS_AT := Vector2(1200, 915)
const PILE := Rect2(2103, 817, 322, 214)
const FIREBOX := Rect2(1360, 560, 640, 380)
const TABLE_L := Vector2(0, 817)        # x range of the worktable
const TABLE_L_Y := 683.0
const STEP := Vector2(1071, 2440)
const STEP_Y := 929.0
const TABLE_R := Vector2(2440, 2829)
const TABLE_R_Y := 701.0
const FLOOR_Y := 1116.0
const TRAPDOOR := Vector2(1260, 1128)   # down to the cellar

var g                         # the garden controller (sounds, haptics, herbs)
var ox := 0.0
var s := 1.0
var bg: Sprite2D
var post: Node2D
var cauldron: Cauldron
var fire: Fire
var bellows: Bellows
var ladle: Ladle
var bottles: Array = []
var woods: Array = []
var loops := {}
var tip_stream
var note
var mortar: Mortar
var board: Board
var notebook: NotebookProp
var glass: WaterGlass
var thermo: Instrument
var trapdoor: Sprite2D
var hydro: Instrument
var skimmer: Skimmer
var jars: Array = []                    # the steeping jars under the worktable
var skimmer_nail: Node2D
const SKIMMER_HOOK := Vector2(2150, 440)  # on the right of the chimney breast
var almanac
var dial: Dial
var crock: Crock
var crock_stream
var honey: Store
var spirit: Store
var alembic: Alembic
var store_stream
const MANTEL_Y := 226.0
var _mortar_home := Vector2.ZERO
var _mortar_grab := Vector2.ZERO
var _grind_vol := -80.0
var hiss_fx: CPUParticles2D
var _fill_vol := -80.0
var _stir_vol := -80.0
var _was_in := false
var _knock_cool := 0.0

func build(garden, x0: float, scale_k: float) -> void:
	g = garden
	ox = x0
	s = scale_k
	bg = Sprite2D.new()
	bg.texture = load("res://assets/art/bg_hearth.jpg")
	bg.centered = false
	bg.z_index = -10
	add_child(bg)
	post = Post.new()
	post.z_index = -6
	add_child(post)
	notebook = NotebookProp.new()
	notebook.z_index = 1
	add_child(notebook)
	glass = WaterGlass.new()
	glass.z_index = 1
	add_child(glass)
	glass.setup(garden)
	board = Board.new()
	board.z_index = 1
	add_child(board)
	board.chopped.connect(func(k):
		g._play("chop", -6.0 if k >= 0.0 else -10.0, randf_range(0.9, 1.1))
		g._buzz(14))
	mortar = Mortar.new()
	mortar.z_index = 3
	add_child(mortar)
	mortar.ground.connect(func(k): g._play("crunch", lerpf(-20.0, -8.0, k), randf_range(0.85, 1.15)); g._buzz(8))
	crock = Crock.new()
	crock.z_index = 1
	add_child(crock)
	cauldron = Cauldron.new()
	cauldron.z_index = 1
	add_child(cauldron)
	fire = Fire.new()
	fire.z_index = 2
	add_child(fire)
	bellows = Bellows.new()
	bellows.z_index = 2
	add_child(bellows)
	ladle = Ladle.new()
	ladle.z_index = 6
	add_child(ladle)
	var shapes := ["flask", "vial", "jar", "flask", "vial"]
	for i in shapes.size():
		var b := Bottle.new()
		b.shape = shapes[i]
		b.z_index = 3
		add_child(b)
		bottles.append(b)
		b.landed.connect(func(k): g._play("clink", lerpf(-20.0, -6.0, k), 1.0))
		b.corked.connect(func(): g._play("cork", -6.0); g._buzz(15))
		b.uncorked.connect(func(): g._play("uncork", -6.0))
	tip_stream = Props.Stream.new()
	tip_stream.z_index = 4
	add_child(tip_stream)
	crock_stream = Props.Stream.new()
	crock_stream.z_index = 4
	add_child(crock_stream)
	store_stream = Props.Stream.new()
	store_stream.z_index = 5
	add_child(store_stream)
	alembic = Alembic.new()
	alembic.z_index = -3
	add_child(alembic)
	honey = Store.new()
	honey.kind = "honey"
	honey.level = 3.0
	honey.z_index = -3
	add_child(honey)
	spirit = Store.new()
	spirit.kind = "spirit"
	spirit.level = 2.0
	spirit.z_index = -3
	add_child(spirit)
	hiss_fx = CPUParticles2D.new()
	hiss_fx.amount = 40
	hiss_fx.lifetime = 2.2
	hiss_fx.texture = Cauldron._blob(64)
	hiss_fx.emission_shape = CPUParticles2D.EMISSION_SHAPE_RECTANGLE
	hiss_fx.emission_rect_extents = Vector2(90, 10)
	hiss_fx.direction = Vector2(0, -1)
	hiss_fx.spread = 25.0
	hiss_fx.initial_velocity_min = 60.0
	hiss_fx.initial_velocity_max = 160.0
	hiss_fx.gravity = Vector2(0, -30)
	hiss_fx.scale_amount_min = 1.0
	hiss_fx.scale_amount_max = 2.6
	var hr := Gradient.new()
	hr.set_color(0, Color(1, 1, 1, 0.0))
	hr.add_point(0.15, Color(0.95, 0.95, 0.95, 0.45))
	hr.set_color(hr.get_point_count() - 1, Color(0.8, 0.8, 0.8, 0.0))
	hiss_fx.color_ramp = hr
	hiss_fx.emitting = false
	hiss_fx.z_index = 5
	add_child(hiss_fx)
	note = Props.WallNote.new()
	note.font = g.font_hand
	note.w = 350.0
	note.h = 262.0
	note.size = 29
	note.lines = ["Sage soothes, gently warmed.", "Colder and deeper, it sleeps.", "Sunwise turns the brew.", "Watch for the threads.", "Tap the ladle to taste.", "Dip a bottle to fill it."]
	note.rotation = 0.03
	note.z_index = -5
	add_child(note)
	dial = Dial.new()
	dial.brew = cauldron.brew
	dial.z_index = -4
	add_child(dial)
	cauldron.woke.connect(_on_woke)
	cauldron.reaction.connect(_on_reaction)
	cauldron.slept.connect(func(_v): g._play("sleep", -12.0))
	cauldron.splashed.connect(func(k): g._play("plop", lerpf(-12.0, -2.0, k), lerpf(1.2, 0.85, k)); g._buzz(int(20 + 30 * k)))
	fire.crackled.connect(func(k): g._play("crackle%d" % (randi() % 3 + 1), lerpf(-22.0, -6.0, k)))
	bellows.puffed.connect(_on_puff)
	bellows.filled.connect(func(): g._play("creak", -18.0))
	ladle.picked_up.connect(func(): g._play("knock", -14.0, 1.2); g._buzz(10))
	ladle.set_down.connect(func(): g._play("knock", -8.0); g._buzz(18))
	for n in ["fire_loop", "simmer_loop", "boil_loop", "gurgle_loop", "swish_loop", "grind_loop"]:
		var p := AudioStreamPlayer.new()
		var st: AudioStreamOggVorbis = load("res://assets/audio/%s.ogg" % n)
		st.loop = true
		p.stream = st
		p.volume_db = -80.0
		add_child(p)
		p.play()
		loops[n] = p
	# E.W.'s instruments, on nails on the chimney breast once they come home
	trapdoor = Sprite2D.new()
	trapdoor.texture = load("res://assets/art/trapdoor.png")
	trapdoor.z_index = -9
	add_child(trapdoor)
	thermo = Instrument.new()
	thermo.setup("thermometer", cauldron)
	thermo.z_index = 2
	add_child(thermo)
	hydro = Instrument.new()
	hydro.setup("hydrometer", cauldron)
	hydro.z_index = 2
	add_child(hydro)
	skimmer_nail = Props.Nail.new()
	skimmer_nail.z_index = -5
	add_child(skimmer_nail)
	skimmer = Skimmer.new()
	skimmer.setup(cauldron)
	skimmer.z_index = 2
	add_child(skimmer)
	skimmer.dipped.connect(func(): g._play("plop", -18.0, 1.5))
	for i in 2:
		var j := SteepJar.new()
		j.z_index = 2
		add_child(j)
		jars.append(j)
		j.shook.connect(func(): g._play("splash", -16.0, 1.5); g._buzz(25))
		j.spilled.connect(func(): g._play("plop", -12.0, 1.3))
	skimmer.emptied.connect(_on_skimmed)
	layout(x0, scale_k)

func at(p: Vector2) -> Vector2:
	return Vector2(ox, 0) + p * s

func width() -> float:
	return bg.texture.get_width() * s

func layout(x0: float, scale_k: float) -> void:
	ox = x0
	s = scale_k
	bg.position = Vector2(ox, 0)
	bg.scale = Vector2.ONE * s
	post.position = Vector2(ox, 0)
	post.scale = Vector2.ONE * s
	if almanac == null:
		almanac = Props.Almanac.new()
		almanac.g = g
		almanac.font = g.font_hand
		almanac.rotation = -0.035
		add_child(almanac)
	almanac.position = at(Vector2(445, 392))
	almanac.scale = Vector2.ONE * s
	notebook.position = at(Vector2(150, 664))
	glass.position = at(Vector2(185, 630))
	glass.scale = Vector2.ONE * s
	notebook.scale = Vector2.ONE * s
	board.position = at(Vector2(610, 640))
	board.scale = Vector2.ONE * s * 0.52
	mortar.scale = Vector2.ONE * s * 0.4
	_mortar_home = at(Vector2(360, 692)) - Vector2(0, Mortar.TEX.y * 0.5 * 0.4 * s)
	if mortar.resting and not mortar.held:
		mortar.position = _mortar_home
	mortar.surface = g._tool_surface_y
	note.position = at(Vector2(2440, 330))
	dial.position = at(Vector2(1205, 520))
	if trapdoor:
		trapdoor.position = at(TRAPDOOR)
		trapdoor.scale = Vector2.ONE * s
	for ins in [thermo, hydro]:
		if ins == null:
			continue
		ins.scale = Vector2.ONE * s
		ins.rest_pos = at(Vector2(1148.0 if ins.kind == "thermometer" else 1262.0, 612.0))
		if not ins.held and not ins.in_pot:
			ins.position = ins.rest_pos
	for i in jars.size():
		var j: SteepJar = jars[i]
		j.scale = Vector2.ONE * s * SteepJar.SCALE
		j.home = at(Vector2(230.0 + i * 175.0, FLOOR_Y - 4.0))
		if not j.held:
			j.position = j.home
	if skimmer:
		skimmer_nail.position = at(SKIMMER_HOOK + Vector2(12, 9))
		skimmer_nail.scale = Vector2.ONE * s
		skimmer.scale = Vector2.ONE * s * Skimmer.SCALE
		skimmer.rest_pos = at(SKIMMER_HOOK) + Vector2(0, (Skimmer.DISH.y - Skimmer.HOOK.y) * Skimmer.SCALE * s)
		if not skimmer.held:
			skimmer.position = skimmer.rest_pos
	crock.position = at(Vector2(868, FLOOR_Y - 8))
	alembic.position = at(Vector2(2190, MANTEL_Y))
	alembic.scale = Vector2.ONE * s
	for st in [honey, spirit]:
		st.scale = Vector2.ONE * s
		var x: float = 1600.0 if st.kind == "honey" else 1770.0
		st.rest_pos = at(Vector2(x, MANTEL_Y)) - Vector2(0, st.size().y * 0.5 * s)
		if not st.held:
			st.position = st.rest_pos
	crock.scale = Vector2.ONE * s * 0.4
	dial.scale = Vector2.ONE * s
	note.scale = Vector2.ONE * s
	cauldron.position = at(CAULDRON_AT)
	cauldron.scale = Vector2.ONE * s
	fire.position = at(FIRE_AT)
	fire.scale = Vector2.ONE * s
	bellows.position = at(BELLOWS_AT)
	bellows.scale = Vector2.ONE * s * 0.78
	bellows.rotation = -0.06
	ladle.scale = Vector2.ONE * s * 0.62
	ladle.rest_pos = cauldron.position + (cauldron.liquid_center() + Vector2(cauldron.liquid_radii().x * 0.45, -4)) * s
	ladle.rest_rot = 0.18
	if not ladle.held:
		ladle.position = ladle.rest_pos
		ladle.rotation = ladle.rest_rot
	for i in bottles.size():
		var b: Bottle = bottles[i]
		b.scale = Vector2.ONE * s * 0.9
		b.surface = g._surface_y
		if b.resting and not b.has_meta("placed"):
			b.position = table_pos(i)
			b.set_meta("placed", true)

## y of whatever surface a loose thing would come to rest on at world x.
func surface_y(x: float) -> float:
	var lx := (x - ox) / s
	if lx < TABLE_L.y:
		return TABLE_L_Y * s
	if lx < STEP.x:
		return FLOOR_Y * s
	if lx < STEP.y:
		return STEP_Y * s
	return TABLE_R_Y * s

func in_room(x: float) -> bool:
	return x >= ox

# ---------------------------------------------------------------- touches
## Try to take a new touch at world point wp. Fills t and returns true if claimed.
func claim(t: Dictionary, wp: Vector2) -> bool:
	var gp := to_global(wp)
	if mortar.pestle_hit(gp):
		t.role = "pestle"
		mortar.grab_pestle(gp)
		g._play("knock", -18.0, 0.7)
		return true
	if mortar.body_hit(gp):
		t.role = "mortar"
		_mortar_grab = mortar.position - wp
		mortar.held = true
		mortar.resting = false
		mortar.z_index = 6
		g._play("knock", -14.0, 0.6)
		return true
	if glass.hit(gp):
		t.role = "glass"
		return true
	if trapdoor_hit(gp):
		t.role = "trapdoor"
		return true
	if almanac and almanac.hit(gp):
		t.role = "almanac"
		return true
	# on their nails (in the pot they come after the ladle, below)
	if _claim_instrument(t, gp, false):
		return true
	for k in range(jars.size() - 1, -1, -1):
		var j: SteepJar = jars[k]
		if not j.held and j.hit(gp):
			t.role = "steep_jar"
			t.obj = j
			t.start_gp = gp
			j.grab(gp)
			g._play("clink", -16.0, 0.7)
			return true
	if not skimmer.held and skimmer.hit(gp):
		t.role = "skimmer"
		skimmer.grab(gp)
		g._play("clink", -16.0, 0.8)
		return true
	if notebook.hit(gp):
		t.role = "notebook"
		return true
	if alembic.lamp_hit(gp):
		t.role = "alembic_lamp"
		return true
	if alembic.owned and alembic.vol_out > 0.01 and alembic.jar.in_mouth(gp):
		t.role = "jar_taste"
		return true
	for st in [honey, spirit]:
		if not st.held and st.hit(gp):
			t.role = "store"
			t.obj = st
			st.grab(gp)
			g._play("knock", -16.0, 1.4 if st.kind == "spirit" else 1.0)
			return true
	if not ladle.held and ladle.hit(gp):
		t.role = "ladle"
		ladle.grab(gp)
		return true
	if _claim_instrument(t, gp, true):
		return true
	for k in range(bottles.size() - 1, -1, -1):
		var b: Bottle = bottles[k]
		if not b.held and b.hit(gp):
			t.role = "bottle"
			t.obj = b
			t.grab_d = b.position - wp
			b.grab(gp)
			g._play("clink", -16.0, 1.3)
			return true
	for w in woods:
		if not w.held and w.hit(gp):
			t.role = "wood"
			t.obj = w
			w.held = true
			w.resting = false
			return true
	if bellows.hit(gp):
		t.role = "bellows"
		bellows.grab(gp)
		return true
	if crock.vol > 0.03 and crock.in_opening(gp):
		t.role = "crock_taste"
		return true
	if crock.body_hit(gp):
		t.role = "crock"
		t.start_wp = wp
		g._play("knock", -16.0, 0.75)
		return true
	var lp := (wp - Vector2(ox, 0)) / s
	if PILE.has_point(lp):
		var w := spawn_wood(wp)
		w.held = true
		w.resting = false
		t.role = "wood"
		t.obj = w
		g._play("thunk", -14.0, 1.1)
		g._buzz(15)
		return true
	# the pot body itself: rock it to tip the brew out
	var cl := cauldron.to_local(gp)
	if absf(cl.x) < 300.0 and cl.y > cauldron.open_center().y + cauldron.open_radii().y * 0.7 and cl.y < 257.0:
		t.role = "cauldron"
		t.start_wp = wp
		return true
	return false

## Where the i-th bottle stands on the side table.
func table_pos(i: int) -> Vector2:
	# five fit along the table; more crowd in between them
	var x := 2480.0 + (i % 5) * 66.0 + (33.0 if i >= 5 else 0.0)
	return at(Vector2(x, TABLE_R_Y + 4))

## A new empty bottle, bought at the counter, appears on the side table.
func add_bottle() -> Bottle:
	var shapes := ["flask", "vial", "jar"]
	var b := Bottle.new()
	b.shape = shapes[bottles.size() % 3]
	b.z_index = 3
	add_child(b)
	bottles.append(b)
	b.landed.connect(func(k): g._play("clink", lerpf(-20.0, -6.0, k), 1.0))
	b.corked.connect(func(): g._play("cork", -6.0); g._buzz(15))
	b.uncorked.connect(func(): g._play("uncork", -6.0))
	b.scale = Vector2.ONE * s * 0.9
	b.surface = g._surface_y
	b.position = table_pos(bottles.size() - 1)
	b.set_meta("placed", true)
	return b

## Under the pot, in among the flames, where a leaf can be thrown to see
## how it burns.
const FLAMES := Rect2(1470, 800, 470, 170)

func in_flames(gp: Vector2) -> bool:
	return fire.intensity > 0.08 and FLAMES.has_point((to_local(gp) - Vector2(ox, 0)) / s)

func flames_global() -> Vector2:
	return to_global(at(FLAMES.get_center()))

func spawn_wood(wp: Vector2) -> Firewood:
	var w := Firewood.new()
	w.surface = g._surface_y
	w.z_index = 5
	add_child(w)
	w.position = wp
	w.resting = true
	w.landed.connect(func(k): g._play("thunk", lerpf(-18.0, -4.0, k), 0.8))
	woods.append(w)
	return w

func move(t: Dictionary, wp: Vector2) -> void:
	var gp := to_global(wp)
	match t.role:
		"ladle":
			ladle.drag(gp)
		"bottle":
			var b: Bottle = t.obj
			b.position = wp + Vector2(0, 40)
		"wood":
			var w: Firewood = t.obj
			w.position = wp
			w.rotation = lerp_angle(w.rotation, -0.15, 0.2)
		"bellows":
			bellows.drag(gp)
		"cauldron":
			var dx: float = wp.x - t.start_wp.x
			cauldron.tip_angle = clampf(dx * 0.0016, -0.55, 0.55)
		"store":
			(t.obj as Store).drag(gp)
		"instrument":
			(t.obj as Instrument).drag(gp)
		"skimmer":
			skimmer.drag(gp)
		"steep_jar":
			(t.obj as SteepJar).drag(gp)
		"crock":
			var dx2: float = wp.x - t.start_wp.x
			crock.tip_angle = clampf(dx2 * 0.0022, -0.7, 0.7)
		"pestle":
			mortar.drag_pestle(gp)
		"mortar":
			mortar.position = wp + _mortar_grab

func up(t: Dictionary, wp: Vector2, vel: Vector2) -> void:
	match t.role:
		"ladle":
			if t.time < 0.3 and (t.pos - t.start).length() < 24.0:
				_taste()
			else:
				ladle.release()
		"pestle":
			mortar.release_pestle()
		"mortar":
			mortar.held = false
			mortar.z_index = 3
			if cauldron.above(mortar.to_global(mortar.open_center())):
				_tip_mortar()
			else:
				mortar.vel = Vector2.ZERO
		"notebook":
			if (t.pos - t.start).length() < 24.0:
				g.paper.open_book()
				g._play("wicker", -14.0, 1.6)
		"glass":
			if (t.pos - t.start).length() < 24.0 and not t.get("canceled", false):
				glass.empty()
		"trapdoor":
			if (t.pos - t.start).length() < 30.0 and not t.get("canceled", false):
				g.go_down()
		"almanac":
			if (t.pos - t.start).length() < 30.0 and not t.get("canceled", false):
				g.paper.open_almanac(almanac, g.day)
				g._play("page", -10.0, 1.1)
		"instrument":
			var ins: Instrument = t.obj
			if ins.release():
				g._play("plop", -12.0, 1.6)
			else:
				g._play("clink", -14.0, 1.2)
				if cauldron.in_opening(to_global(wp)) and cauldron.brew.water <= 0.12:
					g.senses.say(["Nothing in the pot to try it in."], 3.0)
		"steep_jar":
			var j: SteepJar = t.obj
			var tapped: bool = t.time < 0.35 and (t.pos - t.start).length() < 24.0 and not t.get("canceled", false)
			if tapped:
				j.release()
				if j.on_label(t.start_gp):
					g.paper.open_label(j)
				elif j.on_cork(t.start_gp):
					j.toggle_cork()
					g._play("cork" if j.corked else "uncork", -8.0)
					g._buzz(12)
				else:
					g._play("clink", -16.0, 0.7)
			# only an open jar is tipped out: a corked one is being shaken
			elif g.pail.visible and not g.pail.held and not j.corked and not j.is_empty() and not t.get("canceled", false) \
					and (g.pail.above(j.mouth_global(), 1.0) or g.pail.in_opening(j.mouth_global())):
				_jar_to_pail(j)
				j.release()
			else:
				j.release()
		"skimmer":
			var dg := skimmer.dish_global()
			skimmer.release(g.pail.visible and (g.pail.above(dg) or g.pail.in_opening(dg)))
		"bottle":
			var b: Bottle = t.obj
			b.release()
			var tapped: bool = t.time < 0.35 and (t.pos - t.start).length() < 24.0
			if t.get("canceled", false):
				pass
			elif g.shop.over_visitor(b.to_global(Vector2(0, -60))):
				g.shop.offer(b)
			elif tapped:
				g.paper.open_label(b)
			elif g.shop.over_post(b.global_position):
				g.shop.post_offer(b)
		"wood":
			var w: Firewood = t.obj
			w.held = false
			var lp := (wp - Vector2(ox, 0)) / s
			if FIREBOX.has_point(lp):
				fire.add_log()
				woods.erase(w)
				w.queue_free()
				g._play("logdrop", -2.0)
				g._buzz(40)
			elif g.stove.catches(w.global_position):
				g.stove.add_log()
				woods.erase(w)
				w.queue_free()
				g._play("logdrop", -8.0, 1.2)
				g._play("crackle2", -14.0)
				g._buzz(30)
			else:
				w.vel = vel.limit_length(1400.0)
				w.spin = clampf(vel.x * 0.003, -5.0, 5.0)
		"bellows":
			bellows.release()
		"cauldron":
			var tw := cauldron.create_tween().set_trans(Tween.TRANS_ELASTIC).set_ease(Tween.EASE_OUT)
			tw.tween_property(cauldron, "tip_angle", 0.0, 0.9)
			g._play("knock", -10.0, 0.6)
		"store":
			(t.obj as Store).release()
		"alembic_lamp":
			if t.time < 0.5 and (t.pos - t.start).length() < 24.0:
				alembic.light()
				g._play("crackle2", -10.0, 1.4)
				g._buzz(15)
		"jar_taste":
			if t.time < 0.4 and (t.pos - t.start).length() < 24.0:
				g._play("sip", -8.0, 1.25)
				g.senses.taste_snapshot(alembic.content_out, ["Clear and sharp, like rain on stone."])
				g._buzz(15)
		"crock_taste":
			if t.time < 0.4 and (t.pos - t.start).length() < 24.0:
				g._play("sip", -8.0, 1.15)
				g.senses.taste_snapshot(crock.snapshot(), crock.taste_notes())
				g._buzz(15)
		"crock":
			var tw2 := crock.create_tween().set_trans(Tween.TRANS_BOUNCE).set_ease(Tween.EASE_OUT)
			tw2.tween_property(crock, "tip_angle", 0.0, 0.5)
			g._play("knock", -12.0, 0.7)

# ---------------------------------------------------------------- loop
func _process(delta: float) -> void:
	cauldron.fire = fire.intensity
	var nc: Color = g.night.color
	fire.dark = clampf(1.0 - (nc.r + nc.g + nc.b) / 3.0 * 1.15, 0.0, 1.0) * 1.6
	var b: Brew = cauldron.brew
	# the ladle in the brew
	var in_liq := cauldron.in_liquid(ladle.bowl_global())
	ladle.set_dip(cauldron, cauldron.in_opening(ladle.bowl_global()))
	var stir_v := 0.0
	if ladle.held and in_liq:
		cauldron.stir(ladle.bowl_global(), ladle.vel, delta)
		stir_v = clampf(ladle.vel.length() / 900.0, 0.0, 1.0)
		# knocks against the wall when swept hard to the edge
		var d := cauldron.to_disk(cauldron.to_local(ladle.bowl_global()))
		_knock_cool -= delta
		if d.length() > 0.88 and ladle.vel.length() > 500.0 and _knock_cool <= 0.0:
			_knock_cool = 0.25
			g._play("knock", -12.0, randf_range(0.9, 1.15))
			g._buzz(12)
	if skimmer.in_brew:
		stir_v = maxf(stir_v, clampf(skimmer.vel.length() / 1600.0, 0.0, 0.5))
	if in_liq != _was_in and ladle.held:
		g._play("plop", -16.0, 1.4)
	_was_in = in_liq
	_stir_vol = lerpf(_stir_vol, lerpf(-40.0, -8.0, stir_v) if stir_v > 0.02 else -80.0, clampf(delta * 8.0, 0.0, 1.0))
	Snd.set_vol(loops.swish_loop, _stir_vol)
	var gs := clampf(mortar.speed() / 700.0, 0.0, 1.0) if (mortar.pestle_held and not mortar.items.is_empty()) else 0.0
	_grind_vol = lerpf(_grind_vol, lerpf(-36.0, -8.0, gs) if gs > 0.03 else -80.0, clampf(delta * 8.0, 0.0, 1.0))
	Snd.set_vol(loops.grind_loop, _grind_vol)
	# bottles dipped in the brew fill; lifted out full, they cork themselves
	var filling := false
	for bt in bottles:
		var bo: Bottle = bt
		var over := bo.held and cauldron.in_opening(bo.to_global(Vector2(0, -60)))
		# an empty bottle held in the crock's mouth dips to draw some off
		var grip := bo.global_position + Vector2(0, -60.0 * bo.global_scale.y)
		# the still's catching jar: an empty bottle dipped in it takes what came over
		var over_j := bo.held and not over and alembic.owned and alembic.jar.in_mouth(grip) and (bo.level < 0.05 or bo.has_meta("jar_dip"))
		if over_j:
			bo.set_meta("jar_dip", true)
			bo.set_meta("from_crock", true)
			bo.want_dip = true
			bo.dip_tilt = 0.5
			Dip.apply(bo.mat, cauldron, false)
			if bo.level < 1.0 and alembic.vol_out > 0.01:
				var jsnap := alembic.content_out.duplicate(true)
				var jgot := alembic.take(minf(delta * 0.6, 1.0 - bo.level))
				if jgot > 0.0:
					bo.fill(jsnap, jgot)
					filling = true
			continue
		elif bo.has_meta("jar_dip"):
			bo.remove_meta("jar_dip")
		# a steeping jar, uncorked: an empty bottle in its mouth draws the tincture off
		var jar_d: SteepJar = null
		if bo.held and not over:
			for jv in jars:
				var jj: SteepJar = jv
				if not jj.corked and not jj.held and jj.in_mouth(grip) and (bo.level < 0.05 or (bo.has_meta("steep_dip") and bo.get_meta("steep_dip") == jj)):
					jar_d = jj
					break
		if jar_d != null:
			bo.set_meta("steep_dip", jar_d)
			bo.set_meta("from_crock", true)
			bo.want_dip = true
			bo.dip_tilt = 0.5
			Dip.apply(bo.mat, cauldron, false)
			if bo.level < 1.0 and jar_d.liquid() > 0.01:
				var jsn := jar_d.snapshot()
				var jgot := jar_d.take(minf(delta * 0.5, 1.0 - bo.level))
				if jgot > 0.0:
					bo.fill(jsn, jgot)
					filling = true
			continue
		elif bo.has_meta("steep_dip"):
			bo.remove_meta("steep_dip")
		# (once it has started drawing, it keeps on until it is lifted out)
		var over_k := bo.held and not over and crock.in_mouth(grip) and (bo.level < 0.05 or bo.has_meta("crock_dip"))
		if over_k:
			bo.set_meta("crock_dip", true)
			bo.set_meta("from_crock", true)
		elif bo.has_meta("crock_dip"):
			bo.remove_meta("crock_dip")
		# what was just drawn off doesn't pour straight back in
		if bo.has_meta("from_crock") and not over_k and (not bo.held or not crock.above(grip, 1.6)):
			bo.remove_meta("from_crock")
		bo.want_dip = over or over_k
		bo.dip_tilt = 0.75 if over_k else 1.9
		if over_k or (bo.held and not over and crock.in_mouth(bo.mouth_global())):
			crock.dip(bo.mat, true)
			if over_k:
				# down in the mouth far enough to reach the brew
				if bo.level < 1.0 and crock.vol > 0.03 and crock.reaches(grip):
					var snap := crock.snapshot()
					var got := crock.take(minf(delta * 0.6, 1.0 - bo.level))
					if got > 0.0:
						bo.fill(snap, got)
						filling = true
			continue
		var inside := cauldron.in_opening(bo.mouth_global()) and (bo.held or over)
		Dip.apply(bo.mat, cauldron, inside)
		if bo.held:
			var under := (cauldron.in_liquid(bo.mouth_global()) or (over and cauldron.in_liquid(bo.to_global(Vector2(0, -40))))) and b.water > 0.04
			if under and bo.level < 1.0:
				var amt := minf(delta * 0.6, 1.0 - bo.level)
				var taken := cauldron.fill_from(amt * 0.1)
				if taken > 0.0:
					bo.fill(b.snapshot(), amt)
					filling = true
					if randf() < delta * 8.0:
						cauldron.bubbles.ripple(cauldron.to_disk(cauldron.to_local(bo.mouth_global())), 0.8)
			if not over and bo.level > 0.95 and not bo.cork:
				bo.do_cork()
	_fill_vol = lerpf(_fill_vol, -10.0 if filling else -80.0, clampf(delta * 10.0, 0.0, 1.0))
	Snd.set_vol(loops.gurgle_loop, _fill_vol)
	# tipping the pot out onto the fire
	var tipping := absf(cauldron.tip_angle) > 0.38 and b.water > 0.02
	if tipping:
		var side := signf(cauldron.tip_angle)
		var lip := cauldron.to_global(cauldron.open_center() + Vector2(cauldron.open_radii().x * side * 0.95, 0))
		tip_stream.col = b.color()
		tip_stream.set_pour(to_local(lip), Vector2(side * 120.0, -30.0), 1500.0, true, delta)
		tip_stream.land_y = fire.position.y - 10.0
	else:
		tip_stream.set_pour(tip_stream.p0, tip_stream.v0, 1500.0, false, delta)
	hiss_fx.position = fire.position + Vector2(0, -40)
	hiss_fx.emitting = tipping
	if absf(cauldron.tip_angle) > 0.38 and b.water > 0.0:
		b.take(delta * 0.5)
		fire.embers = maxf(0.0, fire.embers - delta * 0.2)
		fire.fuel = maxf(0.0, fire.fuel - delta * 0.3)
		if not cauldron.has_meta("hissing"):
			cauldron.set_meta("hissing", true)
			g._play("hiss", -2.0)
			g._buzz(60)
		if b.water <= 0.02:
			cauldron.empty_out()
	elif cauldron.has_meta("hissing") and absf(cauldron.tip_angle) < 0.2:
		cauldron.remove_meta("hissing")
	# honey and spirit, held still over the pot, pour in
	var sp_any := false
	for stv in [honey, spirit]:
		var st: Store = stv
		var over_pot := st.held and cauldron.above(st.global_position) and b.water > 0.03
		# or over the open mouth of a steeping jar with room in it
		var jar_to: SteepJar = null
		if st.held and not over_pot:
			for jv in jars:
				var jj: SteepJar = jv
				if not jj.corked and not jj.held and jj.liquid() < SteepJar.CAP - 0.01 and jj.above(st.global_position):
					jar_to = jj
					break
		var over_any := over_pot or jar_to != null
		if over_any and st.speed < 160.0:
			st.still += delta
		elif not over_any:
			st.still = 0.0
		st.want_pour = over_any and st.still > 0.3
		if st.pouring and over_any:
			var amt := minf(st.level, delta * st.rate())
			var sm := st.mouth_global()
			if jar_to != null:
				var got: float = jar_to.add_honey(amt * JAR_POUR) if st.kind == "honey" else jar_to.add_spirit(amt * JAR_POUR)
				st.level -= got / JAR_POUR
				store_stream.land_y = to_local(jar_to.surface_global()).y
			else:
				st.level -= amt
				if st.kind == "honey":
					b.add_honey(amt * 0.1)
				else:
					b.add_spirit(amt * 0.1)
				store_stream.land_y = to_local(cauldron.to_global(cauldron.liquid_center())).y
				if randf() < delta * 6.0:
					cauldron.bubbles.ripple(cauldron.to_disk(cauldron.to_local(sm + Vector2(0, 60))), 0.5)
			sp_any = true
			store_stream.col = st.colour()
			store_stream.set_pour(to_local(sm), Vector2(-60.0, 10.0) * s, 1500.0, true, delta)
	if not sp_any:
		store_stream.set_pour(store_stream.p0, store_stream.v0, 1500.0, false, delta)
	else:
		g._potion_pouring = true
	# tipping the crock out onto the floor
	var ktip := absf(crock.tip_angle) > 0.4 and crock.vol > 0.02
	if ktip:
		var ks := signf(crock.tip_angle)
		var klip := crock.to_global(crock.open_center() + Vector2(Crock.OPEN_R.x * ks * 0.95, 0))
		crock_stream.col = crock.color()
		crock_stream.set_pour(to_local(klip), Vector2(ks * 90.0, -20.0), 1500.0, true, delta)
		crock_stream.land_y = FLOOR_Y * s
		crock.take(delta * 0.7)
		if not crock.has_meta("spilling"):
			crock.set_meta("spilling", true)
			g._play("plop", -6.0, 0.7)
			g._buzz(30)
	else:
		crock_stream.set_pour(crock_stream.p0, crock_stream.v0, 1500.0, false, delta)
		if crock.has_meta("spilling") and absf(crock.tip_angle) < 0.2:
			crock.remove_meta("spilling")
	# loops follow the fire and the heat
	var fi := fire.intensity
	Snd.set_vol(loops.fire_loop, lerpf(-60.0, -8.0, clampf(fi, 0.0, 1.0)) if fi > 0.02 else -80.0)
	var temp := b.temp if b.water > 0.03 else 0.0
	Snd.set_vol(loops.simmer_loop, lerpf(-50.0, -10.0, smoothstep(0.5, 0.85, temp)) if temp > 0.5 else -80.0)
	Snd.set_vol(loops.boil_loop, lerpf(-50.0, -6.0, smoothstep(0.85, 1.0, temp)) if temp > 0.85 else -80.0)

## Store measures to jar measures: a full jar takes about 1.8 of a store.
const JAR_POUR := 0.5

## Honey or spirit left with a thank-you note.
func _claim_instrument(t: Dictionary, gp: Vector2, in_pot: bool) -> bool:
	for ins in [hydro, thermo]:
		if ins.in_pot == in_pot and not ins.held and ins.hit(gp):
			t.role = "instrument"
			t.obj = ins
			ins.grab(gp)
			g._play("clink", -16.0, 1.5)
			return true
	return false

## A steeping jar over the pail at the shoulder: wherever a herb let go would drop in.
func jar_catching(gp: Vector2) -> SteepJar:
	for j in jars:
		if not j.held and j.catches(gp):
			return j
	return null

## Tipped out into the scrap pail, herbs and all.
func _jar_to_pail(j: SteepJar) -> void:
	var liq := j.liquid()
	# whatever harm was in the herbs goes in with them, steeped out or not
	var bn := 0.0
	var pcs := j.empty_out()
	for pc in pcs:
		var row: Dictionary = Brew.TABLE.get(pc.species, {})
		var parts: Array = {"leaf": ["leaf"], "flower": ["flower"], "sprig": ["leaf", "flower", "stem"], "plant": ["leaf", "flower", "stem", "root"]}.get(pc.kind, ["leaf"])
		var b0 := 0.0
		for part in parts:
			b0 += row.get(part, {}).get("bane", 0.0)
		b0 /= parts.size()
		bn += (b0 * pc.prep.get("bane_k", 1.0) + pc.prep.get("taint", 0.0)) * 0.04
	g.pail._add(0.04 * pcs.size() + liq * 0.1, bn)
	g._play("splash", -8.0, 0.9)
	g._buzz(30)

## The skimmer let go: what it carried is flicked into the fire, or the pail.
func _on_skimmed(into_pail: bool, amount: float) -> void:
	if into_pail:
		g.pail._add(amount * 0.5, 0.0)
		g._play("plop", -12.0, 1.3)
	elif fire.intensity > 0.05:
		g._play("hiss", -18.0, 1.7)
	else:
		g._play("knock", -16.0, 1.3)
	g._buzz(10)

func trapdoor_hit(gp: Vector2) -> bool:
	if trapdoor == null:
		return false
	var lp := trapdoor.to_local(gp)
	var sz := trapdoor.texture.get_size()
	return absf(lp.x) < sz.x * 0.42 and absf(lp.y) < sz.y * 0.36

## One of E.W.'s instruments, back on its nail.
func give_tool(kind: String) -> void:
	var ins: Instrument = thermo if kind == "thermometer" else hydro
	if ins == null or ins.owned:
		return
	ins.owned = true
	ins.in_pot = false
	ins.position = ins.rest_pos
	g._play("clink", -8.0, 1.3)

func has_tool(kind: String) -> bool:
	var ins: Instrument = thermo if kind == "thermometer" else hydro
	return ins != null and ins.owned

func tools_to_save() -> Dictionary:
	var out := {}
	for ins in [thermo, hydro]:
		out[ins.kind] = {"owned": ins.owned, "in_pot": ins.in_pot and not ins.held}
	return out

func tools_restore(d: Dictionary) -> void:
	for ins in [thermo, hydro]:
		var v: Dictionary = d.get(ins.kind, {})
		ins.owned = v.get("owned", false)
		ins.in_pot = ins.owned and v.get("in_pot", false)
		ins.z_index = 4 if ins.in_pot else 2
		if not ins.in_pot:
			ins.position = ins.rest_pos

func gift_stores(d: Dictionary) -> void:
	for k in d:
		var st: Store = honey if k == "honey" else spirit
		st.level = minf(Store.MAX, st.level + float(d[k]))
		st.bounce()
	g._play("clink", -8.0, 0.9)

## A quick tap on the ladle: lift a little to your lips and taste.
func _taste() -> void:
	ladle.held = false
	var tw := create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	tw.tween_property(ladle, "position", ladle.position + Vector2(-40, -220) * s, 0.35)
	tw.parallel().tween_property(ladle, "rotation", -0.6, 0.35)
	tw.tween_callback(func():
		g._play("sip", -4.0)
		g.senses.taste(cauldron.brew)
		g._buzz(20))
	tw.tween_interval(0.5)
	tw.tween_property(ladle, "position", ladle.rest_pos, 0.45)
	tw.parallel().tween_property(ladle, "rotation", ladle.rest_rot, 0.45)

func _tip_mortar() -> void:
	mortar.resting = true
	var side := -1.0 if mortar.position.x > cauldron.position.x else 1.0
	var tw := create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	tw.tween_property(mortar, "rotation", 1.25 * side, 0.35)
	tw.tween_callback(func():
		for h in mortar.take_all():
			h.modulate = Color.WHITE
			cauldron.drop_in(h)
		g._play("plop", -4.0, 0.8))
	tw.tween_interval(0.3)
	tw.tween_property(mortar, "rotation", 0.0, 0.3)
	tw.tween_property(mortar, "position", _mortar_home, 0.5)
	tw.tween_callback(func():
		mortar.resting = true
		g._play("knock", -10.0, 0.6))

func _on_reaction(kind: String) -> void:
	match kind:
		"fizz":
			g._play("fizz", -4.0)
			g._buzz(40)
		"curdle":
			g._play("plop", -6.0, 0.6)
			g._buzz(30)
		"flash":
			g._play("wake", -4.0, 2.0)
			g._buzz(60)
		"smoke":
			g._play("hiss", -14.0, 1.3)
		"flare":
			g._play("whoosh", -2.0, 0.7)
			g._buzz(80)
			fire.blow(0.6)

func _on_woke(v: String) -> void:
	var pitch: float = {"soothing": 1.0, "sleep": 0.84, "cleansing": 1.26, "courage": 1.12, "binding": 0.94, "clarity": 1.5, "warming": 1.06, "vigour": 1.19}.get(v, 1.0)
	g._play("wake", -2.0, pitch)
	g._buzz(70)
	# time slows for a beat
	Engine.time_scale = 0.35
	var tw := get_tree().create_tween().set_ignore_time_scale(true)
	tw.tween_interval(0.35)
	tw.tween_method(func(x): Engine.time_scale = x, 0.35, 1.0, 0.6)

func _on_puff(k: float) -> void:
	fire.blow(k * 0.22)
	g._play("whoosh", lerpf(-18.0, -6.0, k), randf_range(0.9, 1.1))
	g._buzz(int(10 + 20 * k))

class Post extends Node2D:
	## The timber post and wall end between greenhouse and hearth room.
	func _draw() -> void:
		var h := 1200.0
		draw_rect(Rect2(-60, 0, 120, h), Color("3a2a1e"))
		draw_rect(Rect2(-60, 0, 22, h), Color("4e3a28"))
		draw_rect(Rect2(30, 0, 30, h), Color("2a1e15"))
		for i in 7:
			var y := 90.0 + i * 160.0
			draw_line(Vector2(-50, y), Vector2(48, y + 12), Color(0.15, 0.1, 0.06, 0.6), 2.0, true)
		# soft shadows cast on both walls
		for k in 10:
			var a := 0.16 * (1.0 - k / 10.0)
			draw_rect(Rect2(60 + k * 6, 0, 6, h), Color(0, 0, 0, a))
			draw_rect(Rect2(-66 - k * 6, 0, 6, h), Color(0, 0, 0, a * 0.7))

class NotebookProp extends Node2D:
	## Your notebook, lying closed on the worktable. Tap to open; drop a herb
	## on it to press it between the pages.
	func hit(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return Rect2(-120, -70, 240, 120).has_point(lp)
	func catches(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return Rect2(-130, -200, 260, 260).has_point(lp)
	## Right over the cover itself (this wins over the glass on the sill above).
	func over_cover(gp: Vector2) -> bool:
		var lp := to_local(gp)
		return Rect2(-135, -40, 270, 90).has_point(lp)
	const TEX := preload("res://assets/art/notebook.png")
	func _draw() -> void:
		var w := 250.0
		var h := w * TEX.get_height() / TEX.get_width()
		draw_colored_polygon(Pot.ellipse(Vector2(8, 34), w * 0.5, 9), Color(0, 0, 0, 0.22))
		draw_texture_rect(TEX, Rect2(-w * 0.5, 38.0 - h, w, h), false)

class Dial extends Node2D:
	## The previous herbalist's temperament dial, screwed to the chimney
	## breast. The needle points the way the brew leans: hot to the right,
	## wet up, cold left, dry down. It was never quite true.
	const R := 74.0
	const SCALE_R := 3.2
	const MISCAL := 0.28             # radians the old thing reads off
	var brew: Brew
	var _ang := 0.0
	var _len := 0.0
	var t := 0.0
	var trail: Array = []          # where the needle's tip has lately been: a faint scratch
	var _trail_t := 0.0
	func _process(delta: float) -> void:
		t += delta
		if brew == null:
			return
		# the tip drags a little on the dial face and leaves a fading mark
		_trail_t -= delta
		if _trail_t <= 0.0:
			_trail_t = 0.5
			var tp := Vector2(cos(_ang), -sin(_ang)) * maxf(8.0, _len * (R - 8.0))
			if trail.is_empty() or (trail[trail.size() - 1] as Vector2).distance_to(tp) > 0.8:
				trail.append(tp)
				if trail.size() > 80:
					trail.pop_front()
		var p: Vector2 = brew.point if brew.water > 0.03 and brew.conc > 0.03 else Vector2.ZERO
		var target_a := atan2(-p.y, p.x) + MISCAL
		var target_l := clampf(p.length() / SCALE_R, 0.0, 1.0)
		var a0 := _ang
		var l0 := _len
		_ang = lerp_angle(_ang, target_a + sin(t * 1.7) * 0.03, clampf(delta * 2.0, 0.0, 1.0))
		_len = lerpf(_len, target_l, clampf(delta * 2.0, 0.0, 1.0))
		if absf(_ang - a0) > 0.002 or absf(_len - l0) > 0.002:
			queue_redraw()
	func _draw() -> void:
		draw_circle(Vector2(4, 6), R + 12.0, Color(0, 0, 0, 0.25), true, -1.0, true)
		draw_circle(Vector2.ZERO, R + 10.0, Color("8a6a2e"), true, -1.0, true)
		draw_circle(Vector2.ZERO, R + 6.0, Color("c8a050"), true, -1.0, true)
		draw_circle(Vector2.ZERO, R, Color("efe4c8"), true, -1.0, true)
		# faint quarter tints, the colours a brew turns
		var tints := [Color("e0862a"), Color("62a84e"), Color("3a68c4"), Color("9a3f96")]
		for q in 4:
			var pts := PackedVector2Array([Vector2.ZERO])
			for k in 13:
				var a := -PI * 0.25 + q * PI * 0.5 + k * PI * 0.5 / 12.0
				pts.append(Vector2(cos(a), -sin(a)) * (R - 4.0))
			draw_colored_polygon(pts, Color(tints[q], 0.22))
		# the inner and outer rings of the virtues
		draw_arc(Vector2.ZERO, R * Brew.INNER / SCALE_R, 0, TAU, 32, Color(0.35, 0.25, 0.15, 0.5), 1.5, true)
		draw_arc(Vector2.ZERO, R * Brew.OUTER / SCALE_R, 0, TAU, 40, Color(0.35, 0.25, 0.15, 0.5), 1.5, true)
		draw_line(Vector2(-R + 6, 0), Vector2(R - 6, 0), Color(0.35, 0.25, 0.15, 0.3), 1.0, true)
		draw_line(Vector2(0, -R + 6), Vector2(0, R - 6), Color(0.35, 0.25, 0.15, 0.3), 1.0, true)
		# engraved marks: a sun (hot), a drop (wet), a snowflake (cold), a crack (dry)
		var ink := Color("4a3424")
		var e := R - 16.0
		draw_circle(Vector2(e, 0), 6.0, ink, false, 1.5, true)
		for k in 8:
			var a2 := TAU * k / 8.0
			draw_line(Vector2(e, 0) + Vector2(cos(a2), sin(a2)) * 8.0, Vector2(e, 0) + Vector2(cos(a2), sin(a2)) * 11.0, ink, 1.2, true)
		var dp := Vector2(0, -e)
		draw_colored_polygon(PackedVector2Array([dp + Vector2(0, -9), dp + Vector2(5, 2), dp + Vector2(0, 7), dp + Vector2(-5, 2)]), ink)
		var sp := Vector2(-e, 0)
		for k in 3:
			var a3 := PI * k / 3.0
			draw_line(sp - Vector2(cos(a3), sin(a3)) * 9.0, sp + Vector2(cos(a3), sin(a3)) * 9.0, ink, 1.5, true)
		var cp := Vector2(0, e)
		draw_polyline(PackedVector2Array([cp + Vector2(-9, -3), cp + Vector2(-3, 3), cp + Vector2(2, -2), cp + Vector2(9, 4)]), ink, 1.6, true)
		# the scratch the needle has left lately, faint and fainter
		for i in range(1, trail.size()):
			var k := float(i) / trail.size()
			draw_line(trail[i - 1], trail[i], Color(0.3, 0.2, 0.12, 0.45 * k), 1.4, true)
		# the needle
		var tip := Vector2(cos(_ang), -sin(_ang)) * maxf(8.0, _len * (R - 8.0))
		var side := Vector2(-tip.y, tip.x).normalized() * 4.0
		draw_colored_polygon(PackedVector2Array([-tip.normalized() * 10.0 + side, tip, -tip.normalized() * 10.0 - side]), Color("2a1e14"))
		draw_circle(Vector2.ZERO, 6.0, Color("c8a050"), true, -1.0, true)
		draw_circle(Vector2(-1.5, -1.5), 2.0, Color(1, 0.95, 0.8, 0.8), true, -1.0, true)
		# glass glint
		draw_arc(Vector2.ZERO, R - 6.0, PI * 1.1, PI * 1.45, 12, Color(1, 1, 1, 0.45), 4.0, true)
