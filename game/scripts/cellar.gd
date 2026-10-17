class_name Cellar
extends Lane
## The cellar under the hearth, down the ladder from the trapdoor: cool and
## dim the year round. Three trays of damp straw on the bench. Bury a whole
## mushroom in one, foot and all, and in three nights or so its kind comes up
## there, and again, three times before the straw is spent. Whatever kind you
## buried, that's what comes up.

const REF_H_C := 1200.0
const TRAY_X := [1290.0, 1665.0, 2000.0]        # the middle of each tray
const TRAY_W := [340.0, 330.0, 420.0]
const TRAY_Y := 830.0                           # the straw, where caps stand
const SLOT_DX := [-70.0, 70.0]
const LADDER := Rect2(240, 150, 430, 920)
const FLOOR := 1130.0
const NIGHTS := 3                               # nights from burying (or a flush gone) to caps
const FLUSHES := 3

var trays: Array = []      # [{spawn, nights, flushes}]
var ages: Array = []       # nights each slot's cap has stood

func _init() -> void:
	front_y = TRAY_Y
	back_y = TRAY_Y
	front_x = []
	back_x = []
	var b := "res://assets/art/bg_cellar.jpg"
	bgs = {"spring": b, "summer": b, "autumn": b, "winter": b}
	mix = {"spring": [{}, {}], "summer": [{}, {}], "autumn": [{}, {}], "winter": [{}, {}]}
	regrow = {"spring": 0.0, "summer": 0.0, "autumn": 0.0, "winter": 0.0}
	fungi = {}

func build(garden, x0: float, k: float) -> void:
	g = garden
	season = Seasons.of_day(g.day)
	bg = Sprite2D.new()
	bg.texture = load(bgs[season])
	bg.centered = false
	bg.z_index = -10
	add_child(bg)
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for i in TRAY_X.size():
		trays.append({"spawn": "", "nights": 0, "flushes": 0})
		for dx in SLOT_DX:
			_add(0, TRAY_X[i] + dx, "", rng)
			ages.append(0)
	layout(x0, k)

func layout(x0: float, k: float) -> void:
	ox = x0
	s = k
	bg.position = Vector2(ox, 0)
	bg.scale = Vector2.ONE * s
	for e in wild:
		var p: Plant = e.plant
		p.position = at(Vector2(e.bx, TRAY_Y))
		p.scale = Vector2.ONE * 0.62 * s

func surface_y(_x: float) -> float:
	return FLOOR * s

func set_season(sn: String) -> void:
	season = sn                  # it's the same down here, whatever the season

## Cool and damp, and no daylight to speak of.
func tend(_delta: float) -> void:
	for e in wild:
		var p: Plant = e.plant
		p.moisture = 0.9
		p.light = 0.3
		p.growth_speed = 0.0
		# picked: the cap comes away with its stalk, and the slot is bare
		if p.alive and p.taken > 0.01:
			p.alive = false
			p.clear_visitors()

func ladder_hit(gp: Vector2) -> bool:
	var lp := (to_local(gp) - Vector2(ox, 0)) / s
	return LADDER.has_point(lp)

## Which tray a point is over (falling into the straw), or -1.
func tray_at(gp: Vector2) -> int:
	var lp := (to_local(gp) - Vector2(ox, 0)) / s
	for i in TRAY_X.size():
		if absf(lp.x - TRAY_X[i]) < TRAY_W[i] * 0.5 and lp.y > TRAY_Y - 330.0 and lp.y < TRAY_Y + 70.0:
			return i
	return -1

## A whole mushroom, foot and all, buried in the straw: its kind will come up.
func bury(i: int, species: String) -> void:
	trays[i] = {"spawn": species, "nights": 0, "flushes": 0}

func _slot_plants(i: int) -> Array:
	return [wild[i * 2].plant, wild[i * 2 + 1].plant]

func night(_wet := false) -> void:
	var rng := RandomNumberGenerator.new()
	rng.randomize()
	for i in trays.size():
		var tr: Dictionary = trays[i]
		var pl := _slot_plants(i)
		# caps last two nights down here, then go to slime
		for j in 2:
			var p: Plant = pl[j]
			var si := i * 2 + j
			if p.alive:
				ages[si] += 1
				if ages[si] >= 2:
					p.alive = false
					p.clear_visitors()
		if tr.spawn == "" or not Genome.SPECIES.has(tr.spawn):
			continue
		if pl[0].alive or pl[1].alive:
			continue              # a flush still standing: it waits
		tr.nights += 1
		if tr.nights >= NIGHTS:
			tr.nights = 0
			tr.flushes += 1
			var n := 1 if rng.randf() < 0.4 else 2
			for j in n:
				pl[j].set_species(tr.spawn, 1.6, rng.randi_range(1, 100000))
				pl[j].alive = true
				ages[i * 2 + j] = 0
			if tr.flushes >= FLUSHES:
				tr.spawn = ""          # spent: this was the last
				tr.nights = 0

func to_save() -> Array:
	var out := super.to_save()
	out.append({"trays": trays, "ages": ages})
	return out

func restore(list: Array) -> void:
	if not list.is_empty() and list[list.size() - 1].has("trays"):
		var d: Dictionary = list[list.size() - 1]
		var t: Array = d.trays
		for i in mini(t.size(), trays.size()):
			trays[i] = t[i]
		var a: Array = d.get("ages", [])
		for i in mini(a.size(), ages.size()):
			ages[i] = a[i]
		list = list.slice(0, list.size() - 1)
	super.restore(list)
