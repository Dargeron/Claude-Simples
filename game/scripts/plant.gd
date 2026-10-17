class_name Plant
extends Node2D
## A living, genome-grown plant. Draws itself every frame so it can sway,
## bend under a finger, droop when thirsty, lean to the sun, lose parts to
## the harvest and grow them back.

signal rustled(strength: float)
signal perked
signal wilted
signal dosed(effect: String)
signal aphid_off(pos: Vector2)
signal ladybird_left(pos: Vector2)

var species_id := "lace"
var g: Dictionary
var root_node: Dictionary
var nodes: Array = []
var alive := true

var clock := 0.0            # growth clock: 0 = seed, ~1.25 = mature; keeps running for regrowth
var hydration := 0.8
var moisture := 0.8
var light := 1.0            # 0.3 shade .. 1.0 full sun, set by the garden
var lean := 0.0             # phototropism, radians
var lean_target := 0.0
var droop := 0.0
var yellow := 0.0
var wind := 1.0
var t := 0.0
var growth_speed := 1.0
var uprooting := false
var pull := 0.0            # 0..1 while a finger tugs at the base
var _pull_shown := 0.0
var fx := {}               # potion effects still working: virtue (or "bane") -> strength
var aphids: Array = []     # [{n: node index, u, side, ph}]
var slugs: Array = []      # [{n, u, side, ph, dir, trail}]: out after dark on wet evenings
var ladybirds: Array = []  # [{n, u, side, ph, dir, eat_t, fed, idle_t}]: wild ones sit; ones you bring eat greenfly
var _aphid_t := 0.0
var sleepy := 0.0
var gloss := 0.0
var taken := 0.0           # how much of it has been taken since dawn
var richness := 1.0        # compost in the pot: it grows on
var stress := 0.0          # more than a third at once and it suffers for it
var picked_once := false   # the first picking from a plant you grew is a small occasion
var announced := false     # a new cross, coming up: said once

var _fingers: Array = []      # [{pos, vel}] in local space
var _motion := 1.0            # how much its springs are still moving
var _tick := randi() % 2
var _rustle_cool := 0.0
var _was_wilted := false

var _stems: Array = []
var _leaves: Array = []
var _flowers: Array = []

func _ready() -> void:
	Genome.ensure_twins()
	if g.is_empty():
		set_species(species_id, 0.35)

var plant_seed := 0

func set_species(id: String, start_clock := 0.0, seed_v := -1) -> void:
	Genome.ensure_twins()
	species_id = id
	g = Genome.SPECIES[id]
	plant_seed = (randi() % 100000 + 1) if seed_v < 0 else seed_v
	root_node = Genome.build(g, plant_seed)
	nodes = Genome.flatten(root_node)
	clock = start_clock
	uprooting = false
	alive = true
	stress = 0.0
	taken = 0.0
	droop = 0.0
	yellow = 0.0
	# nothing of whatever grew here before carries over
	picked_once = false
	announced = false
	fx = {}
	aphids = []
	slugs = []
	ladybirds = []
	sleepy = 0.0
	gloss = 0.0
	lean = 0.0
	if has_meta("pinched"):
		remove_meta("pinched")

func set_fingers(list: Array) -> void:
	_fingers.clear()
	for f in list:
		_fingers.append({"pos": to_local(f.pos), "vel": f.vel / global_scale.x})

func is_wilted() -> bool:
	return droop > 0.55

func bounds() -> Rect2:
	var r := Rect2(Vector2(-60, -60), Vector2(120, 80))
	for s in _stems:
		r = r.expand(s.a).expand(s.b)
	for l in _leaves:
		r = r.expand(l.pos)
	return r.grow(40)

var on_screen := true          # off screen it keeps growing but isn't posed or drawn

func _process(delta: float) -> void:
	t += delta
	if not alive:
		if not _stems.is_empty():
			_stems.clear()
			_leaves.clear()
			_flowers.clear()
			queue_redraw()
		return
	_update_state(delta)
	if not on_screen:
		return
	# when nothing is touching it and its springs have settled, only the slow
	# sway moves: half as often is plenty, and halves the cost
	if _fingers.is_empty() and _motion < 0.02:
		_tick += 1
		if _tick % 2 == 1:
			return
		_physics(delta * 2.0)
	else:
		_physics(delta)
	_pose()
	queue_redraw()

## A potion poured on the soil. What it does depends on which virtues are awake in it.
func apply_potion(c: Dictionary, amount: float) -> void:
	var k := amount * 6.0
	var awake: Dictionary = c.get("awake", {})
	for v in awake:
		var was: float = fx.get(v, 0.0)
		fx[v] = minf(2.0, was + awake[v] * k)
		if was <= 0.0:
			dosed.emit(v)
	var b: float = c.get("bane", 0.0)
	if b > 0.08:
		var wasb: float = fx.get("bane", 0.0)
		fx["bane"] = minf(3.0, wasb + b * k)
		if wasb <= 0.0:
			dosed.emit("bane")

