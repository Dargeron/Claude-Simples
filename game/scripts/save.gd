class_name SaveGame
extends RefCounted
## Writes the whole workshop to disk and brings it back: plants, every loose
## herb, the brew, the fire, the bottles and their labels, the notebook.

# (tests may point this elsewhere, so several can run side by side)
static var PATH: String = OS.get_environment("SIMPLES_SAVE") if OS.get_environment("SIMPLES_SAVE") != "" else "user://simples.save"
const VERSION := 1

static func exists() -> bool:
	return FileAccess.file_exists(PATH)

static func wipe() -> void:
	if exists():
		DirAccess.remove_absolute(ProjectSettings.globalize_path(PATH))

static func save(g) -> void:
	var h: Hearth = g.hearth
	var d := {"v": VERSION, "day_t": g.day_t, "day": g.day, "world_x": g.world.position.x if not g._zoom_active else g._zoom_base.x, "in_cellar": g.in_cellar}
	var pots := []
	for e in g.pots:
		var pl: Plant = e.plant
		var pt: Pot = e.pot
		pots.append({"slot": e.slot, "species": pl.species_id, "seed": pl.plant_seed, "clock": pl.clock, "alive": pl.alive,
			"moisture": pt.moisture, "hydration": pl.hydration, "yellow": pl.yellow, "lean": pl.lean, "fx": pl.fx, "cuts": pl.cuts_to_save(), "aphids": pl.aphids, "stress": pl.stress, "taken": pl.taken, "picked_once": pl.picked_once, "announced": pl.announced,
			"compost": pt.compost, "taint": pt.taint, "days": pt.days})
	d.pots = pots
	d.lane = g.lane.to_save()
	d.river = g.river.to_save()
	d.cellar = g.cellar.to_save()
	d.pail = g.pail.to_save()
	d.weather = g.weather.today
	d.storm = g.weather.storm
	var herbs := []
	for hb in g.herbs:
		var herb: Herb = hb
		if not is_instance_valid(herb) or herb.held:
			continue
		var sv := herb.to_save()
		if herb.hung:
			sv.state = "rack"
			sv.peg = herb.get_meta("peg", 0)
		elif herb == h.board.item:
			sv.state = "board"
		elif herb.in_basket:
			sv.state = "basket"
			sv.pos = g.basket.to_local(herb.global_position)
		else:
			sv.state = "loose"
		herbs.append(sv)
	# the one in the glass of water, if any
	if h.glass.herb != null and is_instance_valid(h.glass.herb):
		var gsv: Dictionary = h.glass.herb.to_save()
		gsv.state = "glass"
		gsv.glass = h.glass.to_save()
		herbs.append(gsv)
	d.herbs = herbs
	var mi := []
	for herb in h.mortar.items:
		mi.append(herb.to_save())
	d.mortar = {"items": mi, "grind": h.mortar.grind}
	d.tools = h.tools_to_save()
	d.slug_day = g._slug_day
	d.honey_day = g._honey_day
	d.slug_said = g._slug_said
	d.basket = g.basket.position
	d.can = g.can.rest_pos
	d.shears = g.shears.rest_pos
	var b: Brew = h.cauldron.brew
	d.brew = {"water": b.water, "temp": b.temp, "parts": b.parts, "impurity": b.impurity, "scum": b.scum, "scorch": b.scorch, "stir": b.stir_angle,
		"honey": b.honey, "spirit": b.spirit, "reacted": b.reacted_set, "awake": b.awake}
	d.fire = {"fuel": h.fire.fuel, "embers": h.fire.embers, "logs": h.fire.logs.size()}
	d.crock = h.crock.to_save()
	d.jars = h.jars.map(func(j): return j.to_save())
	d.almanac = h.almanac.marks
	d.stores = {"honey": h.honey.level, "spirit": h.spirit.level}
	d.alembic = h.alembic.to_save()
	var bottles := []
	for bt in h.bottles:
		var bo: Bottle = bt
		bottles.append({"shape": bo.shape, "level": bo.level, "content": bo.content, "cork": bo.cork, "label": bo.label,
			"pos": bo.position if bo.resting else Vector2(bo.position.x, g._surface_y(bo.position.x))})
	d.bottles = bottles
	var woods := []
	for w in h.woods:
		if is_instance_valid(w):
			woods.append(w.position)
	d.woods = woods
	d.book = g.paper.book
	d.herbal_marks = g.paper.herbal_marks
	d.shop = g.shop.to_save()
	d.cat_met = g.cat.met
	d.announced = g.announced_crosses
	d.stove = g.stove.to_save()
	var seeds := []
	for sp in g.packets:
		seeds.append({"id": sp.species_id, "n": sp.seeds, "wild": sp.wild, "label": sp.label, "dodgy": sp.dodgy})
	d.packets = seeds
	d.hybrids = Genome.hybrids_to_save()
	d.brush = g.brush.rest_pos
	# written aside and then moved into place, so a save cut short (the app
	# killed mid-write) never leaves a broken file where the good one was
	var tmp := PATH + ".tmp"
	var f := FileAccess.open(tmp, FileAccess.WRITE)
	if f:
		f.store_var(d)
		f.close()
		if DirAccess.rename_absolute(tmp, PATH) != OK:
			# (some filesystems won't rename over a file)
			DirAccess.remove_absolute(PATH)
			DirAccess.rename_absolute(tmp, PATH)

