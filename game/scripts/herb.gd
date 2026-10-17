class_name Herb
extends Node2D
## A harvested piece of a plant: leaf, flower, sprig or a whole plant with roots.
## It knows its true species; the player only knows where it came from.
##
## Geometry is normalised on setup: the piece's long axis points up (-y) and
## its centre of mass sits at the origin, so it spins about its middle, can be
## laid flat at rotation ±PI/2, and lands on whatever part of it is lowest.

signal landed(h: Herb, strength: float)

var data: Dictionary
var species_id := ""
var kind := "leaf"
var g: Dictionary
var freshness := 1.0          # 1 fresh .. 0 limp and brown
var vel := Vector2.ZERO
var spin := 0.0
var held := false
var resting := false
var in_basket := false
var floor_y := 99999.0
var surface: Callable            # world x -> resting y, from the workshop
var base_scale := 1.0
var prep := {}                   # chop, ground, dried: what's been done to it
var hung := false                # on the drying rack
var t := 0.0
var _seed := 0
var _hull: PackedVector2Array = PackedVector2Array()
var _segs: Array = []         # [a, b, r] local hit segments
var _settle_tw: Tween
var _redraw_t := 0.0
var _scent: CPUParticles2D

func setup(d: Dictionary, sc := 1.0) -> void:
	data = d
	kind = d.kind
	species_id = d.species
	g = Genome.SPECIES[species_id]
	_seed = randi()
	base_scale = sc
	scale = Vector2.ONE * sc
	match kind:
		"leaf":
			var dir := Vector2(sin(d.ang), -cos(d.ang))
			rotation = d.ang
			global_position = d.pos + dir * d.s * 0.5 * sc
			data.local_pos = Vector2(0, d.s * 0.5)
		"flower":
			rotation = d.ang
			global_position = d.pos
		"sprig", "plant":
			_normalise(d, sc)
	_build_hull()
	vel = Vector2(randf_range(-60, 60), randf_range(-160, -60))
	spin = randf_range(-3.0, 3.0)

func _flower_size() -> float:
	return g.flower.size * Genome.SCALE * float(data.get("s", 1.0))

func _normalise(d: Dictionary, sc: float) -> void:
	# centroid of everything, in the plant-local frame relative to the anchor
	var reach := PlantArt.flower_reach(g)
	var pts: Array[Vector2] = []
	for s in d.stems:
		pts.append(s.a)
		pts.append(s.b)
	for l in d.leaves:
		pts.append(l.pos)
	for f in d.flowers:
		pts.append(f.pos)
		pts.append(f.pos + Vector2(sin(f.ang), -cos(f.ang)) * reach)
	var c := Vector2.ZERO
	for p in pts:
		c += p
	c /= maxf(1.0, pts.size())
	var axis := c
	if kind == "sprig":
		# principal axis, so a sprig lies along its length
		var sxx := 0.0
		var syy := 0.0
		var sxy := 0.0
		for p in pts:
			var q := p - c
			sxx += q.x * q.x
			syy += q.y * q.y
			sxy += q.x * q.y
		var th := 0.5 * atan2(2.0 * sxy, sxx - syy)
		axis = Vector2(cos(th), sin(th))
		if axis.dot(c) < 0.0:
			axis = -axis
	var axis_ang := atan2(axis.x, -axis.y) if axis.length() > 0.01 else 0.0
	var rot := -axis_ang
	for s in d.stems:
		s.a = (s.a - c).rotated(rot)
		s.b = (s.b - c).rotated(rot)
		s.ang += rot
	for l in d.leaves:
		l.pos = (l.pos - c).rotated(rot)
		l.ang += rot
	for f in d.flowers:
		f.pos = (f.pos - c).rotated(rot)
		f.ang += rot
	d.root_at = (-c).rotated(rot)
	rotation = axis_ang
	global_position = d.pos + c * sc

