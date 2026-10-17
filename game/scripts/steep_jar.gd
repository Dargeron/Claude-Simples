class_name SteepJar
extends Node2D
## A big glass steeping jar, kept under the worktable out of the light. Put
## herbs in, pour spirit (or honey) over them from the mantel, cork it, and
## leave it. Every night it draws a little more out of them: a good deal more
## if you gave it a shake that day. In a week or so it's a tincture, strong
## and keeping; draw some off with an empty bottle. Leave it unshaken for
## days on end and it goes cloudy; leave it open and the spirit flies off.
## The paper label is yours to write.

signal shook
signal spilled

const TEX := preload("res://assets/art/steep_jar.png")
const CORK := preload("res://assets/art/steep_cork.png")
const SCALE := 0.7
const CORK_AT := Vector2(-68.1, -314.0)
const INSIDE := [Vector2(3.8, -11.1), Vector2(-15.7, -11.7), Vector2(-35.4, -13.9), Vector2(-64.8, -20.2), Vector2(-73.9, -24.0), Vector2(-80.2, -28.3), Vector2(-84.7, -33.8), Vector2(-86.6, -39.1), Vector2(-88.2, -55.1), Vector2(-88.8, -99.3), Vector2(-89.1, -169.4), Vector2(-87.8, -182.3), Vector2(-84.7, -193.5), Vector2(-79.7, -203.2), Vector2(-66.9, -219.8), Vector2(-58.1, -228.9), Vector2(-53.7, -235.8), Vector2(-50.6, -247.4), Vector2(-50.9, -256.2), Vector2(-52.3, -263.2), Vector2(-23.8, -258.8), Vector2(-13.8, -258.2), Vector2(12.2, -258.2), Vector2(50.7, -262.6), Vector2(50.3, -246.5), Vector2(53.1, -235.5), Vector2(56.5, -229.5), Vector2(72.2, -212.9), Vector2(78.1, -205.1), Vector2(83.1, -196.7), Vector2(86.9, -185.1), Vector2(88.8, -165.3), Vector2(88.5, -94.3), Vector2(87.8, -52.9), Vector2(86.9, -42.0), Vector2(85.0, -35.1), Vector2(82.8, -31.3), Vector2(74.8, -24.6), Vector2(58.9, -18.6), Vector2(31.0, -13.3)]
const BOTTOM := -12.0
const FULL_Y := -206.0                # where the surface stands when it's full
const MOUTH := Vector2(0, -284)
const MOUTH_R := Vector2(54, 16)
const CAP := 0.9                      # how much spirit or honey it holds
const BOTTLES := 3.0                  # a full jar fills about three bottles
const MAX_PIECES := 8
const NIGHTS_FULL := 7.0              # nights of shaking to draw out all it will give
const FORGET := 3                     # nights unshaken before it starts to cloud

var corked := false
var spirit := 0.0
var honey := 0.0
var pieces: Array = []                # [{species, kind, counts, prep, seed}]
var ext := 0.0                        # how far it has drawn the herbs out, 0..1
var gone := 0.0                       # of what it has drawn out, the share gone off in bottles
var impurity := 0.0
var nights := 0
var shaken_today := false
var unshaken := 0
var label: Array = []
## (the label card shows the colour of what's in it)
var content: Dictionary:
	get:
		return snapshot()
var held := false
var resting := true
var home := Vector2.ZERO
var tilt := 0.0
var brew := Brew.new()
var t := 0.0
var _inside := PackedVector2Array()
var _grab := Vector2.ZERO
var _last := Vector2.ZERO
var _vx := 0.0
var _dir := 0
var _flips: Array = []                # times of recent changes of direction
var _slosh := 0.0
var _slosh_v := 0.0
var _swirl := 0.0
var _tw: Tween

func _ready() -> void:
	_inside = PackedVector2Array(INSIDE)
	_derive()

# ---------------------------------------------------------------- geometry
func liquid() -> float:
	return spirit + honey

func fill_k() -> float:
	return clampf(liquid() / CAP, 0.0, 1.0)

func label_rect() -> Rect2:
	return Rect2(-50, -150, 100, 59)

func cork_rect() -> Rect2:
	return Rect2(-82, -345, 164, 115)

func hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return Rect2(-100, -335, 200, 340).has_point(lp)

func on_cork(gp: Vector2) -> bool:
	return cork_rect().has_point(to_local(gp))

func on_label(gp: Vector2) -> bool:
	return label_rect().grow(10.0).has_point(to_local(gp))

## Over the mouth, where a herb let go drops in.
func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x - MOUTH.x) < MOUTH_R.x * 1.4 and lp.y > MOUTH.y - 240.0 and lp.y < MOUTH.y + 60.0