## Greenfly settle on the soft new growth near the tips.
func infest(count: int) -> void:
	var cands := []
	for i in nodes.size():
		var n: Dictionary = nodes[i]
		if n.tip != n.base and not n.get("cut", false):
			cands.append(i)
	if cands.is_empty():
		return
	# prefer the upper, younger nodes
	cands.sort_custom(func(a, b): return nodes[a].birth > nodes[b].birth)
	var top := cands.slice(0, maxi(2, cands.size() / 3))
	for k in count:
		if aphids.size() >= 30:
			break
		aphids.append({"n": top[randi() % top.size()], "u": randf_range(0.2, 0.95), "side": -1.0 if randf() < 0.5 else 1.0, "ph": randf() * TAU})

func _aphids(delta: float) -> void:
	if aphids.is_empty():
		return
	# they breed
	_aphid_t += delta
	if _aphid_t > 18.0:
		_aphid_t = 0.0
		var a: Dictionary = aphids[randi() % aphids.size()]
		if aphids.size() < 30:
			aphids.append({"n": a.n, "u": clampf(a.u + randf_range(-0.2, 0.2), 0.1, 0.98), "side": -a.side, "ph": randf() * TAU})
	# a bad infestation yellows the plant
	yellow = move_toward(yellow, minf(0.5, aphids.size() * 0.02), delta * 0.01)
	# a cleansing potion clears them
	if fx.get("cleansing", 0.0) > 0.2:
		for a2 in aphids:
			aphid_off.emit(to_global(_aphid_pos(a2)))
		aphids.clear()
		return
	# a quick brush of the finger knocks them off
	for f in _fingers:
		var fv: Vector2 = f.vel
		if fv.length() < 260.0:
			continue
		for i in range(aphids.size() - 1, -1, -1):
			var p := _aphid_pos(aphids[i])
			if p.distance_to(f.pos) < 80.0 and randf() < 0.5:
				aphid_off.emit(to_global(p))
				aphids.remove_at(i)

## A slug or two up out of the damp, after dark: they go for the low, soft
## leaves first.
func slug_up(count: int) -> void:
	var cands := _shown_nodes()
	if cands.is_empty():
		return
	cands.sort_custom(func(a, b): return nodes[a].birth < nodes[b].birth)
	var low := cands.slice(0, maxi(2, cands.size() / 2))
	for k in count:
		if slugs.size() >= 3:
			break
		slugs.append({"n": low[randi() % low.size()], "u": randf_range(0.1, 0.5), "side": -1.0 if randf() < 0.5 else 1.0,
			"ph": randf() * TAU, "dir": 1.0, "trail": 0.0})

## Stems that are grown and showing: walked from the root, leaving out
## anything cut (and all above it) or not yet sprouted. Works whether or not
## the plant has been posed. Indices into nodes.
func _shown_nodes() -> Array:
	var out := []
	if root_node.is_empty():
		return out
	var stack := [root_node]
	while not stack.is_empty():
		var n: Dictionary = stack.pop_back()
		if n.get("cut", false) and clock < float(n.get("regrow", 0.0)):
			continue
		if float(n.get("birth", 0.0)) >= clock:
			continue
		var i := nodes.find(n)
		if i >= 0:
			out.append(i)
		for k in n.kids:
			stack.append(k)
	return out

## Stems still standing. (A plant off screen isn't posed, so its stems all sit
## at the origin; for things that only need somewhere to be, posed doesn't
## matter: they'll be drawn where the stem is once it's seen.)
func _live_nodes(posed := true) -> Array:
	var out := []
	for i in nodes.size():
		var n: Dictionary = nodes[i]
		if n.get("cut", false):
			continue
		if posed and n.tip == n.base:
			continue
		if not posed and i == 0 and nodes.size() > 1:
			continue
		out.append(i)
	return out

## A wild one settles on a leaf for the day.
func ladybird_sit() -> void:
	var c := _shown_nodes()
	if c.is_empty() or ladybirds.size() >= 2:
		return
	ladybirds.append({"n": c[randi() % c.size()], "u": randf_range(0.3, 0.9), "side": -1.0 if randf() < 0.5 else 1.0,
		"ph": randf() * TAU, "dir": 1.0, "eat_t": 0.0, "fed": false, "idle_t": 0.0})

## Set down by hand at a point (global): it takes the nearest stem.
func ladybird_land(gp: Vector2) -> void:
	var lp := to_local(gp)
	var best := -1
	var best_d := 1e9
	var best_u := 0.5
	for i in _live_nodes():
		var n: Dictionary = nodes[i]
		var d: Vector2 = n.tip - n.base
		var nb: Vector2 = n.base
		var u := clampf((lp - nb).dot(d) / maxf(d.length_squared(), 0.01), 0.05, 0.95)
		var dd := (nb + d * u).distance_to(lp)
		if dd < best_d:
			best_d = dd
			best = i
			best_u = u
	if best < 0:
		ladybird_left.emit(gp)
		return
	ladybirds.append({"n": best, "u": best_u, "side": 1.0, "ph": randf() * TAU, "dir": 1.0, "eat_t": 0.0, "fed": true, "idle_t": 0.0})