## Hit segments and the outline used for landing, from the (normalised) data.
func _build_hull() -> void:
	_hull = PackedVector2Array()
	_segs = []
	var sc := base_scale
	match kind:
		"leaf":
			var s: float = data.s
			_hull = PackedVector2Array([Vector2(0, s * 0.5), Vector2(0, -s * 0.5), Vector2(-s * 0.2, 0), Vector2(s * 0.2, 0)])
			_segs = [[Vector2(0, s * 0.5), Vector2(0, -s * 0.5), maxf(s * 0.22, 26.0)]]
		"flower":
			var fs := _flower_size()
			var reach0 := PlantArt.flower_reach(g, float(data.s))
			_hull = PackedVector2Array([Vector2(0, 30), Vector2(0, -reach0), Vector2(-fs * 0.5, -fs * 0.4), Vector2(fs * 0.5, -fs * 0.4)])
			_segs = [[Vector2(0, 30), Vector2(0, -reach0 * 0.8), maxf(fs * 0.45, 30.0)]]
		_:
			var d := data
			var reach := PlantArt.flower_reach(g)
			# hull and hit segments
			for s in d.stems:
				_hull.append(s.a)
				_hull.append(s.b)
				_segs.append([s.a, s.b, 30.0 / sc])
				if g.get("tree", false):
					# a strip of bark has some breadth to it: it lies on its face
					var nn: Vector2 = (s.b - s.a).normalized().orthogonal() * 15.0
					for q in [s.a + nn, s.a - nn, s.b + nn, s.b - nn]:
						_hull.append(q)
			for l in d.leaves:
				var tip: Vector2 = l.pos + Vector2(sin(l.ang), -cos(l.ang)) * l.s
				_hull.append(tip)
				_segs.append([l.pos, tip, 22.0 / sc])
			for f in d.flowers:
				var ftip: Vector2 = f.pos + Vector2(sin(f.ang), -cos(f.ang)) * reach
				_hull.append(ftip)
				_segs.append([f.pos, ftip, 26.0 / sc])
			if kind == "plant":
				var r: Vector2 = d.root_at
				_hull.append(r + Vector2(0, 150))
				_hull.append(r + Vector2(-50, 40))
				_hull.append(r + Vector2(50, 40))
				_segs.append([r, r + Vector2(0, 70), 50.0])

## The cut end, in local (unscaled) coordinates.
func anchor_local() -> Vector2:
	match kind:
		"leaf":
			return Vector2(0, data.s * 0.5)
		"flower":
			return Vector2(0, 30)
		_:
			return data.get("root_at", Vector2.ZERO)

## Everything needed to bring this herb back after the app is closed.
func to_save() -> Dictionary:
	return {"kind": kind, "species": species_id, "data": data, "fresh": freshness, "prep": prep,
		"seed": _seed, "base_scale": base_scale, "pos": position, "rot": rotation, "scale": scale.x}

func restore(sv: Dictionary) -> void:
	kind = sv.kind
	species_id = sv.species
	g = Genome.SPECIES[species_id]
	data = sv.data
	freshness = sv.fresh
	prep = sv.prep
	_seed = sv.seed
	base_scale = sv.base_scale
	position = sv.pos
	rotation = sv.rot
	scale = Vector2.ONE * float(sv.scale)
	resting = true
	vel = Vector2.ZERO
	_build_hull()

func radius() -> float:
	var r := 0.0
	for p in _hull:
		r = maxf(r, p.length())
	return r * base_scale

func hit(p: Vector2) -> bool:
	var lp := to_local(p)
	for s in _segs:
		var cp := Geometry2D.get_closest_point_to_segment(lp, s[0], s[1])
		if cp.distance_to(lp) < float(s[2]) + 14.0 / maxf(scale.x, 0.01):
			return true
	return false

## Distance from the node origin down to the lowest point, in global pixels.
## Chopped: a scatter of little pieces where the herb was.
func _draw_pieces(col: Color, chop: float) -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = _seed
	var r := clampf(radius() / base_scale * 0.4, 40.0, 140.0)
	var n := int(10 + 60 * minf(chop, 1.5))
	var size := lerpf(24.0, 10.0, clampf(chop, 0.0, 1.5) / 1.5)
	var fcol: Color = g.flower.color if not g.get("tree", false) else Color("d9c29a")
	for i in n:
		var a := rng.randf() * TAU
		var d := sqrt(rng.randf())
		var p := Vector2(cos(a) * r * 0.45, sin(a) * r) * d
		var c := col if rng.randf() > 0.2 else fcol
		c = c.lightened(rng.randf_range(-0.12, 0.12))
		var s2 := size * rng.randf_range(0.6, 1.3)
		var pts := PackedVector2Array()
		for k in 5:
			var aa := TAU * k / 5.0 + rng.randf_range(-0.4, 0.4)
			pts.append(p + Vector2(cos(aa), sin(aa)) * s2 * rng.randf_range(0.5, 1.0))
		draw_colored_polygon(pts, c)

func lowest() -> float:
	return lowest_for(rotation, scale.x)

func lowest_for(rot: float, sc: float) -> float:
	var m := -1e9
	var rs := Transform2D(rot, Vector2.ONE * sc, 0.0, Vector2.ZERO)
	for p in _hull:
		m = maxf(m, (rs * p).y)
	return m