## Somewhere above the mouth, close enough to pour into.
func above(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x - MOUTH.x) < MOUTH_R.x * 1.8 and lp.y < MOUTH.y and lp.y > MOUTH.y - 290.0

## An empty bottle held down in the mouth.
func in_mouth(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x - MOUTH.x) < MOUTH_R.x * 1.2 and lp.y > MOUTH.y - 50.0 and lp.y < MOUTH.y + 140.0

func surface_global() -> Vector2:
	return to_global(Vector2(0, lerpf(BOTTOM, FULL_Y, fill_k())))

func mouth_global() -> Vector2:
	return to_global(MOUTH)

# ---------------------------------------------------------------- contents
## A herb goes in, if there's room and it isn't corked.
func add_herb(h: Herb) -> bool:
	if corked or pieces.size() >= MAX_PIECES:
		return false
	var counts := {"leaves": 0, "flowers": 0, "stems": 0}
	if h.kind in ["sprig", "plant"]:
		counts.leaves = h.data.leaves.size()
		counts.flowers = h.data.flowers.size()
		counts.stems = maxi(1, h.data.stems.size() / 3)
	if h.species_id == "willow":
		counts = {"leaves": 0, "flowers": 0, "stems": 10}
	var prep: Dictionary = h.brew_prep()
	# what has already been drawn out of the others: the newcomer starts fresh
	if not pieces.is_empty() and ext > 0.0:
		var keep := float(pieces.size()) / float(pieces.size() + 1)
		ext *= keep
		gone *= keep
	pieces.append({"species": h.species_id, "kind": h.kind, "counts": counts, "prep": prep, "seed": randi() % 100000})
	_derive()
	queue_redraw()
	return true

func add_spirit(a: float) -> float:
	var room := maxf(0.0, CAP - liquid())
	var got := minf(a, room)
	spirit += got
	_derive()
	queue_redraw()
	return got

func add_honey(a: float) -> float:
	var room := maxf(0.0, CAP - liquid())
	var got := minf(a, room)
	honey += got
	_derive()
	queue_redraw()
	return got

## Draw some off into a bottle; amount in bottles. Returns what came.
func take(amount: float) -> float:
	var want := amount / BOTTLES * CAP
	var a := minf(want, liquid())
	if a <= 0.0:
		return 0.0
	var k := 1.0 - a / liquid()
	gone += (ext - gone) * (a / liquid())
	spirit *= k
	honey *= k
	if liquid() < 0.01:
		spirit = 0.0
		honey = 0.0
	_derive()
	queue_redraw()
	return a / CAP * BOTTLES

func is_empty() -> bool:
	return pieces.is_empty() and liquid() < 0.01

## Tipped into the pail: returns the herbs that were in it.
func empty_out() -> Array:
	var out := pieces.duplicate(true)
	pieces.clear()
	spirit = 0.0
	honey = 0.0
	ext = 0.0
	gone = 0.0
	impurity = 0.0
	nights = 0
	unshaken = 0
	shaken_today = false
	_derive()
	queue_redraw()
	return out

## The hidden state, worked out the way a brew is, with no water in it.
func _derive() -> void:
	brew.reset()
	# a herb honey is taken by the spoonful in a cup of warm water
	brew.water = honey * 2.0
	brew.spirit = spirit
	brew.honey = honey
	brew.temp = 0.45
	for pc in pieces:
		brew.add_herb(pc.species, pc.kind, pc.counts, pc.prep)
	for p in brew.parts:
		p.x = p.amount * maxf(0.0, ext - gone)
	# soil and dust settle to the bottom as the nights go by; neglect clouds it
	brew.impurity = brew.impurity * pow(0.6, nights) + impurity
	brew._derive()

## What a bottle drawn off now would hold.
func snapshot() -> Dictionary:
	if liquid() < 0.01:
		return {}
	var sn := brew.snapshot()
	sn["steeped"] = nights
	return sn

func color() -> Color:
	if liquid() < 0.01:
		return Color(0, 0, 0, 0)
	var c := brew.color() if brew.conc > 0.03 else Color(0.85, 0.88, 0.86)
	if honey > spirit:
		c = c.lerp(Color("d89a2a"), 0.35)
	return c

## One night passes.
func night() -> void:
	if liquid() < 0.01 or pieces.is_empty():
		shaken_today = false
		return
	nights += 1
	if corked:
		var rate := (1.0 if shaken_today else 0.35) / NIGHTS_FULL * (0.6 if honey > spirit else 1.0)
		ext = minf(1.0, ext + rate)
		if shaken_today:
			unshaken = 0
		else:
			unshaken += 1
			if unshaken >= FORGET:
				impurity = minf(0.8, impurity + 0.12)
	else:
		# left open: the spirit flies off, and dust and flies get in
		spirit *= 0.7
		impurity = minf(0.8, impurity + 0.06)
		ext = minf(1.0, ext + 0.03)
	shaken_today = false
	_derive()
	queue_redraw()

