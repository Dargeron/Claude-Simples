class_name PlantArt
extends RefCounted
## Gouache-style drawing shared by living plants and harvested pieces.

const LIGHT_DIR := Vector2(-0.62, -0.78)

static func leaf_world(pos: Vector2, ang: float, s: float, pts: PackedVector2Array) -> PackedVector2Array:
	var d := Vector2(sin(ang), -cos(ang))
	var nn := Vector2(cos(ang), sin(ang))
	var w := PackedVector2Array()
	w.resize(pts.size())
	for i in pts.size():
		w[i] = pos + d * (pts[i].x * s) + nn * (pts[i].y * s)
	return w

static func draw_leaf(ci: CanvasItem, pos: Vector2, ang: float, s: float, pts: PackedVector2Array, col: Color, curl := 0.0) -> void:
	if s < 3.0:
		return
	var shade := col.lerp(Color("1d3020"), 0.18)
	var lit := col.lerp(Color("fff0a8"), 0.32)
	var p2 := pts
	if curl > 0.0:
		p2 = PackedVector2Array()
		for q in pts:
			p2.append(Vector2(q.x, q.y * (1.0 - curl * 0.7) + q.x * q.x * curl * 0.25))
	var w := leaf_world(pos, ang, s, p2)
	var nn := Vector2(cos(ang), sin(ang))
	var half := p2.size() / 2
	var top_lit := (-nn).dot(LIGHT_DIR) > 0.0
	ci.draw_colored_polygon(w, shade)
	var hp := w.slice(0, half) if top_lit else w.slice(half - 1, w.size())
	if curl > 0.0:
		# a curled leaf: close the lit half along its (curved) midrib, not a chord
		var d0 := Vector2(sin(ang), -cos(ang))
		var mid := PackedVector2Array()
		for i in range(1, 12):
			var x := 1.0 - i / 12.0 if top_lit else i / 12.0
			mid.append(pos + d0 * (x * s) + nn * (x * x * curl * 0.25 * s))
		hp.append_array(mid)
		if Geometry2D.triangulate_polygon(hp).is_empty():
			hp = PackedVector2Array()
	if hp.size() >= 3:
		ci.draw_colored_polygon(hp, lit)
	var closed := w.duplicate()
	closed.append(w[0])
	ci.draw_polyline(closed, shade.darkened(0.08), 1.2, true)
	var d := Vector2(sin(ang), -cos(ang))
	ci.draw_line(pos, pos + d * s * 0.88, lit.lerp(Color.WHITE, 0.25), maxf(1.0, s * 0.025), true)

## The same leaf, drawn by moving the canvas rather than every point: the
## shape is kept in leaf space and only the transform changes frame to frame.
## The caller resets the transform afterwards.
static func draw_leaf_fast(ci: CanvasItem, pos: Vector2, ang: float, s: float, lf: Dictionary, col: Color) -> void:
	if s < 3.0:
		return
	var pts: PackedVector2Array = lf.pts
	if not lf.has("_halves"):
		var half := pts.size() / 2
		var closed := pts.duplicate()
		closed.append(pts[0])
		lf["_halves"] = [pts.slice(0, half), pts.slice(half - 1, pts.size())]
		lf["_closed"] = closed
	var shade := col.lerp(Color("1d3020"), 0.18)
	var lit := col.lerp(Color("fff0a8"), 0.32)
	var nn := Vector2(cos(ang), sin(ang))
	var top_lit := (-nn).dot(LIGHT_DIR) > 0.0
	ci.draw_set_transform(pos, ang - PI * 0.5, Vector2(s, s))
	ci.draw_colored_polygon(pts, shade)
	var hp: PackedVector2Array = lf._halves[0] if top_lit else lf._halves[1]
	if hp.size() >= 3:
		ci.draw_colored_polygon(hp, lit)
	ci.draw_polyline(lf._closed, shade.darkened(0.08), 1.2 / s, true)
	ci.draw_line(Vector2.ZERO, Vector2(0.88, 0.0), lit.lerp(Color.WHITE, 0.25), maxf(1.0, s * 0.025) / s, true)

