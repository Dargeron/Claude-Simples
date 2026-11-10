# Bottles: eight hand-blown apothecary bottles for the dresser

`Bottles.fbx` holds eight bottle shapes for the finished potions on the dresser by the door. They would replace the one round flask that `Bottle.cs` builds in code (a 0.045 m sphere with a neck, a cork and a paper label). Each bottle has a glass body, the potion inside as its own mesh (which the game recolours), a stopper, and a paper label or tag. The aim is a witch's shelf: leaning, lumpy, crooked-necked, no two alike, and readable at 1 to 2 m.

They are made by `tools/blender/unity/bottles.py`, using the room's own kit (`concepts/house_kit.py`, `lib.py`) and exporter (`unity/unity_export.py`: `bake()` then `export()`, unchanged, with no `merge()`). It is built the same way as `apparatus.py`: a `piece()`/`grab()` per bottle, `tag(...)` on everything, one join per material kind per bottle, and the half turn before export.

```bash
BOTTLES_PREVIEWS=art/staging/bottles/previews BOTTLES_STATS=art/staging/bottles/Bottles_stats.json \
  xvfb-run -a blender -b --factory-startup --python tools/blender/unity/bottles.py -- art/staging/bottles/Bottles.fbx
```

- A build takes about a second, or 35 with previews.
- It is deterministic: every random choice uses a fixed seed. The FBX differs between builds only in its timestamp.
- `Bottles_stats.json` lists every name, triangle count, height, radius, bound, fill height and label position.
- After building, the script checks each bottle and prints `PROBLEMS 0` if all is well:
  - the potion sits inside the glass with at least 0.6 mm to spare;
  - labels and tags are outside the glass, and cords press in by at most 0.6 mm;
  - the lowest point is exactly z = 0.
- **Nothing here has been opened in Unity.** No editor was run.

## The naming contract

```
Bottles (FBX root)
  Bottle<N>                  N = 0..7: an empty. Its origin is the centre of the bottle's base, on the shelf
    Bottle<N>__Glass         the glass: one closed shell (lugs included). Bottle6 has none
    Bottle<N>__Ink           stopper, wax, label, tag, cords; and Bottle6's stoneware body
    Bottle<N>__Contents      the potion: Living kind, vertex colour b0b0b0 (neutral grey)
```

- **Material:** the kind is the text after the last `__`. Use `Glass` → Print Glass, `Ink` → Print Ink, and `Contents` → Print Living. `LabSceneBuilder` picks materials by `name.Split('_')[0]`, which here would give `Bottle0`, so use `name.Substring(name.LastIndexOf("__") + 2)` instead (the apparatus has the same note).
- **Recolouring:** find the child named `Bottle<N>__Contents` and tint it with the potion's colour. It is the only Living mesh in each bottle, so all of it is potion and nothing else is touched. Bottle6's Contents is two things: the fill hidden inside the jar, and two runs of potion down the outside from under the stopper.
- **Bottle6 is stoneware and has no `__Glass` child.** Code that looks up `Bottle<N>__Glass` must allow it to be missing.
- **Placing a bottle:** instantiate the `Bottle<N>` empty and set its position to the shelf spot (`Bottles.Stand`'s `at`), with rotation identity and scale 1.
  - In the file the bottles stand 0.2 m apart along one line so they can be looked at. That layout means nothing.
  - Every mesh child sits at local (0, 0, 0) relative to its empty, and every rotation and scale in the file is identity (checked by parsing the FBX, see below).
- **Print data** is baked exactly as for the room:
  - vertex rgb is the tone, or the tint for Contents;
  - vertex alpha is (class + 0.5) / 16;
  - UV0 "Lines" holds the carved-line coordinates in metres, in each bottle's own frame;
  - UV1 "Place" is 0 (indoors).
- **Classes used:**

  | Class | Number | Used for |
  |---|---|---|
  | GLASS | 8 | glass |
  | LIVING | 12 | potion |
  | WOOD | 1 | cork |
  | PAPERC | 14 | labels and tags |
  | CLOTH | 10 | cords, parchment |
  | STONE | 3 | Bottle6's jar and stopper |
  | DEFAULT | 0 | sealing wax |

  Nothing uses SNOW (6), PINE (7) or SKY (15).

## Axes and scale (verified)

- **Modelling frame:** each bottle stands with its base centre at the origin, Blender +Z up, and its label toward Blender **-Y**.
- **The half turn:** just before export, each bottle's meshes are turned 180° about Z, about the bottle's own origin, as `apparatus.py` does. In the FBX the labels therefore face Blender +Y.
- **The export** (`unity_export.export`: axis_up Y, axis_forward -Z, bake_space_transform) maps Blender (x, y, z) to Unity (-x, z, -y). This is `LabSceneBuilder.B()`. Combined with the turn, **a point modelled at (x, y, z) lands at Unity (x, z, y)** in the bottle's frame: y up, the base on y = 0.
- **Labels and tags face Unity local -z.** The dresser stands on the south wall (`B(0.6, -3.72, 0.6)`, so Unity z 3.72, with the wall at z 4). The shelf starts at `B(0.02, -3.56, 1.2)`. So with no rotation the labels face the room. The pilgrim flask's broad faces also face ±z, so its width runs along the shelf.
  - An aside: today's `Bottle.cs` puts its label at local +z (0.044), which on this dresser faces the wall.
- **How this was checked:** I read `Bottles.fbx` with Blender's own FBX parser (`io_scene_fbx.parse_fbx`) and applied Unity's handedness flip on import ((x, y, z) → (-x, y, z)):
  - GlobalSettings are the same as `Apparatus.fbx` and `LabRoom.fbx`: UpAxis Y+, FrontAxis Z+, CoordAxis X+, UnitScaleFactor 100. The vertex values are in metres (a bottle is about 0.1 across).
  - All 24 mesh models have translation 0, rotation 0 and scale 1. All 8 empties have rotation 0 and scale 1.
  - Every bottle's lowest point (its glass, or Bottle6's stoneware) is at Unity y = 0.000, and its top is at the height in the table below.
  - Every `__Ink` mesh reaches further toward -z than +z, because of its label or tag. For example, Bottle0's Ink runs z -0.055..0.012, and Bottle7's runs -0.060..0.015.
  - Bottle4's (the pilgrim flask's) Contents run x -0.052..0.053 but only z -0.025..0.027: it is broad along Unity x.
  - Bottle6's Contents centre is at z -0.018, where the runs of potion are at the front.
  - This was not confirmed inside Unity itself.