func ladybird_at(gp: Vector2) -> int:
	var lp := to_local(gp)
	for i in range(ladybirds.size() - 1, -1, -1):
		if _aphid_pos(ladybirds[i]).distance_to(lp) < 44.0:
			return i
	return -1

func ladybird_off(i: int) -> Vector2:
	var gp := to_global(_aphid_pos(ladybirds[i]))
	ladybirds.remove_at(i)
	return gp

func _ladybirds(delta: float) -> void:
	for i in range(ladybirds.size() - 1, -1, -1):
		var lb: Dictionary = ladybirds[i]
		if not aphids.is_empty():
			# greenfly: go to the nearest and eat it
			lb.idle_t = 0.0
			lb.eat_t += delta
			if lb.eat_t > 2.2:
				lb.eat_t = 0.0
				var me := _aphid_pos(lb)
				var k := 0
				for j in aphids.size():
					if _aphid_pos(aphids[j]).distance_to(me) < _aphid_pos(aphids[k]).distance_to(me):
						k = j
				var a: Dictionary = aphids[k]
				lb.n = a.n
				lb.u = a.u
				lb.side = a.side
				aphid_off.emit(to_global(_aphid_pos(a)))
				aphids.remove_at(k)
		else:
			lb.u += lb.dir * delta * 0.03
			if lb.u > 0.95 or lb.u < 0.1:
				lb.dir = -lb.dir
			# one you brought, with nothing left to eat, goes on its way
			if lb.fed:
				lb.idle_t += delta
				if lb.idle_t > 5.0:
					ladybird_left.emit(to_global(_aphid_pos(lb)))
					ladybirds.remove_at(i)

func _slugs(delta: float) -> void:
	for sl in slugs:
		# a slow glide up the stem and back, leaving a shine
		sl.u += sl.dir * delta * 0.012
		sl.trail = minf(0.35, sl.trail + delta * 0.012)
		if sl.u > 0.95 or sl.u < 0.08:
			sl.dir = -sl.dir
			sl.trail = 0.0

## Which slug, if any, is under a point (global). Returns its index or -1.
func slug_at(gp: Vector2) -> int:
	var lp := to_local(gp)
	for i in range(slugs.size() - 1, -1, -1):
		if _aphid_pos(slugs[i]).distance_to(lp) < 40.0:
			return i
	return -1

## Picked off by hand. Where it was, for the little fall.
func slug_off(i: int) -> Vector2:
	var gp := to_global(_aphid_pos(slugs[i]))
	slugs.remove_at(i)
	return gp

## The night's damage from any left on: a leaf apiece, gone to lace.
func slugs_feed() -> int:
	var eaten := 0
	if not alive:
		slugs.clear()
		return 0
	var shown := _shown_nodes()
	for sl in slugs:
		if not shown.has(sl.n):
			continue                 # its stem was cut from under it
		var open := _leaves.filter(func(l): return not l.ref.get("cut", false))
		if open.is_empty():
			break
		pick_leaf(open[randi() % open.size()])
		stress = minf(1.0, stress + 0.05)
		eaten += 1
	slugs.clear()
	return eaten

func _aphid_pos(a: Dictionary) -> Vector2:
	var n: Dictionary = nodes[a.n] if a.n < nodes.size() else nodes[0]
	var d: Vector2 = n.tip - n.base
	var perp := Vector2(-d.y, d.x).normalized() if d.length() > 0.01 else Vector2.RIGHT
	return n.base.lerp(n.tip, a.u) + perp * a.side * (n.w * 0.5 + 5.0)

func _potion_effects(delta: float) -> float:
	var extra_droop := 0.0
	sleepy = move_toward(sleepy, minf(1.0, fx.get("sleep", 0.0)), delta * 0.4)
	gloss = move_toward(gloss, minf(1.0, fx.get("clarity", 0.0)), delta * 0.5)
	wind = lerpf(1.0, 0.25, minf(1.0, fx.get("courage", 0.0) + sleepy * 0.6))
	for v in fx.keys():
		var f: float = fx[v]
		match v:
			"vigour":
				clock += 0.02 * f * delta
			"warming":
				hydration = move_toward(hydration, 0.95, delta * 0.12 * f)
				lean_target = 0.0
			"soothing":
				hydration = move_toward(hydration, 0.85, delta * 0.2 * f)
				yellow = move_toward(yellow, 0.0, delta * 0.15 * f)
			"cleansing":
				yellow = move_toward(yellow, 0.0, delta * 0.3 * f)
			"courage":
				lean = move_toward(lean, 0.0, delta * 0.2)
			"binding":
				for n in nodes:
					if n.get("cut", false):
						n.regrow = minf(n.regrow, clock)
					for lf in n.leaves:
						if lf.cut:
							lf.regrow = minf(lf.regrow, clock)
					if not n.flower.is_empty() and n.flower.get("cut", false):
						n.flower.regrow = minf(n.flower.regrow, clock)
			"bane":
				yellow = move_toward(yellow, minf(0.95, f * 0.6), delta * 0.08)
				extra_droop = maxf(extra_droop, minf(0.8, f * 0.45))
		f -= delta * 0.012
		if f <= 0.0:
			fx.erase(v)
		else:
			fx[v] = f
	return maxf(extra_droop, sleepy * 0.55)