func toggle_cork() -> void:
	corked = not corked
	queue_redraw()

# ---------------------------------------------------------------- handling
func grab(gp: Vector2) -> void:
	if _tw:
		_tw.kill()
	held = true
	resting = false
	z_index = 6
	_grab = position - get_parent().to_local(gp)
	_last = position
	_flips.clear()
	_dir = 0

func drag(gp: Vector2) -> void:
	position = get_parent().to_local(gp) + _grab

func release() -> void:
	held = false
	go_home()

func go_home() -> void:
	if _tw:
		_tw.kill()
	_tw = create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	_tw.tween_property(self, "position", home, 0.4)
	_tw.parallel().tween_property(self, "rotation", 0.0, 0.4)
	_tw.tween_callback(func():
		resting = true
		z_index = 2)

func _process(delta: float) -> void:
	t += delta
	_vx = lerpf(_vx, (position.x - _last.x) / maxf(delta, 0.001), 0.4)
	_last = position
	if held:
		rotation = lerp_angle(rotation, clampf(_vx * 0.0003, -0.3, 0.3), clampf(delta * 10.0, 0.0, 1.0))
		# a shake: quick back and forth
		var d := 0
		if _vx > 350.0:
			d = 1
		elif _vx < -350.0:
			d = -1
		if d != 0 and d != _dir:
			if _dir != 0:
				_flips.append(t)
				_swirl = 1.0
				if liquid() > 0.02:
					if not corked:
						# it slops out over the rim
						var k := 0.96
						spirit *= k
						honey *= k
						spilled.emit()
						_derive()
			_dir = d
		_flips = _flips.filter(func(x): return t - x < 1.5)
		if _flips.size() >= 3 and corked and liquid() > 0.02 and not pieces.is_empty():
			_flips.clear()
			if not shaken_today:
				shaken_today = true
			shook.emit()
	_slosh_v += (-_vx * 0.0008 - _slosh * 40.0 - _slosh_v * 5.0) * delta
	_slosh += _slosh_v * delta
	_swirl = move_toward(_swirl, 0.0, delta * 0.5)
	if held or absf(_slosh) > 0.002 or absf(_slosh_v) > 0.01 or _swirl > 0.0 or not resting:
		queue_redraw()