static func _read(path: String):
	if not FileAccess.file_exists(path):
		return null
	var f := FileAccess.open(path, FileAccess.READ)
	if not f:
		return null
	var d = f.get_var()
	f.close()
	return d

static func load_into(g) -> bool:
	if not exists():
		return false
	var d = _read(PATH)
	var sound: bool = typeof(d) == TYPE_DICTIONARY and d.get("v", 0) == VERSION
	if not sound:
		# the save is damaged: fall back on the copy kept at the last good load
		d = _read(PATH + ".bak")
		if typeof(d) != TYPE_DICTIONARY or d.get("v", 0) != VERSION:
			return false
	else:
		# keep a copy of what we found, in case this build trips over it
		DirAccess.copy_absolute(PATH, PATH + ".bak")
	var h: Hearth = g.hearth
	Genome.hybrids_restore(d.get("hybrids", {}))
	g.day_t = d.get("day_t", 0.05)
	g.day = d.get("day", 1)
	# plants
	var pots: Array = d.get("pots", [])
	for i in mini(pots.size(), g.pots.size()):
		var sv: Dictionary = pots[i]
		var e: Dictionary = g.pots[i]
		var pl: Plant = e.plant
		var pt: Pot = e.pot
		if not Genome.SPECIES.has(sv.get("species", "")):
			continue
		e.slot = sv.get("slot", e.slot)
		pl.set_species(sv.species, sv.get("clock", 1.0), sv.get("seed", -1))
		pl.alive = sv.get("alive", true)
		pl.hydration = sv.get("hydration", 0.8)
		pl.yellow = sv.get("yellow", 0.0)
		pl.lean = sv.get("lean", 0.0)
		pl.fx = sv.get("fx", {})
		pl.cuts_restore(sv.get("cuts", []))
		pl.aphids = sv.get("aphids", [])
		pl.stress = sv.get("stress", 0.0)
		pt.compost = sv.get("compost", 0.0)
		pt.days = sv.get("days", 0)
		pt.taint = sv.get("taint", 0.0)
		pl.taken = sv.get("taken", 0.0)
		pl.picked_once = sv.get("picked_once", true)
		pl.announced = sv.get("announced", true)
		pt.moisture = sv.get("moisture", 0.7)
		pt.empty = not pl.alive
		g._place_pot(e, g.slots[e.slot])
	g.season = Seasons.of_day(g.day)
	g.set_glass_season(g.season)
	g.lane.set_season(g.season)
	g.lane.restore(d.get("lane", []))
	g.river.set_season(g.season)
	g.river.restore(d.get("river", []))
	g.cellar.restore(d.get("cellar", []))
	var pd: Dictionary = d.get("pail", {})
	g.pail.restore(pd)
	if pd.has("pos"):
		g.pail.position = pd.pos
		g.pail.resting = false
	g.weather.today = d.get("weather", "fair")
	g.weather.storm = d.get("storm", false)
	g.weather.winter = g.season == "winter"
	for e in g.pots:
		e.plant.growth_speed = Seasons.growth(g.season)
	# herbs
	g.basket.position = d.get("basket", g.basket.position)
	for sv in d.get("herbs", []):
		var herb: Herb = g._restore_herb(sv)
		match sv.get("state", "loose"):
			"basket":
				herb.in_basket = true
				herb.global_position = g.basket.to_global(sv.get("pos", Vector2.ZERO))
				g.basket.items.append(herb)
			"board":
				h.board.item = herb
				herb.in_basket = true
			"rack":
				var peg: int = sv.get("peg", 0)
				if g.rack.pegs[peg] == null:
					g.rack.pegs[peg] = herb
					herb.hung = true
					herb.in_basket = true
					herb.set_meta("peg", peg)
			"glass":
				g.herbs.erase(herb)
				h.glass.restore(herb, sv.get("glass", {}))
	for sv in d.get("mortar", {}).get("items", []):
		var herb2 := Herb.new()
		h.mortar.contents.add_child(herb2)
		herb2.restore(sv)
		herb2.in_basket = true
		h.mortar.items.append(herb2)
	h.mortar.grind = d.get("mortar", {}).get("grind", 0.0)
	h.tools_restore(d.get("tools", {}))
	g._slug_day = d.get("slug_day", -1)
	g._honey_day = d.get("honey_day", -100)
	g._slug_said = d.get("slug_said", -1)
	# tools
	g.can.rest_pos = d.get("can", g.can.rest_pos)
	g.can.position = g.can.rest_pos
	g.shears.rest_pos = d.get("shears", g.shears.rest_pos)
	g.shears.position = g.shears.rest_pos
	# brew and fire
	var bd: Dictionary = d.get("brew", {})
	var b: Brew = h.cauldron.brew
	b.water = bd.get("water", 0.8)
	b.temp = bd.get("temp", 0.3)
	b.parts = bd.get("parts", [])
	b.impurity = bd.get("impurity", 0.0)
	b.scum = bd.get("scum", 0.0)
	b.scorch = bd.get("scorch", 0.0)
	b.stir_angle = bd.get("stir", 0.0)
	b.honey = bd.get("honey", 0.0)
	b.spirit = bd.get("spirit", 0.0)
	# what has already happened in this pot doesn't happen again on waking
	b.reacted_set = bd.get("reacted", {})
	if not bd.has("reacted"):
		for r in Brew.REACTIONS:
			b.reacted_set["%s.%s+%s.%s" % [r[0], r[1], r[2], r[3]]] = true
	b._awake_prev = bd.get("awake", {}).duplicate()
	b.step(0.01, 0.0, 0.0)
	var fd: Dictionary = d.get("fire", {})
	h.fire.logs.clear()
	h.fire.fuel = 0.0
	for k in int(fd.get("logs", 1)):
		h.fire.add_log(true)
	h.fire.fuel = fd.get("fuel", 1.0)
	h.fire.embers = fd.get("embers", 1.0)
	h.crock.restore(d.get("crock", {}))
	h.almanac.marks = d.get("almanac", {})
	var jd: Array = d.get("jars", [])
	for i in mini(jd.size(), h.jars.size()):
		h.jars[i].restore(jd[i])
	var sd: Dictionary = d.get("stores", {})
	h.honey.level = sd.get("honey", h.honey.level)
	h.spirit.level = sd.get("spirit", h.spirit.level)
	h.alembic.restore(d.get("alembic", {}))
	# bottles
	var bl: Array = d.get("bottles", [])
	while h.bottles.size() < bl.size():
		h.add_bottle()
	for i in mini(bl.size(), h.bottles.size()):
		var sv2: Dictionary = bl[i]
		var bo: Bottle = h.bottles[i]
		bo.level = sv2.get("level", 0.0)
		bo.content = sv2.get("content", {})
		bo.cork = sv2.get("cork", false)
		bo.label = sv2.get("label", [])
		bo.position = sv2.get("pos", bo.position)
		bo.resting = true
		bo.set_meta("placed", true)
	for wp in d.get("woods", []):
		h.spawn_wood(wp)
	g.paper.book = d.get("book", g.paper.book)
	var marks: Array = d.get("herbal_marks", []).duplicate()
	# an older herbal had fewer pages: notes made on its blank last page
	# belong on the blank last page still, not over a page added since
	var old_blank: int = marks.size() - 1
	var new_blank: int = g.paper.herbal_marks.size() - 1
	if old_blank >= 0 and old_blank < new_blank:
		while marks.size() <= new_blank:
			marks.append([])
		marks[new_blank] = marks[old_blank]
		marks[old_blank] = []
	for i in mini(marks.size(), g.paper.herbal_marks.size()):
		g.paper.herbal_marks[i] = marks[i]
	g.shop.restore(d.get("shop", {}))
	g.cat.met = d.get("cat_met", false)
	g.announced_crosses = d.get("announced", {})
	g.stove.restore(d.get("stove", {}))
	var seeds: Array = d.get("seeds", [])
	for i in mini(seeds.size(), g.packets.size()):
		g.packets[i].seeds = seeds[i]
	var pk: Array = d.get("packets", [])
	for i in pk.size():
		var e2: Dictionary = pk[i]
		if not Genome.SPECIES.has(e2.get("id", "")):
			continue
		var sp: SeedPacket
		if i < g.packets.size():
			sp = g.packets[i]
			sp.species_id = e2.id
			sp.seeds = e2.get("n", 0)
		else:
			sp = g._add_packet(e2.id, e2.get("n", 0))
		sp.wild = e2.get("wild", false)
		sp.dodgy = e2.get("dodgy", false)
		sp.label = e2.get("label", [])
	g._layout_packets()
	g.shop.morning(g.day)
	g.brush.rest_pos = d.get("brush", g.brush.rest_pos)
	g.brush.position = g.brush.rest_pos
	var wx: float = d.get("world_x", 0.0)
	g.in_cellar = d.get("in_cellar", false)
	g.world.position.x = wx
	g._clamp_world()
	return true