func _update_state(delta: float) -> void:
	var target := clampf(moisture * 1.35, 0.0, 1.0)
	hydration = move_toward(hydration, target, delta * (0.18 if target > hydration else 0.05))
	var potion_droop := _potion_effects(delta) if not fx.is_empty() or sleepy > 0.0 or gloss > 0.0 else 0.0
	_aphids(delta)
	_slugs(delta)
	_ladybirds(delta)
	var want_droop := maxf(clampf((0.42 - hydration) / 0.32, 0.0, 1.0), potion_droop)
	droop = lerpf(droop, want_droop, clampf(delta * 1.6, 0.0, 1.0))
	var over := clampf((moisture - 1.25) / 0.25, 0.0, 1.0)
	if not fx.has("bane"):
		yellow = lerpf(yellow, maxf(maxf(clampf((0.42 - hydration) / 0.32, 0.0, 1.0) * 0.8, over * 0.6), stress * 0.55), clampf(delta * 0.6, 0.0, 1.0))
	lean = move_toward(lean, lean_target, delta * 0.01 * growth_speed)
	if uprooting:
		clock = maxf(0.0, clock - delta * 1.6)
	else:
		var health := smoothstep(0.18, 0.5, hydration) * (1.0 - over * 0.7)
		var rate := 0.0075 * health * lerpf(0.35, 1.0, light) * growth_speed * (1.0 - minf(0.7, aphids.size() * 0.03)) * (1.0 - 0.6 * stress) * richness
		if clock < 0.18:
			rate *= 3.5
		clock += rate * delta
	if droop > 0.55 and not _was_wilted:
		_was_wilted = true
		wilted.emit()
	elif droop < 0.25 and _was_wilted:
		_was_wilted = false
		for n in nodes:
			n.omega -= _lean_sign(n) * (1.4 + n.depth * 0.6)
			for lf in n.leaves:
				lf.omega -= lf.side * 2.0
		perked.emit()

func _lean_sign(n: Dictionary) -> float:
	var s := sin(n.abs)
	if absf(s) < 0.05:
		return 1.0 if n.depth % 2 == 0 else -1.0
	return signf(s)

func _physics(delta: float) -> void:
	_rustle_cool -= delta
	var dt := minf(delta, 1.0 / 30.0)
	var rustle := 0.0
	var motion := 0.0
	for n in nodes:
		if n.tip == n.base:
			continue
		var k := maxf(10.0, 26.0 - n.depth * 5.0)
		var torque := 0.0
		for f in _fingers:
			var fv: Vector2 = f.vel
			var speed := fv.length()
			if speed < 20.0:
				continue
			var cp := Geometry2D.get_closest_point_to_segment(f.pos, n.base, n.tip)
			var d := cp.distance_to(f.pos)
			if d < 80.0:
				var dir: Vector2 = (n.tip - n.base).normalized()
				var fall := 1.0 - d / 80.0
				torque += dir.cross(fv) * 0.0016 * fall * (1.0 + n.depth * 0.5)
				rustle = maxf(rustle, fall * speed)
		n.omega += (-k * n.theta - 4.2 * n.omega + torque * 60.0) * dt
		n.theta = clampf(n.theta + n.omega * dt, -1.0, 1.0)
		motion = maxf(motion, absf(n.omega))
		for lf in n.leaves:
			var lt := 0.0
			if lf.has("pos") and not lf.cut:
				for f in _fingers:
					var fv2: Vector2 = f.vel
					if fv2.length() < 20.0:
						continue
					var d2: float = lf.pos.distance_to(f.pos)
					if d2 < lf.size * 0.9:
						lt += Vector2.from_angle(lf.wang - PI / 2).cross(fv2) * 0.004 * (1.0 - d2 / (lf.size * 0.9))
						rustle = maxf(rustle, fv2.length() * 0.6)
			lf.omega += (-38.0 * lf.theta - 5.0 * lf.omega + lt * 60.0) * dt
			lf.theta = clampf(lf.theta + lf.omega * dt, -1.2, 1.2)
			motion = maxf(motion, absf(lf.omega))
		if not n.flower.is_empty():
			var fl: Dictionary = n.flower
			fl.omega += (-20.0 * fl.theta - 3.0 * fl.omega) * dt
			fl.theta = clampf(fl.theta + fl.omega * dt, -1.0, 1.0)
			motion = maxf(motion, absf(fl.omega))
	_motion = motion
	if rustle > 160.0 and _rustle_cool <= 0.0:
		_rustle_cool = 0.12
		rustled.emit(clampf(rustle / 1400.0, 0.15, 1.0))

func _grow_frac(birth: float, span: float) -> float:
	return clampf((clock - birth) / span, 0.0, 1.0)