static func draw_stem(ci: CanvasItem, a: Vector2, b: Vector2, w: float, ang: float, sc: Color, g: Dictionary, depth: int) -> void:
	ci.draw_line(a, b, sc, w, true)
	ci.draw_circle(b, w * 0.5, sc, true, -1.0, true)
	var hi := sc.lerp(Color("fff0b0"), 0.35)
	var off := Vector2(cos(ang), sin(ang)) * (-w * 0.22)
	ci.draw_line(a + off, b + off, hi, maxf(1.0, w * 0.28), true)
	if g.get("spots", false) and depth == 0:
		for k in range(1, 4):
			ci.draw_circle(a.lerp(b, k / 4.0), w * 0.5, Color("7a2d55"), true, -1.0, true)
	if g.get("hairy", false) and depth < 2:
		var nrm := Vector2(cos(ang), sin(ang))
		for k in 7:
			var p2 := a.lerp(b, k / 7.0)
			var sd := 1.0 if k % 2 == 1 else -1.0
			ci.draw_line(p2, p2 + nrm * sd * 6.0 + Vector2(0, -2), Color(0.95, 0.95, 0.85, 0.7), 1.0, true)

static var UNIT_14 := ellipse(Vector2.ZERO, 1.0, 1.0, 0.0, 14)

static func ellipse(c: Vector2, rx: float, ry: float, rot := 0.0, seg := 14) -> PackedVector2Array:
	var p := PackedVector2Array()
	for i in seg:
		var a := TAU * i / seg
		p.append(c + Vector2(cos(a) * rx, sin(a) * ry).rotated(rot))
	return p

## How far a flower head reaches along its stem direction, in plant units.
static func flower_reach(g: Dictionary, fs := 1.0) -> float:
	var F: Dictionary = g.flower
	match F.type:
		"spike":
			return F.size * Genome.SCALE * 0.9 * 9.5 * fs
		"bell":
			return F.size * Genome.SCALE * 1.2 * fs
		"tube":
			return F.size * Genome.SCALE * 1.1 * fs
		"cup":
			return F.size * Genome.SCALE * 1.2 * fs
		"cap":
			return F.size * Genome.SCALE * 0.75 * fs
		_:
			return F.size * Genome.SCALE * 0.85 * fs

## fast: the caller has no canvas transform of its own, so florets may be
## drawn by moving the canvas (a living plant). Pressed specimens and sketches
## already draw under a transform and take the slow path.
static func draw_flower(ci: CanvasItem, g: Dictionary, pos: Vector2, ang: float, fs: float, t: float, phase: float, droop: float, yellow: float, scale := 1.0, fast := false) -> void:
	var F: Dictionary = g.flower
	var sc: Color = g.stem_color
	var fc: Color = F.color
	fc = fc.lerp(Color("c8b47a"), yellow * 0.4)
	var size: float = F.size * Genome.SCALE * fs * scale
	var fsz: float = F.size * scale
	var dir := Vector2(sin(ang), -cos(ang))
	match F.type:
		"umbel":
			var rays: int = F.rays
			for i in rays:
				var k := float(i) / (rays - 1) - 0.5
				var a2: float = ang + k * 2.1
				var ln := size * (0.75 + 0.25 * cos(k * 3.0))
				var e: Vector2 = pos + Vector2(sin(a2) * ln, -cos(a2) * ln * 0.8)
				ci.draw_line(pos, e, sc, 1.8, true)
				for j in 5:
					var a3 := TAU * j / 5.0 + i
					var fp := e + Vector2(cos(a3) * size * 0.11, sin(a3) * size * 0.07 - size * 0.04)
					ci.draw_circle(fp + Vector2(1, 1), size * 0.068, fc.lerp(Color("a89470"), 0.35), true, -1.0, false)
					ci.draw_circle(fp, size * 0.068, fc, true, -1.0, false)
			if F.has("heart"):
				ci.draw_circle(pos + dir * size * 0.62, size * 0.08, F.heart, true, -1.0, true)
		"spike":
			var side := Vector2(-dir.y, dir.x)
			var dark := fc.lerp(Color("3a2a6a"), 0.25)
			for i in 9:
				var dd: float = (i + 1) * fsz * Genome.SCALE * 0.9 * fs
				var c: Vector2 = pos + dir * dd
				var r: float = fsz * Genome.SCALE * 0.48 * (1.0 - i / 9.0 * 0.55) * fs
				for sd: float in [-1.0, 1.0]:
					var p: Vector2 = c + side * sd * r * 0.7
					if fast:
						ci.draw_set_transform(p + Vector2(1, 1), ang, Vector2(r, r * 0.78))
						ci.draw_colored_polygon(UNIT_14, dark)
						ci.draw_set_transform(p, ang, Vector2(r * 0.92, r * 0.7))
						ci.draw_colored_polygon(UNIT_14, fc)
					else:
						ci.draw_colored_polygon(ellipse(p + Vector2(1, 1), r, r * 0.78, ang), dark)
						ci.draw_colored_polygon(ellipse(p, r * 0.92, r * 0.7, ang), fc)
			if fast:
				ci.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
		"tube":
			_tubes(ci, F, pos, ang, size, fc, t, phase, droop)
		"daisy":
			# a ring of white rays round a yellow dome, facing out along the stem
			var side := Vector2(-dir.y, dir.x)
			var c: Vector2 = pos + dir * size * 0.25
			var heart: Color = F.get("heart", Color("f2c230"))
			for i in 13:
				var a := TAU * i / 13.0 + phase
				var rd := Vector2(cos(a), sin(a) * 0.55)
				var tip: Vector2 = c + side * rd.x * size * 0.95 + dir * rd.y * size * 0.95
				var mid: Vector2 = c + side * rd.x * size * 0.5 + dir * rd.y * size * 0.5
				var nrm := (tip - c).normalized().orthogonal() * size * 0.11
				ci.draw_colored_polygon(PackedVector2Array([c + nrm * 0.4, mid + nrm, tip, mid - nrm, c - nrm * 0.4]), fc.lerp(Color("c8c0a8"), 0.25 if i % 2 == 0 else 0.0))
			ci.draw_circle(c, size * 0.3, heart.darkened(0.15), true, -1.0, true)
			ci.draw_circle(c - dir * size * 0.06, size * 0.22, heart, true, -1.0, true)
		"cup":
			_cup(ci, F, pos, ang, size, fc, t, phase, droop)
		"cap":
			_cap(ci, F, pos, ang, size, fc, sc)
		"bell":
			var lobes: int = F.lobes
			for i in 3:
				var side2 := float(i - 1)
				var bs := size * (1.05 if i == 1 else 0.9)
				var p: Vector2 = pos + Vector2(side2 * size * 0.9, size * 0.7 + absf(side2) * 6.0 * scale)
				var sw := sin(t * 2.0 + phase + i) * 0.12 + droop * 0.3
				ci.draw_line(pos, p + Vector2(0, -bs * 0.55), sc, 1.8, true)
				ci.draw_colored_polygon(bell_poly(p, bs, sw, lobes), fc.lerp(Color("a8532f"), 0.22))
				ci.draw_colored_polygon(bell_poly(p + Vector2(-bs * 0.12, 0), bs * 0.72, sw, lobes), fc.lerp(Color("fff6c8"), 0.28))

