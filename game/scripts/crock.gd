class_name Crock
extends Node2D
## A stoneware crock on the floor between the worktable and the hearth. Pour a
## finished brew in and it goes on working, night after night: for a few
## nights it deepens (the brew point drifts outward, what soothes comes to put
## you to sleep, what warms comes to make you strong, and harm mellows). Then
## it sours toward something sharp and cleansing. Then a mould comes, and that
## is harm. Nothing says which night is which: froth, a clear dark colour, a
## pale skin, grey spots. Dip an empty bottle to draw some off; rock the crock
## to tip it out.

signal splashed

const TEX := Vector2(600, 586)
const OPEN_C := Vector2(299.8, 113.5)
const OPEN_R := Vector2(193.4, 44.2)
const CAP := 4.0                       # in bottles
const SOUR_T := Vector2(1.1, -0.9)     # where souring pulls a brew: sharp, cleansing
const DEEPEN_NIGHTS := 5.0

var sprite: Sprite2D
var back: Back
var vol := 0.0
var content := {}          # {point, strengths, bane, conc, impurity}
var age := 0.0             # nights it has been working (weighted when topped up)
var sour := 0.0            # nights since it turned
var awake := {}
var tip_angle := 0.0
var on_screen := true
var t := 0.0

func _ready() -> void:
	back = Back.new()
	back.k = self
	add_child(back)
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/crock.png")
	sprite.position = Vector2(0, -TEX.y * 0.5)
	add_child(sprite)

# ---------------------------------------------------------------- geometry
# The node sits on the floor at the middle of the crock's foot, so it rocks
# about its base.
func open_center() -> Vector2:
	return OPEN_C - Vector2(TEX.x * 0.5, TEX.y)

func open_radii() -> Vector2:
	return OPEN_R

func fill_k() -> float:
	return clampf(vol / CAP, 0.0, 1.0)

func liquid_center() -> Vector2:
	return open_center() + Vector2(0, lerpf(OPEN_R.y * 1.45, OPEN_R.y * 0.2, fill_k()))

func liquid_radii() -> Vector2:
	return OPEN_R * Vector2(0.93, 0.84)

func in_opening(gp: Vector2) -> bool:
	return ((to_local(gp) - open_center()) / OPEN_R).length() < 1.0

## The mouth and a little above and below it: where a bottle dips in.
func in_mouth(gp: Vector2) -> bool:
	var d := (to_local(gp) - open_center()) / OPEN_R
	return absf(d.x) < 0.95 and d.y > -3.0 and d.y < 2.2

## A bottle held at gp is pushed down far enough to reach the brew: the
## emptier the crock, the deeper.
func reaches(gp: Vector2) -> bool:
	var d := (to_local(gp) - open_center()) / OPEN_R
	return in_mouth(gp) and d.y > lerpf(1.6, 0.4, fill_k())

func in_liquid(gp: Vector2) -> bool:
	if vol < 0.03:
		return false
	return ((to_local(gp) - liquid_center()) / liquid_radii()).length() < 1.0

## Somewhere above the mouth, close enough to pour into it.
func above(gp: Vector2, wide := 0.85) -> bool:
	var lp := to_local(gp)
	var d := (lp - open_center()) / OPEN_R
	return absf(d.x) < wide and lp.y < open_center().y - OPEN_R.y * 0.3 and lp.y > open_center().y - 520.0

## The glazed body, below the rim: rock it from there.
func body_hit(gp: Vector2) -> bool:
	var lp := to_local(gp)
	return absf(lp.x) < TEX.x * 0.42 and lp.y > open_center().y + OPEN_R.y * 1.2 and lp.y < 0.0

func color() -> Color:
	if content.is_empty():
		return Color(0.3, 0.25, 0.2)
	return Brew.tint(Brew.color_of(content.point, content.conc, _bane()), content.get("honey", 0.0), content.get("spirit", 0.0))

func thick() -> float:
	if content.is_empty():
		return 0.0
	return Brew.thickness_of(content.point, content.conc)

func dip(m: ShaderMaterial, inside: bool) -> void:
	var gs := global_scale
	Dip.raw(m, to_global(liquid_center()), liquid_radii() * gs, to_global(open_center()), OPEN_R * gs * Vector2(0.995, 1.0),
		color(), thick(), vol > 0.03, inside)