func _pose() -> void:
	_stems.clear()
	_leaves.clear()
	_flowers.clear()
	_pull_shown = lerpf(_pull_shown, pull, 0.35)
	var tug := Vector2(sin(t * 40.0) * 2.5 * _pull_shown, -_pull_shown * 34.0)
	_walk(root_node, tug, lean, 0)

func _rebirth(n: Dictionary, ref: float, base: float) -> void:
	n.birth = base + (n.birth - ref) * 0.6
	for lf in n.leaves:
		lf.birth = n.birth + 0.05
		lf.cut = false
	if not n.flower.is_empty():
		n.flower.birth = n.birth + 0.1
		n.flower.cut = false
	for k in n.kids:
		_rebirth(k, ref, base)

func _hide(n: Dictionary, base: Vector2) -> void:
	n.base = base
	n.tip = base
	for k in n.kids:
		_hide(k, base)

func _walk(n: Dictionary, base: Vector2, a: float, idx: int) -> void:
	if n.get("cut", false):
		if clock >= n.regrow:
			n.cut = false
			_rebirth(n, n.birth, clock)
		else:
			_hide(n, base)
			return
	var gr := _grow_frac(n.birth, 0.13)
	if gr <= 0.0:
		_hide(n, base)
		return
	var sway: float = sin(t * 1.35 + n.phase + n.depth * 0.7) * 0.022 * wind * (0.4 + n.depth * 0.35)
	var dro: float = droop * 0.17 * (0.6 + n.depth * 0.7) * _lean_sign(n) if idx > 0 or n.depth > 0 else 0.0
	var a2: float = a + n.ang + n.theta + sway + dro
	var length: float = n.len * _ease_out(gr) * (1.0 - droop * 0.06)
	var tip := base + Vector2(sin(a2), -cos(a2)) * length
	n.base = base
	n.tip = tip
	n.abs = a2
	_stems.append({"a": base, "b": tip, "w": n.w * (0.55 + 0.45 * gr) + 0.6, "depth": n.depth, "ang": a2})
	for lf in n.leaves:
		if lf.cut:
			if clock >= lf.regrow:
				lf.cut = false
				lf.birth = clock
			else:
				continue
		var lg := _grow_frac(lf.birth, 0.17)
		if lg <= 0.0:
			continue
		var hang: float = droop * 1.0 * lf.side
		var wang: float = a2 + lf.ang + lf.theta + sin(t * 2.1 + lf.phase) * 0.07 * wind + hang
		lf.wang = wang
		lf.pos = tip
		lf.draw_s = lf.size * _ease_back(lg) * (1.0 - droop * 0.12)
		_leaves.append({"pos": tip, "ang": wang, "s": lf.draw_s, "pts": lf.pts, "ref": lf})
	var i := 0
	for k in n.kids:
		_walk(k, tip, a2, idx + 1 if i == 0 else 0)
		i += 1
	if not n.flower.is_empty():
		var fl: Dictionary = n.flower
		if fl.get("cut", false):
			if clock >= fl.regrow:
				fl.cut = false
				fl.birth = clock
			else:
				return
		var fg := _grow_frac(fl.birth, 0.2)
		if fg > 0.0:
			var fa: float = a2 + fl.theta + sin(t * 1.8 + fl.phase) * 0.05 * wind + (droop + sleepy * 0.6) * 1.4 * _lean_sign(n)
			fl.pos = tip
			_flowers.append({"pos": tip, "ang": fa, "s": _ease_back(fg) * (1.0 - sleepy * 0.45), "phase": fl.phase, "ref": fl, "node": n})

static func _ease_out(x: float) -> float:
	return 1.0 - pow(1.0 - x, 3.0)

static func _ease_back(x: float) -> float:
	var c := 1.70158
	return 1.0 + (c + 1.0) * pow(x - 1.0, 3.0) + c * pow(x - 1.0, 2.0)

# ---------------------------------------------------------------- harvesting
## Nearest grown leaf to a global point, or {}.
func find_leaf(gp: Vector2) -> Dictionary:
	var p := to_local(gp)
	var best := {}
	var bd := 1e9
	for l in _leaves:
		var d := Vector2(sin(l.ang), -cos(l.ang))
		var c: Vector2 = l.pos + d * l.s * 0.5
		var dist := c.distance_to(p)
		if dist < l.s * 0.6 and dist < bd:
			bd = dist
			best = l
	return best

func find_flower(gp: Vector2) -> Dictionary:
	var p := to_local(gp)
	for f in _flowers:
		var size: float = g.flower.size * Genome.SCALE * f.s
		var c: Vector2 = f.pos + Vector2(sin(f.ang), -cos(f.ang)) * size * 0.4
		if c.distance_to(p) < size * 0.9 + 20.0:
			return f
	return {}

## Nearest stem segment within radius of a global point: the node, or {}.
func find_stem(gp: Vector2, radius: float) -> Dictionary:
	var p := to_local(gp)
	var best := {}
	var bd := radius
	for n in nodes:
		if n.tip == n.base or n.get("cut", false):
			continue
		var cp := Geometry2D.get_closest_point_to_segment(p, n.base, n.tip)
		var d := cp.distance_to(p)
		if d < bd:
			bd = d
			best = n
	return best

