class_name Alembic
extends Node2D
## A little copper still on the mantel, with a spirit lamp under it and a
## glass jar to catch what comes over. Pour a brew in at the cap, light the
## lamp, and the vapour runs down the pipe and drips into the jar. What comes
## over is clear and pure: the far-reaching virtues (sleep, clarity, courage,
## vigour) come over stronger, the near ones (soothing, binding, cleansing,
## warming) mostly stay behind, and so does nearly all the harm. Dip a bottle
## in the jar to take it.

const TEX := Vector2(420, 387)
const SPOUT := Vector2(410, 275)         # spout tip, in texture px
const CAP := Vector2(65, 185)            # the filling cap
const POT := Vector2(125, 300)           # bottom of the pot, over the lamp
const SCALE := 0.42
const RATE := 0.04                       # bottles a second, while it runs
const CAP_IN := 2.0
const CAP_OUT := 2.0

var owned := false
var sprite: Sprite2D
var lamp: Sprite2D
var flame: Node2D
var jar: Jar
var vol_in := 0.0
var content_in := {}
var vol_out := 0.0
var content_out := {}
var burn := 0.0                          # seconds the lamp has left
var t := 0.0
var drips: Array = []
var on_screen := true
var _flame_drawn := false
var _drawn_out := -1.0

func _ready() -> void:
	sprite = Sprite2D.new()
	sprite.texture = load("res://assets/art/alembic.png")
	sprite.scale = Vector2.ONE * SCALE
	sprite.position = Vector2(0, -TEX.y * 0.5 * SCALE)
	add_child(sprite)
	lamp = Sprite2D.new()
	lamp.texture = load("res://assets/art/lamp.png")
	lamp.scale = Vector2.ONE * 0.3
	lamp.position = _tex(Vector2(POT.x, TEX.y)) + Vector2(0, -lamp.texture.get_size().y * 0.15)
	add_child(lamp)
	flame = Flame.new()
	flame.a = self
	flame.position = lamp.position + Vector2(0, -lamp.texture.get_size().y * 0.15 - 4)
	add_child(flame)
	jar = Jar.new()
	jar.a = self
	jar.position = Vector2((SPOUT.x - TEX.x * 0.5) * SCALE, 0)
	jar.z_index = 1
	add_child(jar)

## Texture px -> local, the node sitting at the middle of the still's feet.
func _tex(p: Vector2) -> Vector2:
	return (p - Vector2(TEX.x * 0.5, TEX.y)) * SCALE

func spout_global() -> Vector2:
	return to_global(_tex(SPOUT))

func lamp_hit(gp: Vector2) -> bool:
	return owned and to_local(gp).distance_to(lamp.position) < 40.0

## Over the filling cap, close enough to pour a bottle in.
func above_cap(gp: Vector2) -> bool:
	if not owned:
		return false
	var lp := to_local(gp)
	var c := _tex(CAP)
	return absf(lp.x - c.x) < 70.0 and lp.y < c.y and lp.y > c.y - 360.0

func pour_in(snap: Dictionary, amount: float) -> float:
	var a := minf(amount, CAP_IN - vol_in)
	if a <= 0.0 or snap.is_empty():
		return 0.0
	if vol_in <= 0.01 or content_in.is_empty():
		content_in = snap.duplicate(true)
	else:
		# a second brew on top: the two mix by how much there is of each
		var w := a / (vol_in + a)
		var st: Dictionary = content_in.get("strengths", {})
		var ns: Dictionary = snap.get("strengths", {})
		for v in ns:
			if not st.has(v):
				st[v] = 0.0
		for v in st:
			st[v] = lerpf(st[v], ns.get(v, 0.0), w)
		content_in["strengths"] = st
		content_in["point"] = (content_in.get("point", Vector2.ZERO) as Vector2).lerp(snap.get("point", Vector2.ZERO), w)
		content_in["bane"] = lerpf(content_in.get("bane", 0.0), snap.get("bane", 0.0), w)
	vol_in += a
	return a