func _draw() -> void:
	var sz := TEX.get_size()
	draw_colored_polygon(Pot.ellipse(Vector2(6, -4), sz.x * 0.46, 9), Color(0, 0, 0, 0.25))
	var lv := fill_k()
	var h := lerpf(BOTTOM, FULL_Y, lv)
	# the spirit (or the honey), level with the world, behind the glass
	if lv > 0.01:
		var col2 := color()
		var murk: float = brew.impurity
		col2.a = 0.38 + 0.4 * clampf(brew.conc, 0.0, 1.0) + (0.25 if honey > spirit else 0.0)
		if murk > 0.06:
			col2 = Color(col2.lerp(Color("8f8262"), clampf(murk * 1.3, 0.0, 0.65)), maxf(col2.a, 0.8))
		var ang2 := -rotation + _slosh
		var center := Vector2(0, h)
		var nrm := Vector2(0, -1).rotated(ang2)
		var tang := Vector2(1, 0).rotated(ang2)
		var big := 600.0
		var half := PackedVector2Array([center - tang * big, center + tang * big, center + tang * big - nrm * big, center - tang * big - nrm * big])
		for poly in Geometry2D.intersect_polygons(_inside, half):
			if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
				draw_colored_polygon(poly, col2)
		for seg in Geometry2D.intersect_polyline_with_polygon(PackedVector2Array([center - tang * big, center + tang * big]), _inside):
			draw_polyline(seg, Color(col2.lightened(0.35), 0.8), 2.5, true)
		if murk > 0.06:
			var sh := 14.0 + 30.0 * clampf(murk, 0.0, 1.0)
			var band := PackedVector2Array([Vector2(-400, BOTTOM - sh), Vector2(400, BOTTOM - sh), Vector2(400, BOTTOM + 400), Vector2(-400, BOTTOM + 400)])
			for poly in Geometry2D.intersect_polygons(_inside, band):
				if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
					draw_colored_polygon(poly, Color("6b5a3c", 0.85))
	# the herbs: settled in the bottom, or lifted and turning in the liquid
	var rng := RandomNumberGenerator.new()
	var pale := clampf(ext * 0.7, 0.0, 0.7)
	var seen := color()
	var see_k := clampf(0.25 + brew.impurity * 1.2, 0.0, 0.85)
	for i in pieces.size():
		var pc: Dictionary = pieces[i]
		rng.seed = int(pc.seed)
		var part: String = "leaf" if pc.kind in ["leaf", "sprig", "plant"] else ("flower" if pc.kind == "flower" else "stem")
		if pc.species == "willow":
			part = "stem"
		var row: Dictionary = Brew.TABLE.get(pc.species, {}).get(part, {})
		var col: Color = row.get("dye", Color("7a9a5a"))
		col = col.darkened(0.25).lerp(Color("b8ae90"), pale)
		if lv > 0.05:
			col = col.lerp(Color(seen, 1.0), see_k)
		var x := rng.randf_range(-62, 62)
		var floor_y := BOTTOM - 10.0 - rng.randf_range(0, 26) - i * 3.0
		var y := floor_y
		if lv > 0.05:
			# floating up in it a little, swirling when shaken
			y = lerpf(floor_y, maxf(h + 30.0, floor_y - 90.0), 0.35 + 0.3 * sin(t * 0.7 + i))
			x += sin(t * 1.3 + i * 2.0) * 6.0 + _swirl * 30.0 * sin(t * 6.0 + i)
		var ang := rng.randf_range(-1.2, 1.2) + _swirl * sin(t * 5.0 + i)
		draw_set_transform(Vector2(x, y), ang, Vector2.ONE)
		match pc.kind:
			"flower":
				for k in 5:
					var a := TAU * k / 5.0
					draw_circle(Vector2(cos(a), sin(a)) * 7.0, 6.0, col.lightened(0.15), true, -1.0, true)
				draw_circle(Vector2.ZERO, 4.0, Color("d8b84a").lerp(Color("b8ae90"), pale), true, -1.0, true)
			"sprig", "plant":
				draw_line(Vector2(-26, 0), Vector2(26, 0), col.darkened(0.2), 2.5, true)
				for k in 4:
					var lx := -18.0 + k * 12.0
					draw_set_transform(Vector2(x, y) + Vector2(lx, 0).rotated(ang), ang + (0.6 if k % 2 == 0 else -0.6), Vector2(1.0, 0.45))
					draw_circle(Vector2(0, -9), 9.0, col, true, -1.0, true)
				if pc.kind == "plant":
					draw_set_transform(Vector2(x, y), ang, Vector2.ONE)
					draw_line(Vector2(26, 0), Vector2(40, 6), Color("8a6a4a").lerp(Color("b8ae90"), pale), 4.0, true)
			_:
				draw_set_transform(Vector2(x, y), ang, Vector2(1.0, 0.42))
				draw_circle(Vector2.ZERO, 26.0, col, true, -1.0, true)
				draw_set_transform(Vector2(x, y), ang, Vector2.ONE)
				draw_line(Vector2(-24, 0), Vector2(24, 0), col.darkened(0.3), 1.4, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	# the glass over it all
	draw_texture(TEX, Vector2(-sz.x * 0.5, -sz.y))
	# the paper label and whatever you wrote on it
	var lr := label_rect()
	draw_rect(Rect2(lr.position + Vector2(2, 2), lr.size), Color(0, 0, 0, 0.15))
	draw_rect(lr, Color("efe3c4"))
	draw_rect(lr, Color(0.55, 0.45, 0.3, 0.6), false, 1.2)
	Paper.draw_strokes(self, label, lr.grow(-3.0))
	# the cork: in the mouth, or lying by the jar
	if corked:
		draw_texture(CORK, CORK_AT)
	else:
		# set aside, leaning on the rim
		draw_set_transform(Vector2(58, -306), 0.5, Vector2.ONE)
		draw_texture(CORK, Vector2(-CORK.get_width() * 0.5, -CORK.get_height() * 0.5))
		draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

func to_save() -> Dictionary:
	return {"corked": corked, "spirit": spirit, "honey": honey, "pieces": pieces, "ext": ext, "gone": gone,
		"impurity": impurity, "nights": nights, "shaken": shaken_today, "unshaken": unshaken, "label": label}

func restore(d: Dictionary) -> void:
	corked = d.get("corked", false)
	spirit = d.get("spirit", 0.0)
	honey = d.get("honey", 0.0)
	pieces = d.get("pieces", [])
	ext = d.get("ext", 0.0)
	gone = d.get("gone", 0.0)
	impurity = d.get("impurity", 0.0)
	nights = d.get("nights", 0)
	shaken_today = d.get("shaken", false)
	unshaken = d.get("unshaken", 0)
	label = d.get("label", [])
	_derive()
	queue_redraw()