## A hard frost got at it: some of the leaves blacken and fall, and the
## plant is set back for a while.
func frost_bite(frac: float) -> void:
	var rng := RandomNumberGenerator.new()
	rng.seed = plant_seed + int(clock * 1000.0)
	for n in nodes:
		for lf in n.leaves:
			if not lf.cut and rng.randf() < frac:
				lf.cut = true
				lf.regrow = clock + 0.5
	stress = maxf(stress, 0.55)
	yellow = maxf(yellow, 0.4)

func near_base(gp: Vector2) -> bool:
	var lp := to_local(gp)
	if g.get("fungus", false):
		# a mushroom is short: only right at the foot, under the cap
		return alive and lp.y > -26.0 and lp.y < 30.0 and absf(lp.x) < 40.0
	return alive and lp.distance_to(Vector2(0, -30)) < 70.0

## A share of the plant taken. Up to a third a day it shrugs off.
func _take(frac: float) -> void:
	taken += frac
	if taken > 0.34:
		stress = clampf(maxf(stress, (taken - 0.34) * 2.0), 0.0, 1.0)

## Every leaf the plant has grown, picked or not.
func _all_leaves() -> int:
	var n := 0
	for nd in nodes:
		n += nd.leaves.size()
	return maxi(n, 1)

func pick_leaf(l: Dictionary) -> Dictionary:
	_take(1.0 / _all_leaves())
	var lf: Dictionary = l.ref
	lf.cut = true
	lf.regrow = clock + 0.22
	lf.omega += 6.0 * lf.side
	return {"kind": "leaf", "species": species_id, "pts": l.pts, "s": l.s, "ang": l.ang, "pos": to_global(l.pos)}

func pick_flower(f: Dictionary) -> Dictionary:
	_take(0.3 / maxf(1.0, _flowers.size()))
	var fl: Dictionary = f.ref
	fl.cut = true
	fl.regrow = clock + 0.3
	var n: Dictionary = f.node
	n.omega += 3.0
	return {"kind": "flower", "species": species_id, "ang": f.ang, "s": f.s, "phase": f.phase, "pos": to_global(f.pos)}

## Cut a stem: the node and everything above it becomes a sprig.
func cut_node(n: Dictionary) -> Dictionary:
	var anchor: Vector2 = n.base
	var snap := _snapshot(n, anchor)
	_take(float(snap.leaves.size()) / _all_leaves())
	n.cut = true
	n.regrow = clock + 0.3
	snap.kind = "sprig"
	snap.pos = to_global(anchor)
	snap.seed = plant_seed
	return snap

func uproot() -> Dictionary:
	var snap := _snapshot(root_node, Vector2.ZERO)
	snap.kind = "plant"
	snap.pos = to_global(Vector2.ZERO)
	# enough to set it in a pot again and have it come up the same plant,
	# with the same leaves missing
	snap.clock = clock
	snap.seed = plant_seed
	snap.cuts = cuts_to_save()
	snap.taken = taken
	alive = false
	clear_visitors()
	return snap

## Slugs and ladybirds go when the plant does.
func clear_visitors() -> void:
	slugs.clear()
	for lb in ladybirds:
		ladybird_left.emit(to_global(_aphid_pos(lb)))
	ladybirds.clear()

func _snapshot(n: Dictionary, anchor: Vector2) -> Dictionary:
	var stems := []
	var leaves := []
	var flowers := []
	var stack := [n]
	while not stack.is_empty():
		var m: Dictionary = stack.pop_back()
		if m.tip == m.base:
			continue
		stems.append({"a": m.base - anchor, "b": m.tip - anchor, "w": m.w, "depth": m.depth, "ang": m.abs})
		for lf in m.leaves:
			if not lf.cut and lf.has("pos") and lf.get("draw_s", 0.0) > 3.0:
				leaves.append({"pos": lf.pos - anchor, "ang": lf.wang, "s": lf.draw_s, "pts": lf.pts})
		if not m.flower.is_empty() and not m.flower.get("cut", false) and m.flower.has("pos"):
			if _grow_frac(m.flower.birth, 0.2) > 0.5:
				flowers.append({"pos": m.flower.pos - anchor, "ang": m.abs, "s": 1.0, "phase": m.flower.phase})
		for k in m.kids:
			stack.append(k)
	return {"species": species_id, "stems": stems, "leaves": leaves, "flowers": flowers}

# ---------------------------------------------------------------- drawing
## A seed pod where a pollinated flower was.
func _draw_pod(f: Dictionary) -> void:
	var d := Vector2(sin(f.ang), -cos(f.ang))
	var c: Vector2 = f.pos + d * 30.0
	var pod := PackedVector2Array()
	for k in 16:
		var a := TAU * k / 16.0
		pod.append(c + d * cos(a) * 32.0 + Vector2(-d.y, d.x) * sin(a) * 19.0)
	draw_line(f.pos, c, g.stem_color, 3.0, true)
	draw_colored_polygon(pod, Color("9a7a48"))
	var outline := pod.duplicate()
	outline.append(pod[0])
	draw_polyline(outline, Color("5a4026"), 2.0, true)
	for k in 3:
		var off := (k - 1) * 6.0
		draw_line(c - d * 26.0 + Vector2(-d.y, d.x) * off * 1.3, c + d * 26.0 + Vector2(-d.y, d.x) * off * 1.3, Color("6e5230"), 2.0, true)
	draw_circle(c + d * 32.0, 4.0, Color("5a4026"), true, -1.0, true)