# ---------------------------------------------------------------- contents
## Some of a bottle goes in. Returns how much the crock took.
func pour_in(snap: Dictionary, amount: float) -> float:
	var a := minf(amount, CAP - vol)
	if a <= 0.0 or snap.is_empty():
		return 0.0
	if vol <= 0.01 or content.is_empty():
		content = {"point": snap.get("point", Vector2.ZERO), "strengths": (snap.get("strengths", {}) as Dictionary).duplicate(),
			"bane": snap.get("bane", 0.0), "conc": snap.get("conc", 0.0), "impurity": snap.get("impurity", 0.0),
			"honey": snap.get("honey", 0.0), "spirit": snap.get("spirit", 0.0), "herbs": (snap.get("herbs", []) as Array).duplicate()}
		age = 0.0
		sour = 0.0
	else:
		var w := a / (vol + a)
		content.point = (content.point as Vector2).lerp(snap.get("point", Vector2.ZERO), w)
		var st: Dictionary = content.strengths
		var ns: Dictionary = snap.get("strengths", {})
		for v in ns:
			if not st.has(v):
				st[v] = 0.0
		for v in st:
			st[v] = st[v] * (1.0 - w) + ns.get(v, 0.0) * w
		content.bane = lerpf(content.bane, snap.get("bane", 0.0), w)
		content.conc = lerpf(content.conc, snap.get("conc", 0.0), w)
		content.impurity = lerpf(content.impurity, snap.get("impurity", 0.0), w)
		content["mould"] = content.get("mould", 0.0) * (1.0 - w)
		content["honey"] = lerpf(content.get("honey", 0.0), snap.get("honey", 0.0), w)
		content["spirit"] = lerpf(content.get("spirit", 0.0), snap.get("spirit", 0.0), w)
		var hs: Array = content.get("herbs", [])
		for id in snap.get("herbs", []):
			if not id in hs:
				hs.append(id)
		content["herbs"] = hs
		age *= 1.0 - w
		sour *= 1.0 - w
	vol += a
	_derive()
	return a

## Draw some off into a bottle.
func take(amount: float) -> float:
	var a := minf(amount, vol)
	vol -= a
	if vol <= 0.01:
		empty_out()
	back.queue_redraw()
	return a

func empty_out() -> void:
	vol = 0.0
	content = {}
	awake = {}
	age = 0.0
	sour = 0.0
	back.queue_redraw()

func _bane() -> float:
	var b: float = content.get("bane", 0.0)
	return maxf(0.0, b - awake.get("cleansing", 0.0) * 0.6) + content.get("mould", 0.0)

func _derive() -> void:
	awake = Brew.awake_at(content.strengths, content.point) if not content.is_empty() else {}
	back.queue_redraw()

## What a bottle dipped in now would hold.
func snapshot() -> Dictionary:
	if content.is_empty():
		return {}
	return {"point": content.point, "color": color(), "thick": thick(), "conc": content.conc,
		"awake": awake.duplicate(), "strengths": (content.strengths as Dictionary).duplicate(), "bane": _bane(),
		"impurity": content.impurity, "scorch": 0.0, "aged": age, "sour": sour,
		"honey": content.get("honey", 0.0), "spirit": content.get("spirit", 0.0), "herbs": content.get("herbs", [])}

## One night passes.
func ferment() -> void:
	if vol <= 0.01 or content.is_empty():
		return
	age += 1.0
	# the muck settles to the bottom: what's drawn off the top is clearer
	content["impurity"] = content.get("impurity", 0.0) * 0.55
	var pt: Vector2 = content.point
	var st: Dictionary = content.strengths
	if content.get("spirit", 0.0) >= 0.2:
		# a tincture keeps: it deepens slowly for a while and never turns
		if age <= DEEPEN_NIGHTS + 3.0:
			pt *= 1.08
			for v in st:
				st[v] *= 1.04
			content.bane *= 0.8
		content.point = pt
		_derive()
		return
	# honey keeps a brew sweet a few nights longer before it sours
	var deepen := DEEPEN_NIGHTS + (3.0 if content.get("honey", 0.0) >= 0.12 else 0.0)
	if age <= deepen:
		# working: it deepens, and harm mellows
		pt *= 1.18
		for v in st:
			st[v] *= 1.1
		content.bane *= 0.6
	else:
		sour += 1.0
		pt = pt.lerp(SOUR_T, 0.6)
		for v in st.keys():
			if v != "cleansing":
				st[v] *= 0.6
		st["cleansing"] = st.get("cleansing", 0.0) + 0.22
		if sour >= 4.0:
			# mould: no virtue answers it
			content["mould"] = content.get("mould", 0.0) + 0.15
	content.point = pt
	_derive()

## What a fingertip tells you beyond the brew itself.
func taste_notes() -> Array:
	var out := []
	if content.get("mould", 0.0) > 0.0:
		out.append("Musty. Something has grown in it.")
	elif sour >= 1.0:
		out.append("Sour as a green apple.")
	elif froth() > 0.5:
		out.append("It prickles on the tongue.")
	elif age >= 2.5:
		out.append("Deep, and rounder than it was.")
	return out

func froth() -> float:
	if vol <= 0.01 or content.get("spirit", 0.0) >= 0.2:
		return 0.0
	if age >= 0.5 and age < 2.5:
		return 1.0
	if age >= 2.5 and age < 3.5:
		return 0.35
	return 0.0

func to_save() -> Dictionary:
	return {"vol": vol, "content": content, "age": age, "sour": sour}

func restore(d: Dictionary) -> void:
	vol = d.get("vol", 0.0)
	content = d.get("content", {})
	age = d.get("age", 0.0)
	sour = d.get("sour", 0.0)
	if vol <= 0.01:
		empty_out()
	else:
		_derive()

func _process(delta: float) -> void:
	t += delta
	rotation = tip_angle
	if on_screen and froth() > 0.0:
		back.queue_redraw()