## A goblet of six tepals held up on its stem, like a crocus: the inner
## three seen through the mouth, the outer three in front. Some have long
## red threads hanging out of the cup; some only yellow stamens inside.
static func _cup(ci: CanvasItem, F: Dictionary, pos: Vector2, ang: float, size: float, fc: Color, t: float, phase: float, droop: float) -> void:
	var ln := size * 1.0
	var open := 0.3 + 0.06 * sin(t * 0.6 + phase) - droop * 0.15
	var dark := fc.lerp(Color("3e2450"), 0.3)
	for sd: float in [-1.0, 1.0]:
		ci.draw_colored_polygon(_tepal(pos, ang + sd * (open * 0.55), ln * 0.92, size * 0.3), dark)
	for k in 3:
		var a := ang + (k - 1) * open
		var tc := fc if k != 1 else fc.lightened(0.07)
		ci.draw_colored_polygon(_tepal(pos, a, ln, size * 0.34), tc)
		# a darker vein up the middle of each
		var d2 := Vector2(sin(a), -cos(a))
		ci.draw_line(pos + d2 * ln * 0.12, pos + d2 * ln * 0.7, fc.lerp(Color("4a2a66"), 0.45), maxf(1.0, size * 0.03), true)
	if F.has("anthers"):
		# yellow stamens just showing in the mouth of the cup, and nothing more
		var an: Color = F.anthers
		for k in 3:
			var a := ang + (k - 1) * 0.12
			var d := Vector2(sin(a), -cos(a))
			ci.draw_line(pos + d * ln * 0.6, pos + d * ln * 0.86, an.darkened(0.3), maxf(1.2, size * 0.035), true)
			ci.draw_colored_polygon(ellipse(pos + d * ln * 0.9, size * 0.05, size * 0.1, a), an)
	if F.has("threads"):
		# three long stigmas, hanging out over the lip
		var th: Color = F.threads
		for k in 3:
			var a := ang + (k - 1) * 0.22
			var d := Vector2(sin(a), -cos(a))
			var side := Vector2(-d.y, d.x)
			var e := pos + d * ln * 1.18 + side * (k - 1) * size * 0.12
			var m := pos + d * ln * 0.8 + side * (k - 1) * size * 0.05
			ci.draw_polyline(PackedVector2Array([pos + d * ln * 0.35, m, e + Vector2(0, size * 0.12)]), th, maxf(1.6, size * 0.06), true)