## Pollen from another plant on one of this plant's flowers.
func pollinate(f: Dictionary, donor: String) -> void:
	var fr: Dictionary = f.ref
	if fr.has("seed"):
		return
	fr["pollen"] = donor
	var n: Dictionary = f.node
	n.omega += 1.5

## Dawn: pollinated flowers have set seed, and the plant has rested.
func ripen() -> void:
	taken = 0.0
	stress *= 0.5
	for n in nodes:
		var fl: Dictionary = n.flower
		if not fl.is_empty() and fl.has("pollen") and not fl.get("cut", false):
			fl["seed"] = {"a": species_id, "b": fl.pollen}
			fl.erase("pollen")

## Take the ripe pod: returns the cross it carries.
func take_seeds(f: Dictionary) -> Dictionary:
	var fr: Dictionary = f.ref
	var sd: Dictionary = fr.get("seed", {})
	fr.erase("seed")
	fr.cut = true
	fr.regrow = clock + 0.3
	return sd

## Which parts have been taken and when they grow back.
func cuts_to_save() -> Array:
	var out := []
	for i in nodes.size():
		var n: Dictionary = nodes[i]
		var e := {}
		if n.get("cut", false):
			e["n"] = n.regrow
		var lc := []
		for k in n.leaves.size():
			if n.leaves[k].cut:
				lc.append([k, n.leaves[k].regrow])
		if not lc.is_empty():
			e["l"] = lc
		if not n.flower.is_empty() and n.flower.get("cut", false):
			e["f"] = n.flower.regrow
		if not n.flower.is_empty() and n.flower.has("pollen"):
			e["p"] = n.flower.pollen
		if not n.flower.is_empty() and n.flower.has("seed"):
			e["s"] = n.flower.seed
		if not e.is_empty():
			e["i"] = i
			out.append(e)
	return out

func cuts_restore(list: Array) -> void:
	for e in list:
		var i: int = e.i
		if i >= nodes.size():
			continue
		var n: Dictionary = nodes[i]
		if e.has("n"):
			n.cut = true
			n.regrow = e.n
		for lk in e.get("l", []):
			if lk[0] < n.leaves.size():
				n.leaves[lk[0]].cut = true
				n.leaves[lk[0]].regrow = lk[1]
		if e.has("f") and not n.flower.is_empty():
			n.flower.cut = true
			n.flower.regrow = e.f
		if e.has("p") and not n.flower.is_empty():
			n.flower["pollen"] = e.p
		if e.has("s") and not n.flower.is_empty():
			n.flower["seed"] = e.s

func leaf_color() -> Color:
	var c: Color = g.leaf_color
	return c.lerp(Color("b8a24a"), yellow * 0.55).lerp(Color("8a8a6a"), droop * 0.15)

func _draw() -> void:
	if not alive:
		return
	var sc: Color = g.stem_color
	sc = sc.lerp(Color("9a8a4a"), yellow * 0.4)
	for s in _stems:
		PlantArt.draw_stem(self, s.a, s.b, s.w, s.ang, sc, g, s.depth)
	var lc := leaf_color()
	for l in _leaves:
		PlantArt.draw_leaf_fast(self, l.pos, l.ang, l.s, l.ref, lc)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
	for sl in slugs:
		_draw_slug(sl)
	for lb in ladybirds:
		draw_ladybird(self, _aphid_pos(lb), (nodes[lb.n].tip - nodes[lb.n].base).angle() if lb.n < nodes.size() else 0.0, t + float(lb.ph))
	for a in aphids:
		var ap := _aphid_pos(a)
		var wig := sin(t * 3.0 + a.ph) * 0.8
		draw_colored_polygon(Pot.ellipse(ap + Vector2(wig, 0), 8.0, 5.4, 0.0, TAU, 12), Color("3f4d1e"))
		draw_colored_polygon(Pot.ellipse(ap + Vector2(wig, -0.5), 6.8, 4.4, 0.0, TAU, 12), Color("c2d65a"))
		draw_circle(ap + Vector2(wig - 5.5, -1.0), 2.4, Color("3e4a22"), true, -1.0, true)
		draw_circle(ap + Vector2(wig + 2.0, -2.0), 1.6, Color(1, 1, 0.9, 0.7), true, -1.0, true)
	if gloss > 0.02:
		var i := 0
		for l in _leaves:
			i += 1
			if i % 2 == 0:
				var d := Vector2(sin(l.ang), -cos(l.ang))
				var gl := 0.5 + 0.5 * sin(t * 3.0 + i * 1.7)
				draw_circle(l.pos + d * l.s * 0.45 + Vector2(-2, -2), 3.0 + gl * 2.0, Color(1, 1, 0.9, gloss * gl * 0.8), true, -1.0, true)
	for f in _flowers:
		var fr: Dictionary = f.ref
		if fr.has("seed"):
			_draw_pod(f)
			continue
		PlantArt.draw_flower(self, g, f.pos, f.ang, f.s, t, f.phase, droop, yellow, 1.0, true)
		if fr.has("pollen"):
			# dusted with someone else's pollen
			var d := Vector2(sin(f.ang), -cos(f.ang))
			for k in 7:
				var a := TAU * k / 7.0 + t * 0.3
				draw_circle(f.pos + d * 16.0 + Vector2(cos(a), sin(a)) * 12.0, 2.6, Color(1.0, 0.85, 0.3, 0.85), true, -1.0, true)
	if _pull_shown > 0.05:
		# roots straining out of the soil
		for i in 5:
			var x := (i - 2) * 9.0
			draw_line(Vector2(x * 0.3, -_pull_shown * 34.0), Vector2(x, 6.0), Color(0.45, 0.32, 0.2, _pull_shown), 2.0, true)