## What comes over from a brew.
static func distil(snap: Dictionary) -> Dictionary:
	if snap.is_empty():
		return {}
	# what has come over once comes over again much as it is: no stronger
	var again: bool = snap.get("distilled", false)
	var st := {}
	for v in snap.get("strengths", {}):
		var outer: bool = Brew.VIRTUES[v][2] == 1
		st[v] = snap.strengths[v] * ((1.0 if again else 1.5) if outer else 0.25)
	# what comes over leans further out: past the outer ring, where the far virtues live
	var p0: Vector2 = snap.get("point", Vector2.ZERO)
	var pt: Vector2 = p0.normalized() * maxf(p0.length() * 1.3, Brew.OUTER + 0.3) if p0.length() > 0.2 else p0
	var aw := Brew.awake_at(st, pt)
	var bane: float = snap.get("bane", 0.0) * 0.15
	if aw.has("cleansing"):
		bane = maxf(0.0, bane - aw.cleansing * 0.6)
	var conc: float = snap.get("conc", 0.0) * 0.6
	var sp: float = minf(1.0, snap.get("spirit", 0.0) * 2.0)
	var col := Brew.tint(Brew.color_of(pt, conc * 0.7, bane), 0.0, sp).lerp(Color(0.85, 0.92, 0.95), 0.35)
	return {"point": pt, "color": col, "thick": 0.0, "conc": conc, "awake": aw, "strengths": st, "bane": bane,
		"impurity": 0.0, "scorch": 0.0, "honey": 0.0, "spirit": sp, "herbs": snap.get("herbs", []), "distilled": true}

func light() -> void:
	burn = 90.0

func take(amount: float) -> float:
	var a := minf(amount, vol_out)
	vol_out -= a
	if vol_out <= 0.01:
		vol_out = 0.0
		content_out = {}
	jar.queue_redraw()
	return a

func to_save() -> Dictionary:
	return {"owned": owned, "vol_in": vol_in, "content_in": content_in, "vol_out": vol_out, "content_out": content_out}

func restore(d: Dictionary) -> void:
	owned = d.get("owned", false)
	vol_in = d.get("vol_in", 0.0)
	content_in = d.get("content_in", {})
	vol_out = d.get("vol_out", 0.0)
	content_out = d.get("content_out", {})
	visible = owned
	jar.queue_redraw()

func _process(delta: float) -> void:
	visible = owned
	if not owned:
		return
	t += delta
	burn = maxf(0.0, burn - delta)
	if burn > 0.0 and vol_in > 0.01:
		var a := minf(vol_in, RATE * delta)
		a = minf(a, CAP_OUT - vol_out)
		if a > 0.0:
			vol_in -= a
			# half of it comes over; the rest stays as dregs
			var got := a * 0.5
			var d := distil(content_in)
			if vol_out <= 0.01 or content_out.is_empty():
				content_out = d
			else:
				content_out = _blend(content_out, d, got / (vol_out + got))
			vol_out += got
			if randf() < delta * 2.5:
				drips.append({"y": 0.0, "v": 0.0})
		if vol_in <= 0.01:
			vol_in = 0.0
			content_in = {}
	for d in drips:
		d.v += 900.0 * delta
		d.y += d.v * delta
	var floor_y: float = jar.surface_local_y() - _tex(SPOUT).y
	drips = drips.filter(func(d): return d.y < floor_y)
	if on_screen:
		if burn > 0.0 or _flame_drawn:
			_flame_drawn = burn > 0.0
			flame.queue_redraw()
		if not drips.is_empty() or absf(vol_out - _drawn_out) > 0.002:
			_drawn_out = vol_out
			jar.queue_redraw()