## A mushroom cap on its stalk: the gills underneath in their colour, the
## dome over them, and (on some) a little skirt round the stalk below.
static func _cap(ci: CanvasItem, F: Dictionary, pos: Vector2, ang: float, size: float, fc: Color, sc: Color) -> void:
	var dir := Vector2(sin(ang), -cos(ang))
	var side := Vector2(-dir.y, dir.x)
	var r := size
	if F.get("ring", false):
		var rp := pos - dir * r * 0.55
		ci.draw_colored_polygon(PackedVector2Array([rp - side * r * 0.16, rp + side * r * 0.16, rp + side * r * 0.24 - dir * r * 0.1, rp - side * r * 0.24 - dir * r * 0.1]), sc.darkened(0.08))
	var gill: Color = F.get("gills", fc.darkened(0.2))
	# the underside, seen a little from below
	var under := PackedVector2Array()
	for i in 17:
		var a := PI * i / 16.0
		under.append(pos + side * cos(a) * r - dir * sin(a) * r * 0.16)
	for i in range(15, 0, -1):
		var a := PI * i / 16.0
		under.append(pos + side * cos(a) * r * 0.98 + dir * r * 0.02)
	ci.draw_colored_polygon(under, gill)
	for i in 9:
		var u := -0.85 + i * 0.2125
		ci.draw_line(pos - dir * r * 0.02, pos + side * u * r - dir * r * 0.12 * sqrt(1.0 - u * u), gill.darkened(0.25), maxf(1.0, r * 0.03), true)
	# the dome
	var dome := PackedVector2Array()
	for i in 17:
		var a := PI * i / 16.0
		dome.append(pos + side * cos(a) * r * 1.02 + dir * (sin(a) * r * 0.72 + r * 0.02))
	ci.draw_colored_polygon(dome, fc)
	# light on the crown, a darker rim
	ci.draw_colored_polygon(ellipse(pos + dir * r * 0.42 - side * r * 0.25, r * 0.32, r * 0.14, ang), fc.lightened(0.18))
	ci.draw_polyline(dome, fc.darkened(0.18), maxf(1.0, r * 0.04), true)

## What is under a mushroom: white threads in a crumb of soil, and on some a
## cup at the foot, like the shell of an egg it hatched from.
static func draw_fungus_base(ci: CanvasItem, top: Vector2, size: float, seed_val: int, volva: bool) -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	for i in 9:
		var p := top + Vector2(rng.randf_range(-0.15, 0.15) * size, size * 0.05)
		var q := p + Vector2(rng.randf_range(-0.35, 0.35) * size, rng.randf_range(0.12, 0.32) * size)
		ci.draw_line(p, q, Color(0.96, 0.94, 0.88, 0.8), 1.4, true)
	ci.draw_colored_polygon(ellipse(top + Vector2(0, size * 0.12), size * 0.2, size * 0.09, 0.0), Color("6a4e34"))
	if volva:
		var cup := PackedVector2Array()
		for i in 13:
			var a := PI * i / 12.0
			cup.append(top + Vector2(cos(a) * size * 0.16, -size * 0.02 + sin(a) * size * 0.16))
		cup.append(top + Vector2(-size * 0.19, -size * 0.1))
		cup.append(top + Vector2(-size * 0.08, -size * 0.04))
		cup.append(top + Vector2(size * 0.06, -size * 0.12))
		cup.append(top + Vector2(size * 0.19, -size * 0.08))
		ci.draw_colored_polygon(cup, Color("f2eee4"))
		ci.draw_polyline(cup, Color(0.55, 0.5, 0.42, 0.7), 1.4, true)

static func _tepal(base: Vector2, a: float, ln: float, w: float) -> PackedVector2Array:
	var d := Vector2(sin(a), -cos(a))
	var s := Vector2(-d.y, d.x)
	var pts := PackedVector2Array()
	for i in 9:
		var u := i / 8.0
		pts.append(base + d * ln * u + s * w * sin(PI * pow(u, 0.75)) * (1.0 - 0.2 * u))
	for i in range(7, 0, -1):
		var u := i / 8.0
		pts.append(base + d * ln * u - s * w * sin(PI * pow(u, 0.75)) * (1.0 - 0.2 * u))
	return pts