func _draw_slug(sl: Dictionary) -> void:
	var n: Dictionary = nodes[sl.n] if sl.n < nodes.size() else nodes[0]
	var d: Vector2 = n.tip - n.base
	if d.length() < 0.01:
		return
	var along: Vector2 = d.normalized() * float(sl.dir)
	var p := _aphid_pos(sl)
	# the silver trail it leaves behind
	var back := _aphid_pos({"n": sl.n, "u": clampf(sl.u - sl.dir * sl.trail, 0.0, 1.0), "side": sl.side})
	draw_line(back, p, Color(0.85, 0.88, 0.95, 0.35), 3.0, true)
	var ang: float = along.angle()
	var stretch: float = 1.0 + 0.08 * sin(t * 1.6 + float(sl.ph))
	draw_set_transform(p, ang, Vector2(stretch, 1.0 / stretch) * 1.35)
	var body := Pot.ellipse(Vector2(-2, 0), 15.0, 5.5, 0.0, TAU, 16)
	draw_colored_polygon(body, Color("4a3a2c"))
	draw_colored_polygon(Pot.ellipse(Vector2(-4, -1.4), 11.0, 3.0, 0.0, TAU, 12), Color("6e5a44"))
	# the mantle, and the two eye stalks feeling about
	draw_colored_polygon(Pot.ellipse(Vector2(5, -0.5), 6.5, 4.6, 0.0, TAU, 12), Color("5a4836"))
	var wv: float = sin(t * 2.3 + float(sl.ph)) * 1.5
	draw_line(Vector2(11, -1), Vector2(19, -6 + wv), Color("4a3a2c"), 1.6, true)
	draw_line(Vector2(11, 0), Vector2(19, 3 - wv), Color("4a3a2c"), 1.6, true)
	draw_circle(Vector2(19, -6 + wv), 1.4, Color("2a2018"), true, -1.0, true)
	draw_circle(Vector2(19, 3 - wv), 1.4, Color("2a2018"), true, -1.0, true)
	# wet: a glint along its back
	draw_line(Vector2(-12, -3.2), Vector2(4, -3.6), Color(1, 1, 1, 0.45), 1.6, true)
	draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)

## A ladybird, drawn on any canvas: red wing cases, black spots, black head.
static func draw_ladybird(ci: CanvasItem, p: Vector2, ang: float, tt: float, k := 1.3) -> void:
	ci.draw_set_transform(p, ang + sin(tt * 1.7) * 0.15, Vector2.ONE * k)
	ci.draw_colored_polygon(Pot.ellipse(Vector2(1, 1), 8.0, 7.0, 0.0, TAU, 14), Color(0, 0, 0, 0.25))
	ci.draw_colored_polygon(Pot.ellipse(Vector2.ZERO, 7.5, 6.5, 0.0, TAU, 16), Color("c62a1c"))
	ci.draw_line(Vector2(-7, 0), Vector2(6, 0), Color("1e1410"), 1.2, true)
	for sp in [Vector2(-3.5, -3.0), Vector2(-3.5, 3.0), Vector2(1.5, -3.6), Vector2(1.5, 3.6), Vector2(-6.0, 0.0)]:
		ci.draw_circle(sp, 1.5, Color("1e1410"), true, -1.0, true)
	ci.draw_colored_polygon(Pot.ellipse(Vector2(7.0, 0), 3.4, 4.2, 0.0, TAU, 10), Color("1e1410"))
	ci.draw_circle(Vector2(7.8, -2.0), 0.9, Color(1, 1, 1, 0.9), true, -1.0, true)
	ci.draw_circle(Vector2(7.8, 2.0), 0.9, Color(1, 1, 1, 0.9), true, -1.0, true)
	ci.draw_circle(Vector2(-2.0, -2.6), 1.6, Color(1, 1, 1, 0.45), true, -1.0, true)
	ci.draw_set_transform(Vector2.ZERO, 0.0, Vector2.ONE)