func _process(delta: float) -> void:
	t += delta
	if not in_basket:
		freshness = maxf(0.0, freshness - delta * 0.0025)
	if not held and not in_basket:
		if surface.is_valid():
			floor_y = surface.call(position.x)
		if resting:
			position.y = floor_y - lowest()
		else:
			vel.y += 1800.0 * delta
			vel *= 1.0 - 0.6 * delta
			if kind == "leaf":
				# leaves flutter: drag and side-to-side drift
				vel.y = minf(vel.y, 260.0)
				vel.x += sin(t * 5.0 + _seed) * 260.0 * delta
			elif kind == "flower":
				vel.y = minf(vel.y, 700.0)
			position += vel * delta
			rotation += spin * delta
			var low := lowest()
			if position.y + low >= floor_y:
				position.y = floor_y - low
				var strength := absf(vel.y)
				if strength > 140.0:
					vel = Vector2(vel.x * 0.5, -vel.y * 0.25)
					spin = spin * 0.5 + randf_range(-1.5, 1.5)
					landed.emit(self, strength)
				else:
					_settle()
	# a really good specimen gives off its scent: a few faint motes drifting up
	var good: bool = prep.get("vital", 1.0) > 1.12 and freshness > 0.5 and not in_basket
	if good and _scent == null:
		_scent = CPUParticles2D.new()
		_scent.amount = 5
		_scent.lifetime = 2.2
		_scent.texture = Cauldron._blob(16)
		_scent.direction = Vector2(0, -1)
		_scent.spread = 30.0
		_scent.gravity = Vector2(4, -10)
		_scent.initial_velocity_min = 8.0
		_scent.initial_velocity_max = 20.0
		_scent.scale_amount_min = 0.4
		_scent.scale_amount_max = 0.9
		var ramp := Gradient.new()
		ramp.set_color(0, Color(1, 1, 0.9, 0.0))
		ramp.add_point(0.3, Color(1, 0.98, 0.85, 0.5))
		ramp.set_color(ramp.get_point_count() - 1, Color(1, 1, 0.9, 0.0))
		_scent.color_ramp = ramp
		_scent.emission_shape = CPUParticles2D.EMISSION_SHAPE_SPHERE
		_scent.emission_sphere_radius = 14.0
		_scent.local_coords = false
		add_child(_scent)
	if _scent:
		_scent.emitting = good
	# still things only need redrawing now and then (they wilt slowly)
	_redraw_t -= delta
	if _redraw_t <= 0.0:
		_redraw_t = 0.5
		queue_redraw()

func _settle() -> void:
	resting = true
	vel = Vector2.ZERO
	# lie flat on whichever side is nearer
	var r := wrapf(rotation, -PI, PI)
	rotation = r
	var target := (PI * 0.5 if r >= 0.0 else -PI * 0.5) + randf_range(-0.08, 0.08)
	if _settle_tw:
		_settle_tw.kill()
	_settle_tw = create_tween().set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_OUT)
	_settle_tw.tween_property(self, "rotation", target, 0.3)

func lift() -> void:
	if _settle_tw:
		_settle_tw.kill()
	held = true
	resting = false
	in_basket = false
	z_index = 3
	scale = Vector2.ONE * base_scale

func drop(fling: Vector2) -> void:
	held = false
	z_index = 0
	vel = fling.limit_length(1600.0)
	spin = clampf(fling.x * 0.004, -6.0, 6.0)

func _col() -> Color:
	if g.get("tree", false):
		# bark: brown, going greyer as it dries
		return Color("6e5236").lerp(Color("8a7a66"), maxf(prep.get("dried", 0.0), 1.0 - freshness) * 0.6)
	var c: Color = g.leaf_color
	var dried: float = prep.get("dried", 0.0)
	if dried > 0.0:
		# properly dried: dusty olive, not brown; sun bleaches it pale
		var bleach: float = prep.get("bleach", 0.0)
		return c.lerp(Color("7f8455"), dried * 0.75).lerp(Color("c8c3a0"), bleach * 0.6)
	var dry := 1.0 - freshness
	return c.lerp(Color("9a8a52"), dry * 0.7).lerp(Color("6b5638"), maxf(0.0, dry - 0.6))

func brew_prep() -> Dictionary:
	return {"chop": prep.get("chop", 0.0), "ground": prep.get("ground", 0.0), "dried": prep.get("dried", 0.0), "fresh": freshness,
		"vital": prep.get("vital", 1.0), "bane_k": prep.get("bane_k", 1.0), "taint": prep.get("taint", 0.0)}