- **Units:** metres throughout.

## The bottles

All sizes are in metres, in Unity bottle-local axes: x along the shelf, y up, z toward the wall (the label faces -z).

- **Height:** the top of the stopper.
- **Radius:** the largest horizontal distance of any vertex from the origin (glass, label, tag, lugs, everything). Use it for spacing.
- **Triangles:** counted after triangulation. The budget was under 600 per bottle; the eight together have 4,180.

| N | Shape | Height | Radius | x extent | z extent | Triangles: Glass / Ink / Contents = total | Potion (y) | Label centre (x, y, z) |
|---|---|---|---|---|---|---|---|---|
| 0 | squat round flask | 0.138 | 0.055 | -0.053..0.052 | -0.055..0.051 | 308 / 92 / 112 = **512** | 0.005..0.058 | (0.00, 0.040, -0.051) |
| 1 | tall narrow phial | 0.193 | 0.024 | -0.023..0.020 | -0.023..0.022 | 240 / 124 / 72 = **436** | 0.006..0.098 | (0.00, 0.070, -0.020) |
| 2 | square case bottle | 0.161 | 0.042 | -0.035..0.031 | -0.033..0.032 | 288 / 176 / 64 = **528** | 0.006..0.075 | (0.00, 0.058, -0.031) |
| 3 | gourd | 0.189 | 0.050 | -0.046..0.046 | -0.048..0.047 | 288 / 138 / 120 = **546** | 0.005..0.100 | tag (0.00, 0.070, -0.035) |
| 4 | pilgrim flask | 0.159 | 0.056 | -0.055..0.056 | -0.029..0.029 | 336 / 112 / 96 = **544** | 0.014..0.078 | (0.00, 0.060, -0.027) |
| 5 | long-necked flask | 0.200 | 0.053 | -0.048..0.053 | -0.048..0.049 | 288 / 132 / 96 = **516** | 0.0045..0.060 | tag (0.005, 0.128, -0.014) |
| 6 | stoneware jar | 0.122 | 0.052 | -0.045..0.044 | -0.050..0.046 | — / 478 / 88 = **566** | 0.007..0.064 (hidden) | tag (0.00, 0.079, -0.036) |
| 7 | onion bottle | 0.152 | 0.061 | -0.058..0.056 | -0.060..0.057 | 312 / 124 / 96 = **532** | 0.0055..0.062 | (0.00, 0.037, -0.056) |

**On the dresser.** `Bottles.Stand` puts bottles 0.13 apart in x, ten to a row, then a second row 0.12 toward the room.