## Two readings mixed, w of the second.
static func _blend(a: Dictionary, b: Dictionary, w: float) -> Dictionary:
	var out := a.duplicate(true)
	var st: Dictionary = out.get("strengths", {})
	var bs: Dictionary = b.get("strengths", {})
	for v in bs:
		if not st.has(v):
			st[v] = 0.0
	for v in st:
		st[v] = lerpf(st[v], bs.get(v, 0.0), w)
	out["strengths"] = st
	out["point"] = (a.get("point", Vector2.ZERO) as Vector2).lerp(b.get("point", Vector2.ZERO), w)
	out["bane"] = lerpf(a.get("bane", 0.0), b.get("bane", 0.0), w)
	out["conc"] = lerpf(a.get("conc", 0.0), b.get("conc", 0.0), w)
	out["spirit"] = lerpf(a.get("spirit", 0.0), b.get("spirit", 0.0), w)
	out["color"] = (a.get("color", Color.WHITE) as Color).lerp(b.get("color", Color.WHITE), w)
	out["awake"] = Brew.awake_at(st, out.point)
	return out

class Flame extends Node2D:
	var a: Alembic
	func _draw() -> void:
		if a.burn <= 0.0:
			return
		var k := 0.85 + 0.15 * sin(a.t * 17.0) * sin(a.t * 5.3)
		draw_circle(Vector2(0, -8), 26.0, Color(1.0, 0.7, 0.3, 0.12 * k), true, -1.0, true)
		var f := PackedVector2Array([Vector2(-5, 0), Vector2(-3, -10 * k), Vector2(0, -20 * k), Vector2(3, -10 * k), Vector2(5, 0)])
		draw_colored_polygon(f, Color(0.45, 0.6, 1.0, 0.85))
		draw_colored_polygon(PackedVector2Array([Vector2(-2.5, 0), Vector2(0, -11 * k), Vector2(2.5, 0)]), Color(1.0, 0.95, 0.8, 0.9))

class Jar extends Node2D:
	## The glass catching jar under the spout: drawn like a bottle, liquid
	## behind painted glass.
	var a: Alembic
	var tex: Texture2D = load("res://assets/art/glass_jar.png")
	const K := 0.95
	func size() -> Vector2:
		return tex.get_size() * K
	func surface_local_y() -> float:
		var gd: Dictionary = Bottle.GLASS.jar
		var lvl := clampf(a.vol_out / Alembic.CAP_OUT, 0.0, 1.0)
		return position.y + lerpf(gd.inside_bottom, gd.inside_top, lvl) * K
	func mouth_global() -> Vector2:
		return to_global(Vector2(0, Bottle.GLASS.jar.top * K))
	func in_mouth(gp: Vector2) -> bool:
		var lp := to_local(gp)
		var gd: Dictionary = Bottle.GLASS.jar
		return absf(lp.x) < 30.0 and lp.y > gd.top * K - 40.0 and lp.y < gd.inside_top * K + 40.0
	func _draw() -> void:
		var gd: Dictionary = Bottle.GLASS.jar
		var sz := size()
		draw_colored_polygon(Pot.ellipse(Vector2(4, 2), sz.x * 0.45, 5), Color(0, 0, 0, 0.2))
		if a.vol_out > 0.005:
			var lvl := clampf(a.vol_out / Alembic.CAP_OUT, 0.0, 1.0)
			var h: float = lerpf(gd.inside_bottom, gd.inside_top, lvl) * K
			var ins := PackedVector2Array()
			for p in gd.inside:
				ins.append(p * K)
			var box := PackedVector2Array([Vector2(-200, h), Vector2(200, h), Vector2(200, 10), Vector2(-200, 10)])
			var col: Color = a.content_out.get("color", Color(0.8, 0.9, 0.95))
			col.a = 0.75
			for poly in Geometry2D.intersect_polygons(ins, box):
				if poly.size() >= 3 and not Geometry2D.triangulate_polygon(poly).is_empty():
					draw_colored_polygon(poly, col)
		# drips falling from the spout
		var sp: Vector2 = to_local(a.spout_global())
		for d in a.drips:
			draw_circle(sp + Vector2(0, d.y), 2.6, Color(0.85, 0.92, 1.0, 0.85), true, -1.0, true)
		draw_texture_rect(tex, Rect2(Vector2(-sz.x * 0.5, -sz.y), sz), false)