class Back extends Node2D:
	## The inside of the crock, seen through its mouth: drawn behind the
	## painted crock, so the rim and front wall cover what they should.
	var k: Crock
	var _seed := 7

	func _ell(c: Vector2, r: Vector2, n := 40) -> PackedVector2Array:
		var pts := PackedVector2Array()
		for i in n:
			var a := TAU * i / n
			pts.append(c + Vector2(cos(a) * r.x, sin(a) * r.y))
		return pts

	func _arc(c: Vector2, r: Vector2, a0: float, a1: float, n := 24) -> PackedVector2Array:
		var pts := PackedVector2Array()
		for i in n + 1:
			var a := lerpf(a0, a1, float(i) / n)
			pts.append(c + Vector2(cos(a) * r.x, sin(a) * r.y))
		return pts

	func _draw() -> void:
		var oc := k.open_center()
		var orad := Crock.OPEN_R
		# inner wall: glazed, dark at the back and darker below
		draw_colored_polygon(_ell(oc, orad * 1.01), Color("4a321c"))
		draw_colored_polygon(_ell(oc + Vector2(0, orad.y * 0.35), orad * Vector2(0.92, 0.75)), Color("2e1e10"))
		draw_polyline(_arc(oc + Vector2(0, 6), orad * Vector2(0.95, 0.8), PI * 1.1, PI * 1.9), Color(0.85, 0.6, 0.35, 0.25), 6.0, true)
		if k.vol <= 0.01 or k.content.is_empty():
			return
		var lc := k.liquid_center()
		var lr := k.liquid_radii()
		var col := k.color()
		col.a = 0.97
		draw_colored_polygon(_ell(lc, lr), col)
		# a darker depth toward the front, a sheen at the back
		draw_colored_polygon(_ell(lc + Vector2(0, lr.y * 0.3), lr * Vector2(0.8, 0.6)), Color(col.darkened(0.25), 0.5))
		draw_polyline(_arc(lc, lr * 0.9, PI * 1.15, PI * 1.85), Color(col.lightened(0.45), 0.55), 3.0, true)
		# virtues awake glow faintly, like the bottles
		if not k.awake.is_empty():
			var vcol := Color.WHITE
			for v in k.awake:
				vcol = Brew.VIRTUES[v][3]
			var gl := 0.5 + 0.5 * sin(k.t * 1.6)
			draw_colored_polygon(_ell(lc, lr * 0.6), Color(vcol, 0.08 + 0.06 * gl))
		# froth while it works
		var fr := k.froth()
		if fr > 0.0:
			var n := int(26 * fr)
			for i in n:
				var ph := fmod(k.t * (0.25 + 0.1 * (i % 5)) + i * 0.37, 1.0)
				var ang := i * 2.39996
				var rr := sqrt(fmod(i * 0.618, 1.0)) * 0.85
				var p := lc + Vector2(cos(ang) * lr.x * rr, sin(ang) * lr.y * rr)
				var rad := (3.0 + (i % 4) * 2.0) * sin(ph * PI)
				if rad > 0.6:
					draw_circle(p, rad, Color(1, 0.97, 0.9, 0.55 * fr), true, -1.0, true)
					draw_arc(p, rad, 0.0, TAU, 12, Color(1, 1, 1, 0.5 * fr), 1.0, true)
		# a pale skin once it has soured
		if k.sour >= 1.0:
			var sa := clampf(0.25 + 0.1 * k.sour, 0.0, 0.6)
			draw_colored_polygon(_ell(lc, lr * 0.97), Color(0.92, 0.9, 0.8, sa))
			var rng := RandomNumberGenerator.new()
			rng.seed = _seed
			for i in 9:
				var a0 := rng.randf() * TAU
				var r0 := rng.randf_range(0.1, 0.8)
				var p0 := lc + Vector2(cos(a0) * lr.x * r0, sin(a0) * lr.y * r0)
				var w := PackedVector2Array()
				for j in 6:
					w.append(p0 + Vector2(j * 9.0 - 22.0, sin(j * 1.7 + i) * 3.0))
				draw_polyline(w, Color(0.75, 0.72, 0.6, sa), 1.6, true)
		# and spots of mould after that
		if k.sour >= 4.0:
			var rng2 := RandomNumberGenerator.new()
			rng2.seed = _seed * 31
			var spots := int(clampf((k.sour - 3.0) * 4.0, 0.0, 14.0))
			for i in spots:
				var a1 := rng2.randf() * TAU
				var r1 := rng2.randf_range(0.0, 0.8)
				var p1 := lc + Vector2(cos(a1) * lr.x * r1, sin(a1) * lr.y * r1)
				var sr := rng2.randf_range(5.0, 13.0)
				draw_colored_polygon(_ell(p1, Vector2(sr, sr * 0.5), 14), Color(0.42, 0.48, 0.36, 0.9))
				draw_colored_polygon(_ell(p1 + Vector2(-1, -1), Vector2(sr, sr * 0.5) * 0.55, 10), Color(0.85, 0.88, 0.8, 0.7))