- **Along a row:** the widest half-width in x is 0.058, so neighbours never touch. Two onion bottles side by side leave 0.016 between them.
- **Between rows:** the rows are tighter. A bottle's front (its label) reaches -0.060 in z, and the back of the bottle 0.12 in front of it reaches +0.057. So an onion bottle in front of an onion bottle would overlap by about 3 mm; every other pairing clears.
  - A row gap of 0.125 avoids this, or never putting an onion bottle directly in front of another (slots i and i + 10).

### What each one is

All potions are filled to about two thirds of the body.

0. **Squat round flask.** A flattened globe on a small flat base, with a short neck, a flared lip and a tall crooked cork. A label is pasted on its belly, slightly askew.
1. **Tall narrow phial.** A slim cylinder with a sloping shoulder. Its cork has a dab of black sealing wax on top that drips a little over the edge. A tall label is pasted on it.
2. **Square case bottle.** Square in section with rounded corners (a superellipse), rounding off into a short neck. A parchment cover is pulled over the mouth, pinched by a cord, with its hem in folds. A label is pasted flat on the front face.
3. **Gourd.** A big lower bulb and a smaller upper one, with a waist between. It is corked. A cord is tied round the waist, and a paper tag hangs from the knot and lies on the lower bulb.
4. **Pilgrim flask.** A lentil-shaped body, round in front view and half as deep as it is wide, on an oval foot. Two small glass lugs loop from the shoulders to the neck, with a cord through them and round the neck. It is corked, and a label is pasted on the broad front face.
5. **Long-necked flask.** A round body with a long neck that bends off the vertical. It is corked, and a tag hangs from a cord round the neck, resting on the shoulder.
6. **Stoneware jar.** A squat jar, pale below and dark-glazed above. The glaze edge is uneven, as in the Fermentation crock. It has a turned stoneware stopper with a knob, and a tag tied at the neck lying on the shoulder.
   - It has no glass, so the potion shows only as two runs down from under the stopper: a long one ending in a drop on the belly, and a short one. They are part of `__Contents`, so they take the potion's colour.
   - The fill inside is there too, at two thirds, for consistency, but it is never seen.
7. **Onion bottle.** A wide squat body with a short tapering neck, the applied string rim below the lip, and the crooked neck typical of the type. The cork and lip are dipped in black sealing wax that has run down unevenly. A label is pasted on its belly.

### How they are made irregular

Each bottle has a seeded `Body`: a profile turned round the axis, its section shaped (round, square, or flattened by a keyed aspect), then pushed about:

- a lean of 1 to 3 cm per metre;
- a neck that bends off the vertical above its root;
- second and third harmonic lumps in the belly that vary with height, plus a little noise.

Everything coaxial goes through that same `Body`: the glass, the potion, corks, wax, cover and neck cords. So it all leans together, and the potion stays inside the glass (it is the glass profile, 1.8 to 3 mm in). Other touches:

- The lips are a little uneven, and the corks are tilted and rough-topped.
- Labels are laid on the actual curved surface, a little askew, with torn edges. They are made as thin closed sheets, split into triangles the same way front and back, so the back never shows through.
- Tags hang straight down if they can. Otherwise they lean out until they rest on the shoulder or belly.
- The base stays flat on the shelf (y = 0).

## Previews (`previews/`)

Workbench renders: glass at 18% opacity, potions tinted, ink parts in their grey tone. The tints are the game's `BranchColour`s and the room's potion colours.

- `sheet_front.png`: the eight in a row, seen from 2.6 m, in two sets of potion colours.
- `sheet_back.png`: from behind.
- `sheet_top.png`: from above, showing the footprints. Labels are at the bottom of the image (Blender -Y, which is Unity -z).
- `close_0.png`, `close_1.png`: four at a time, from the front left, about 1 m away.
- `dresser_twelve.png`: twelve bottles at the game's spacing (0.13 apart, ten in the back row and two in front), seen from about where a player stands.

## Not done, or unsure

- **Not opened in Unity or seen through the print shaders.**
  - The glass bodies have 12 to 16 sides with smooth normals. Print Glass draws only the rim where the surface turns away, so the silhouettes should read round, but this is untested.
  - The labels are flat-shaded and will show their few facets.
- **Bottle6 hides its potion.** If the potion's colour on the shelf matters more than variety, Bottle6 could be dropped or used only for unknown ("?") potions.
- **Which potion gets which shape** is not decided here. A stable choice would keep the same potion in the same bottle every night, for example the potion's index in `potions.json` mod 8, or a hash of its name.
- **The collider:** `Bottle.cs` adds a 0.1 × 0.17 × 0.1 box. The phial is 0.193 tall and the long-necked flask 0.2, so a collider sized from the mesh bounds (above) would fit better.