## Tubular flowers in a whorl at the tip, mouths open and lipped.
static func _tubes(ci: CanvasItem, F: Dictionary, pos: Vector2, ang: float, size: float, fc: Color, t: float, phase: float, droop: float) -> void:
	var n: int = F.get("tubes", 6)
	var lip_c: Color = F.get("lip", fc.lightened(0.25))
	for i in n:
		var k := float(i) / maxf(1.0, n - 1) - 0.5
		var a: float = ang + k * 2.0 + sin(t * 1.6 + phase + i) * 0.05 + droop * 0.6 * signf(k + 0.001)
		var d := Vector2(sin(a), -cos(a))
		var side := Vector2(-d.y, d.x)
		var base := pos + d * size * 0.12
		var tip := base + d * size * (0.95 - absf(k) * 0.3)
		var w0 := size * 0.06
		var w1 := size * 0.13
		var tube := PackedVector2Array([base - side * w0, base + side * w0, tip + side * w1, tip - side * w1])
		ci.draw_colored_polygon(tube, fc.darkened(0.12))
		ci.draw_line(base + side * w0 * 0.3, tip + side * w1 * 0.4, fc.lightened(0.2), maxf(1.0, w0 * 0.6), true)
		# the lipped mouth
		ci.draw_colored_polygon(ellipse(tip + d * size * 0.04, w1 * 1.5, w1 * 0.8, a + PI * 0.5, 10), lip_c)
		ci.draw_circle(tip + d * size * 0.02, w1 * 0.45, fc.darkened(0.45), true, -1.0, true)

static func bell_poly(c: Vector2, s: float, rot: float, lobes: int) -> PackedVector2Array:
	var p := PackedVector2Array()
	p.append(Vector2(-s * 0.18, -s * 0.55))
	for i in 6:
		var u := i / 5.0
		p.append(Vector2(lerpf(-s * 0.3, -s * 0.58, u), lerpf(-s * 0.45, s * 0.42, u)))
	for i in lobes:
		var x0 := -s * 0.58 + i * (s * 1.16 / lobes)
		var x1 := x0 + s * 1.16 / lobes
		p.append(Vector2((x0 + x1) * 0.5, s * 0.6))
		p.append(Vector2(x1, s * 0.42))
	for i in range(4, -1, -1):
		var u := i / 5.0
		p.append(Vector2(lerpf(s * 0.3, s * 0.58, u), lerpf(-s * 0.45, s * 0.42, u)))
	p.append(Vector2(s * 0.18, -s * 0.55))
	for i in p.size():
		p[i] = c + p[i].rotated(rot)
	return p

static func draw_roots(ci: CanvasItem, top: Vector2, size: float, seed_val: int, col := Color("8a6a46")) -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = seed_val
	# fine roots first so the soil clump sits over their origins
	for i in 11:
		var p := top + Vector2(rng.randf_range(-0.28, 0.28) * size, size * rng.randf_range(0.12, 0.3))
		var a := rng.randf_range(-0.9, 0.9)
		var w := rng.randf_range(2.2, 4.8)
		var steps := rng.randi_range(4, 7)
		for j in steps:
			var q := p + Vector2(sin(a), cos(a)) * size * rng.randf_range(0.07, 0.13)
			ci.draw_line(p, q, col.darkened(0.1), w, true)
			ci.draw_line(p + Vector2(-0.6, 0), q + Vector2(-0.6, 0), col.lightened(0.18), maxf(0.8, w * 0.35), true)
			if j > 1 and rng.randf() < 0.6:
				# root hairs
				var hd := Vector2(sin(a + 1.2 * (1 if rng.randf() < 0.5 else -1)), cos(a + 1.2))
				ci.draw_line(q, q + hd * size * 0.05, Color(col, 0.6), 1.0, true)
			p = q
			a += rng.randf_range(-0.45, 0.45)
			w *= 0.78
	# a crumbling clump of soil held by the roots
	var soil := Color("4a3020")
	for i in 7:
		var c := top + Vector2(rng.randf_range(-0.26, 0.26) * size, rng.randf_range(0.04, 0.24) * size)
		var r := size * rng.randf_range(0.14, 0.23)
		ci.draw_colored_polygon(ellipse(c, r, r * 0.8, rng.randf_range(0, PI), 12), soil.lerp(Color("2e1d12"), rng.randf()))
	for i in 14:
		var c2 := top + Vector2(rng.randf_range(-0.34, 0.34) * size, rng.randf_range(0.0, 0.32) * size)
		ci.draw_circle(c2, rng.randf_range(1.5, 4.5), soil.lightened(rng.randf_range(0.05, 0.3)), true, -1.0, true)
	# light catching the top of the clump
	ci.draw_colored_polygon(ellipse(top + Vector2(-size * 0.08, size * 0.05), size * 0.16, size * 0.06, -0.2, 12), Color(1, 0.85, 0.6, 0.12))
