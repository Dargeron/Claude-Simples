class_name Pail
extends Node2D
## The scrap pail by the worktable. Spoilt herbs, peelings and failed brews
## go in; two nights later it is good black compost. Carry it to the
## glasshouse and tip it on a pot: the plant grows on, and its leaves are the
## better for it. But what goes in comes out: compost a poison, and the
## plants grown in it carry a trace of it.

const TEX := Vector2(300, 316)
const OPEN_C := Vector2(155.2, 80.5)
const OPEN_R := Vector2(117.7, 37.7)

var sprite: Sprite2D
var back: Back
var mass := 0.0          # 0 empty .. 1 brimming
var bane := 0.0          # harm gone in, in the same units as a brew's bane
var rot := 0.0           # 0 fresh scraps .. 1 compost
var held := false
var resting := true
var vel := Vector2.ZERO
var surface: Callable
var home := Vector2.ZERO
var t := 0.0

func _ready() -> void:
	back = Back.new()
	back.k = self
	add_child(back)
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/pail.png")
	sprite.position = Vector2(0, -TEX.y * 0.5)
	add_child(sprite)

# the node sits at the middle of the pail's foot
func open_center() -> Vector2:
	return OPEN_C - Vector2(TEX.x * 0.5, TEX.y)

func in_opening(gp: Vector2) -> bool:
	return ((to_local(gp) - open_center()) / OPEN_R).length() < 1.0

## Something dropped from above lands in it.
func catches(gp: Vector2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / OPEN_R
	return absf(d.x) < 1.0 and lp.y > open_center().y - OPEN_R.y - 160.0 and lp.y < open_center().y + OPEN_R.y

func above(gp: Vector2, wide := 1.2) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / OPEN_R
	return absf(d.x) < wide and lp.y < open_center().y and lp.y > open_center().y - 520.0

func body_hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x) < TEX.x * 0.45 and lp.y > open_center().y - OPEN_R.y and lp.y < 0.0

## A herb thrown in: its weight, and whatever harm was in it.
func add_herb(h: Herb) -> void:
	var w: float = {"leaf": 0.03, "flower": 0.03, "sprig": 0.08, "plant": 0.16}.get(h.kind, 0.03)
	var row: Dictionary = Brew.TABLE.get(h.species_id, {})
	var parts: Array = {"leaf": ["leaf"], "flower": ["flower"], "sprig": ["leaf", "flower", "stem"], "plant": ["leaf", "flower", "stem", "root"]}.get(h.kind, ["leaf"])
	var bn := 0.0
	for part in parts:
		bn += row.get(part, {}).get("bane", 0.0)
	bn /= parts.size()
	_add(w, bn * w * h.prep.get("bane_k", 1.0) + h.prep.get("taint", 0.0) * w)

## Some of a bottle poured in.
func add_liquid(snap: Dictionary, amount: float) -> void:
	_add(amount * 0.12, snap.get("bane", 0.0) * amount * 0.25)

func _add(w: float, bn: float) -> void:
	var before := mass
	mass = minf(1.0, mass + w)
	bane += bn
	# fresh scraps on top of compost: the whole lot has some way to go again
	if mass > 0.0:
		rot = rot * before / mass
	back.queue_redraw()

## One night passes.
func night() -> void:
	if mass > 0.02:
		rot = minf(1.0, rot + 0.5)
		bane *= 0.85
	back.queue_redraw()

## Tip it all out; returns {amount, taint} for whatever it lands on.
func empty_out() -> Dictionary:
	var out := {"amount": mass * (0.3 + 0.7 * rot), "taint": bane / maxf(mass, 0.05) * 0.25}
	mass = 0.0
	bane = 0.0
	rot = 0.0
	back.queue_redraw()
	return out

func to_save() -> Dictionary:
	return {"mass": mass, "bane": bane, "rot": rot, "pos": position}

func restore(d: Dictionary) -> void:
	mass = d.get("mass", 0.0)
	bane = d.get("bane", 0.0)
	rot = d.get("rot", 0.0)
	back.queue_redraw()

func _process(delta: float) -> void:
	t += delta
	if not held and not resting:
		vel.y += 1800.0 * delta
		position += vel * delta
		var fy: float = surface.call(position.x) if surface.is_valid() else home.y
		if position.y >= fy:
			position.y = fy
			vel = Vector2.ZERO
			resting = true
			rotation = 0.0
	elif resting and not held and surface.is_valid():
		position.y = surface.call(position.x)

class Back extends Node2D:
	## The inside: dark staves, and the scraps or the compost in it.
	var k: Pail
	func _ell(c: Vector2, r: Vector2, n := 32) -> PackedVector2Array:
		var pts := PackedVector2Array()
		for i in n:
			var a := TAU * i / n
			pts.append(c + Vector2(cos(a) * r.x, sin(a) * r.y))
		return pts
	func _draw() -> void:
		var oc := k.open_center()
		var orad := Pail.OPEN_R
		draw_colored_polygon(_ell(oc, orad * 1.01), Color("3a2616"))
		draw_colored_polygon(_ell(oc + Vector2(0, orad.y * 0.4), orad * Vector2(0.9, 0.7)), Color("24170c"))
		if k.mass <= 0.01:
			return
		var c := oc + Vector2(0, lerpf(orad.y * 1.4, orad.y * 0.15, k.mass))
		var r := orad * Vector2(0.93, 0.82)
		var fresh := Color("6a7a3a")
		var black := Color("4a3424")
		draw_colored_polygon(_ell(c, r), fresh.lerp(black, k.rot))
		# lumps: green and brown bits going black and crumbly
		var rng := RandomNumberGenerator.new()
		rng.seed = 3
		for i in 26:
			var a := rng.randf() * TAU
			var rr := sqrt(rng.randf()) * 0.85
			var p := c + Vector2(cos(a) * r.x * rr, sin(a) * r.y * rr)
			var col := Color("8a9a4a").lerp(Color("5a3c22"), rng.randf()).lerp(Color("6e5236").lerp(Color("2a1c12"), rng.randf()), k.rot)
			draw_colored_polygon(_ell(p, Vector2(rng.randf_range(4, 9), rng.randf_range(2, 4)), 8), col)