func _draw() -> void:
	var curl := (1.0 - freshness) * 0.8
	if prep.get("dried", 0.0) > 0.0:
		curl = maxf(curl, prep.dried * 0.55)
	var col := _col()
	var chop: float = prep.get("chop", 0.0)
	if chop > 0.0:
		_draw_pieces(col, chop)
		if chop >= 0.9:
			return
		col.a = 1.0 - chop
	match kind:
		"leaf":
			PlantArt.draw_leaf(self, data.local_pos, 0.0, data.s, data.pts, col, curl)
		"flower":
			var sc: Color = g.stem_color
			draw_line(Vector2(0, 30), Vector2.ZERO, sc, 3.0, true)
			PlantArt.draw_flower(self, g, Vector2.ZERO, 0.0, data.s, t, data.phase, 0.0, 1.0 - freshness)
		"sprig", "plant":
			if g.get("tree", false):
				_draw_bark(curl, col.a)
				return
			var sc2: Color = g.stem_color
			if kind == "plant":
				if g.get("fungus", false):
					PlantArt.draw_fungus_base(self, data.root_at, 120.0, _seed, g.get("volva", false))
				else:
					PlantArt.draw_roots(self, data.root_at, 120.0, _seed)
			for s in data.stems:
				PlantArt.draw_stem(self, s.a, s.b, s.w, s.ang, sc2, g, s.depth)
			for l in data.leaves:
				PlantArt.draw_leaf(self, l.pos, l.ang, l.s, l.pts, col, curl)
			for f in data.flowers:
				PlantArt.draw_flower(self, g, f.pos, f.ang, f.s, t, f.phase, 0.0, maxf(1.0 - freshness, prep.get("dried", 0.0) * 0.7))

## A strip of bark peeled from a tree: rough and fissured outside, pale and
## smooth where it came away from the wood, curling at the edges as it dries.
func _draw_bark(curl: float, alpha := 1.0) -> void:
	if data.stems.is_empty():
		return
	var s0: Dictionary = data.stems[0]
	var a: Vector2 = s0.a
	var b: Vector2 = s0.b
	var dir := (b - a).normalized()
	var nrm := Vector2(-dir.y, dir.x)
	var hw := 15.0 * (1.0 - curl * 0.35)
	var rng := RandomNumberGenerator.new()
	rng.seed = _seed
	var outer := PackedVector2Array()
	var inner := PackedVector2Array()
	var n := 10
	for i in n + 1:
		var u := float(i) / n
		var p := a.lerp(b, u)
		var taper := 0.75 + 0.25 * sin(u * PI)
		outer.append(p + nrm * hw * taper + dir * rng.randf_range(-1.5, 1.5))
	for i in range(n, -1, -1):
		var u := float(i) / n
		var p := a.lerp(b, u)
		var taper := 0.75 + 0.25 * sin(u * PI)
		inner.append(p - nrm * hw * taper + nrm * rng.randf_range(-2.0, 2.0))
	var body := outer.duplicate()
	body.append_array(inner)
	var dry := clampf(curl, 0.0, 1.0)
	draw_colored_polygon(body, Color(Color("5e4630").lerp(Color("7a6650"), dry * 0.6), alpha))
	# the pale inner side showing along one edge, where it curls
	var lip := PackedVector2Array()
	for i in n + 1:
		var u := float(i) / n
		var p := a.lerp(b, u)
		var taper := 0.75 + 0.25 * sin(u * PI)
		lip.append(p - nrm * hw * taper * (0.55 - dry * 0.25))
	for i in range(n, -1, -1):
		var u := float(i) / n
		var p := a.lerp(b, u)
		var taper := 0.75 + 0.25 * sin(u * PI)
		lip.append(p - nrm * hw * taper)
	draw_colored_polygon(lip, Color(Color("d9c29a").lerp(Color("b89a6a"), dry), alpha))
	# fissures running along the grain
	for k in 5:
		var off := rng.randf_range(-0.6, 0.45) * hw
		var u0 := rng.randf_range(0.0, 0.35)
		var u1 := rng.randf_range(0.6, 1.0)
		var line := PackedVector2Array()
		for i in 7:
			var u := lerpf(u0, u1, i / 6.0)
			line.append(a.lerp(b, u) + nrm * (off + sin(u * 9.0 + k) * 1.6))
		draw_polyline(line, Color("2e2216", 0.85 * alpha), 1.6, true)
	# a few lichen flecks
	for k in 3:
		var q := a.lerp(b, rng.randf_range(0.15, 0.85)) + nrm * rng.randf_range(0.0, hw * 0.7)
		draw_circle(q, rng.randf_range(1.8, 3.0), Color("a8b07a", 0.8 * alpha), true, -1.0, true)

