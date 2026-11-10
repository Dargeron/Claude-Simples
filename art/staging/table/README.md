# The Alchemy Table: modelled oak stand, lamp and instruments

`Table.fbx` holds the static bodies of the Alchemy Table, ready to replace the boxes and rods that `AlchemyTable.Build()` makes in code. It has the oak stand with its token tray and drawer front, the hanging lamp, the brass dividers at rest, the spool of red silk, the dish of nails, and some dressing for the oak's left side. The round brass field and the square engraved plate stay in code, because they carry the engraving through their own materials. Everything that moves stays in code too: tokens, nails driven into the plate, the open compass, threads, and the light itself.

Made by `tools/blender/unity/table.py`, using the room's own kit (`concepts/house_kit.py`, `lib.py`) and exporter (`unity/unity_export.py`: `bake()` and `export()`, unchanged):

```bash
TABLE_PREVIEWS=art/staging/table/previews TABLE_STATS=art/staging/table/Table_stats.json \
  xvfb-run -a blender -b --factory-startup --python tools/blender/unity/table.py -- art/staging/table/Table.fbx
```

- **Build:** about 20 seconds. Every random choice is seeded and the build is deterministic: two runs give identical stats and an identical FBX read-back.
- **Checks:** the script checks its own fit (see "Fit" below), prints `PROBLEMS 0`, and prints every piece's triangle count against its budget.
- **Not yet in Unity:** nothing here has been opened in Unity. No editor was run.

## The naming contract

```
Table (FBX)
  <Piece>                    an empty at the Table's origin (the floor under its centre)
    <Piece>__Ink             one mesh per material kind: Ink, Living, Glass, Flame
    <Piece>__Living
    <Piece>__Anchor_<What>   empties: where a code part sits
```

- **Material:** the kind is the text after the last `__`, as `ApparatusKit.For` reads it.
  - **`Spool__Silk` is Living.** It is kept apart so it can be recoloured.
  - **`ApparatusKit.For` needs one more line:** add `case "Silk":` beside `case "Living": case "Contents":`. Without it the silk falls through to Ink.
- **Placing:** put `Table.fbx` in `unity/Assets/Simples/Resources/Models/`, where `ModelImport` keeps it readable. Then call `ApparatusKit.Attach("<Piece>", parent, anchors, shadows, "Table")` with `parent` = the AlchemyTable's transform (or `built`, which has an identity local transform).
  - Every mesh and anchor already sits at its Table-local position.
  - Every rotation and scale in the file is identity, and every piece root is at the origin. I checked both by parsing the FBX.
  - In the file the pieces stand assembled, as they will in the game.
- **Shadows:** attach **TableLamp with `shadows: false`**. Its glass cup, oil and iron ring hang directly under the spot light, and the code's own lamp body is drawn without shadows too. The other pieces cast shadows as usual.
- **Print data** is baked exactly as for the room. Vertex rgb is the tone (or the hand tint for Living), vertex alpha is (class + 0.5) / 16, UV0 "Lines" holds the carved-line coordinates in metres in the Table's frame, and UV1 "Place" is 0 everywhere (indoors).
- **Surface classes:** WOOD (oak, tray, boxes), IRON (lamp, drawer hardware), PLASTER (chalk), DEFAULT (wax, incense, the stylus), GLASS and FLAME (the lamp's cup, oil and flame), BRASS or IRON under a Living tint (the instruments). The outdoor classes (snow, pine, sky) are not used.

## Axes and scale (verified)

- **Unity Table frame:** y up, +z away from the player (toward Fire, the top of the map), +x to the player's right. The tray and the drawer are on the near side, at -z. TableView's eye is at (0, PlateTop + 1.42, -0.8).
- **Modelling frame:** the Table's frame with Blender +Z up and the near side toward Blender -Y. A point the C# puts at Unity (x, y, z) is modelled at Blender (x, z, y).
- **The half turn:** just before export every piece is turned 180° about Z, about the origin, as `apparatus.py` and `bottles.py` do. The room's export maps Blender (x, y, z) to Unity (-x, z, -y), so in Unity a point modelled at (x, y, z) lands at **(x, z, y)**.
- **How this was checked:** I read `Table.fbx` back with Blender's FBX parser (`io_scene_fbx.parse_fbx`) and applied Unity's import flip (x → -x):
  - **GlobalSettings** match `Apparatus.fbx`, `Bottles.fbx` and `LabRoom.fbx`: UpAxis Y+, FrontAxis Z+, CoordAxis X+, UnitScaleFactor 100. Vertex values are in metres.
  - **Transforms:** all 6 piece roots, 9 meshes and 13 anchors have translation 0 (roots and meshes), rotation 0 and scale 1.
  - **Anchors match the C#:**
    - `TableLamp__Anchor_Light` comes out at (0, 2.25, 0.05), which is `(0, PlateTop + 1.35, 0.05)`.
    - `TableOak__Anchor_Tray` comes out at (0, 0.882, -0.72), the code's `Tray` transform.
  - **The tray's floor:** 182 vertices of `TableOak__Ink` lie at y = 0.882, between z -0.7715 and -0.6685.
  - **Near and far sides:** the drawer's ring and plates have 115 vertices in front of the apron at z < -0.70. The same box on the far side holds none.
  - **The oak's height:** it runs from y 0 to 0.896, the top of the tray's rims.
- **Units:** metres throughout.

## Pieces

Triangle counts are after triangulation. Sizes and bounds are Table-local Unity metres (x right, y up, z away from the player). The whole file has 10,040 triangles.

| Piece | Objects (triangles) | Tris / budget | Size x × y × z | Bounds |
|---|---|---|---|---|
| TableOak | Ink (5536) | 5536 / 6000 | 1.604 × 0.896 × 1.612 | x -0.803..0.801, y 0..0.896, z -0.805..0.807 |
| TableLamp | Ink (1136), Glass (180), Flame (160) | 1476 / 1500 | 0.340 × 0.996 × 0.340 | x ±0.170, y 2.128..3.124, z -0.120..0.220 |
| CompassResting | Living (380) | 380 / 800 | 0.034 × 0.015 × 0.209 | x 0.711..0.745, y 0.870..0.885, z 0.043..0.251 |
| Spool | Living (416), Silk (210) | 626 / 800 | 0.053 × 0.061 × 0.128 | x 0.696..0.749, y 0.870..0.931, z -0.220..-0.092 |
| NailDish | Living (660) | 660 / 800 | 0.114 × 0.020 × 0.114 | x 0.585..0.699, y 0.870..0.890, z -0.482..-0.368 |
| TableDressing | Ink (1362) | 1362 / 1500 | 0.195 × 0.034 × 1.207 | x -0.769..-0.574, y 0.870..0.904, z -0.669..0.538 |

Spool's bounds include the silk's loose end. The bobbin alone (`Spool__Living`) runs z -0.144..-0.092.

### Anchors (Table-local Unity metres)

| Anchor | Position | What it marks |
|---|---|---|
| TableOak__Anchor_Tray | (0, 0.882, -0.72) | the tray's floor centre: the code's `Tray` transform; tokens lie on y 0.882 |
| TableOak__Anchor_Field | (0, 0.87, 0) | where the brass field (code) stands on the oak |
| TableOak__Anchor_Drawer | (0, 0.761, -0.698) | the drawer front's face, at its middle (for a drawer that slides out one day) |
| TableOak__Anchor_DrawerRing | (0, 0.7485, -0.708) | the centre of the drop ring |
| TableLamp__Anchor_Light | (0, 2.25, 0.05) | the light: the flame's foot, on the oil |
| TableLamp__Anchor_Beam | (0, 3.074, 0.05) | where the chain's staple enters the great beam |
| CompassResting__Anchor_Hinge | (0.729, 0.876, 0.214) | the dividers' joint (vertical axis) |
| CompassResting__Anchor_Tips | (0.712, 0.871, 0.043) | the points, together |
| Spool__Anchor_Base | (0.722, 0.87, -0.118) | the bobbin's foot, on its axis |
| Spool__Anchor_ThreadEnd | (0.746, 0.871, -0.219) | the loose end of the silk, lying on the oak |
| NailDish__Anchor_Centre | (0.642, 0.874, -0.425) | the dish's floor, at its centre |
| TableDressing__Anchor_Chalk | (-0.606, 0.875, -0.658) | the chalk stub lying on the oak |
| TableDressing__Anchor_Incense | (-0.642, 0.877, 0.505) | the floor of the incense box |

## Each piece

**1. TableOak** (5536 tris, all Ink)
- **The top:** 1.6 × 1.6 m, its surface at y 0.87, 0.06 thick.
  - Four boards run left to right, 0.385, 0.425, 0.395 and 0.395 m wide, front to back. Their tones differ a little (0.42 to 0.46), so they print as separate boards.
  - Breadboard ends (x ±0.7..0.8, grain front to back) close the boards' ends. Each is pinned by four dark trenails flush with its top, at z ±0.36 and ±0.62. The ends stand 5 mm proud of the boards at front and back, because the boards have shrunk over the years.
  - Joints are 3 mm V-grooves. Each board runs 0.8 mm under its neighbour, so no slit can open.
  - The outer edges are worn round. The near edge is worn more (13 mm) in the middle, where arms have rested. The outer corners are rounded in plan (R 28 mm), and the lower outer edges are chamfered 11 mm.
- **The token tray:** a single carved block on the near edge, 0.904 × 0.124 m, from x -0.452 to 0.452 and z -0.782 to -0.658.
  - Its floor is at y 0.882, inside x ±0.437 and z -0.7715..-0.6685. Its rims rise to y 0.896, and all its corners are rounded.
  - Twelve shallow round cups (radius 13.6 mm, 2.6 mm deep) are cut into the floor, one under each `TraySpot` (x = -0.39 + 0.065 × slot). A token (radius 11.5 mm) lying at 0.882 sits in its cup with a thin dark ring round it. An empty cup shows where a token goes.
- **Legs:** four, at (±0.65, ±0.65), 0.105 m square at the foot and 0.11 m under the top.
  - They are square where the rails join and chamfered between, with run-out stops at y 0.17..0.205 and 0.632..0.665.
  - The feet are worn round.
- **The apron:** 0.12 high (y 0.69..0.81), its outer face 1 cm inside the legs' faces.
  - The back and sides have an ogee-arched lower edge with a small drop in the middle.
  - Eight cove-cut spandrels sit under the apron against the legs.
  - Two trenails pin each apron tenon through the legs' outer faces.
- **The drawer of proofs (static):** set in the front apron, x ±0.25, y 0.712..0.81, standing 3 mm proud.
  - It has a raised field, an iron drop ring on a rosette with four nails, and an iron keyhole plate on the left with a dark slot.
  - A dark board behind the 2.5 mm gaps keeps them black.
- **Box stretcher:** front and back rails at y 0.115..0.165, sides lower at y 0.075..0.125, each pinned through the legs. The front rail's top is worn hollow by feet (11 mm at the middle).
- **Marks:** a half-broken ring scorched into the top at (0.575, 0.87, 0.6), where a hot pot was set down once. It is off the field, at the far right.
- **Crookedness:** the whole stand goes through one smooth noise field (about 4 mm, plus 1.3 mm of finer wobble), so joints stay joined. The legs also splay and lean a little, up to about 1 cm at the floor.
  - The field never moves the top's face, or anything on it, up or down, except at the far corners (beyond 0.96 m from the centre).
  - The tray is left true.
  - The feet stay on the floor (lowest point y = 0.0000).

**2. TableLamp** (1476 tris; Ink 1136, Glass 180, Flame 160)
- **The light's place:** a medieval hanging oil lamp. The light sits where the code has it, at (0, 2.25, 0.05).
- **The glass:** a conical glass cup with a knob foot (Glass), y 2.128..2.254, radius 0.0525 at the lip.
- **Oil and flame (Flame):** the oil inside glows amber, and a teardrop flame stands on it, y 2.244..2.29.
- **Iron:** the cup hangs in an iron ring on three thin rods from the crown of a beaten iron shade.
  - The shade is a bell, radius 0.17 at its rolled rim (y about 2.30) and 0.14 high, with four straps over it. It is faceted and slightly uneven.
  - The chain has ten hand-forged links, crown to beam, ending at a staple and a square rove in the great beam's underside at y 3.074. I measured the beam's underside by casting rays up from the lamp's place through `LabRoom.fbx`, with the Table at its marker and turned as `LabSceneBuilder` turns it.
- **Note:** the code's iron rod ran 1.6 m up, through the ceiling. This chain stops at the beam, 0.82 m above the light.

**3. CompassResting** (380 tris, Living)
- Brass dividers (tint `c89a50`), closed, lying flat on the oak, the points toward the player.
- **Head:** a scalloped round joint 30 mm across, 11.6 mm thick, with domed rivets.
- **Finial:** a turned finial out behind the head, to hold it by.
- **Legs:** two tapering legs with a bead where they leave the head. They end in steel points (tint `aab0b4`) that touch the oak together.

**4. Spool** (626 tris; Living 416, Silk 210)
- A turned brass bobbin (tint `c89a50`): flanges of radius 0.026, 0.052 high from the oak, and a small knop on top (to y 0.931).
- **`Spool__Silk`:** the wound silk (`b0283a`), slightly lumpy, plus its loose end. The end leaves the bobbin toward the player, drops to the oak and lies out about 10 cm.

**5. NailDish** (660 tris, Living)
- A pewter dish (tint `a09d94`), radius 0.057, with a broad rim and a foot.
- Seven silver nails (tint `d3d6d8`) lie in it, matching the code's nails: round heads of radius 4.5 mm and square tapered shanks about 1.7 cm long. Two lie across the others.

**6. TableDressing** (1362 tris, Ink)
- **Chalk:** a small open box of chalk near the player's left hand, at (-0.626, -0.598). It holds three sticks, its lid lies beside it, and a worn stub lies on the oak.
- **Wax tablet:** a framed tablet of dark wax with a bone stylus across it, on the left breadboard end at (-0.728, 0.168).
- **Incense:** a turned box of incense cones at the far left, at (-0.642, 0.505). Its lid is set down beside it, and two cones have fallen out on the oak.

## Fit (checked by the script, on the final meshes)

- **Under the brass field's rim** (rays down at r 0.60, 0.64, 0.655, 0.66, 0.665, every 0.5°): the top is at 0.87 within +0.06 / -0.11 mm.
  - The joints' V-grooves (2.2 mm deep) pass under the rim in a few places. They are dips under the field's edge, not bumps.
- **Under the tray:** the top is at exactly 0.870 (x -0.46..0.46, z -0.782..-0.658).
- **Under each instrument and the dressing:** within 1.3 mm, all of it at joints' grooves.
- **The tray's floor:** exactly 0.882 between the cups. The cups' bottoms are at 0.8794. A token at any of the 12 slots clears the walls.
- **Clearance:** the instruments and the dressing keep clear of the field (r > 0.664 below y 0.896), clear of the tray, inside the top's edge, and on the oak.

## Not where the C# put them

The C# puts the compass's hinge at (0.6, 0.882, 0.2) and the spool at (0.62, 0.87, -0.12). Both are on the brass field, which has radius 0.66.
- The spool would be sunk 16 mm into the field (its top is 0.886).
- The spool would also cover the engraved rim beside "AER".

So the instruments here lie on the oak just beyond the field's rim (the constants `COMPASS_HINGE`, `SPOOL_AT` and `DISH_AT` at the top of `table.py`):

| Instrument | The C# | Here |
|---|---|---|
| Compass hinge | (0.6, 0.882, 0.2) | (0.729, 0.876, 0.214); tips at (0.712, 0.871, 0.043) |
| Spool | (0.62, 0.87, -0.12) | (0.722, 0.87, -0.118) |
| Nail dish | (0.6, 0.87, -0.4) | (0.642, 0.87, -0.425) |

Nothing else in the code reads these positions. Clicks find the parts through their colliders, which follow the meshes.

## What the integrator changes in `AlchemyTable.Build()`

These line numbers are from the current `AlchemyTable.cs`.

1. **Materials, first:** `Build()` runs in `Awake`, before any station's `Start` has called `ApparatusKit.Use`. So the table must give the kit its materials itself.
   - Add `public Material glass, flame;` to AlchemyTable.
   - Set them in `LabSceneBuilder.MakeAlchemyTable` (`mats["Glass"]`, `mats["Flame"]`).
   - Call `ApparatusKit.Use(ink, glass, living, flame);` at the top of `Build()`.
   - Without this the lamp's glass and flame fall back to Living.
2. **Add `case "Silk":`** to the Living case in `ApparatusKit.For`.
3. **Remove the oak MeshKit block** (lines 67–88: top, legs, aprons, stretchers, tray). Use `ApparatusKit.Attach("TableOak", built, anchors, true, "Table")` and `ApparatusKit.Attach("TableDressing", built, null, true, "Table")`.
4. **Keep the brass field and the plate** (lines 90–96).
5. **Keep the `Tray` transform** (lines 98–100). It may take its position from `anchors["Tray"]`, which is the same point.
6. **Compass (resting):** keep the `compassResting` GameObject (104–105).
   - Replace the MeshKit rods and cylinder (106–111) with `ApparatusKit.Attach("CompassResting", compassResting.transform, null, true, "Table")`.
   - Put the BoxCollider and the `TablePart` (Kind.Compass) on its mesh child `CompassResting__Living`. `TableView.PartUnder` does `collider.GetComponent<TablePart>()`, so both must be on the same GameObject.
7. **Spool:** replace lines 115–125 with `ApparatusKit.Attach("Spool", built, null, true, "Table")`. Put a BoxCollider and `TablePart` (Kind.Thread) on `Spool__Living`; optionally also on `Spool__Silk`, so the loose end can be clicked.
8. **Nails:** replace lines 127–138 with `ApparatusKit.Attach("NailDish", built, null, true, "Table")`. Put a BoxCollider and `TablePart` (Kind.Clear) on `NailDish__Living`.
9. **Lamp:** keep the Light setup (141–153).
   - Replace the MeshKit lamp body (154–157) with `var la = new Dictionary<string, Vector3>(); ApparatusKit.Attach("TableLamp", built, la, false, "Table");`. The `false` turns shadows off.
   - Optionally set `lamp.transform.localPosition = la["Light"];`, which is the same point.
10. **Keep the root BoxCollider** (159–161).
11. **Keep the old code as the fallback** when `!ApparatusKit.Has("TableOak", "Table")`, as the stations do.

**Optional:** the open compass (`ShowCompass`, line 330) is still drawn as silver rods. Paint it brass (`Brass` instead of `Silver`) so it matches the dividers lying at rest.

## Previews (`previews/`, Workbench)

The code-kept brass field and plate are drawn in orange, with six tokens in the tray cups and three on the plate. The floor, the rug and the great beam are grey. The light's place is a magenta dot.

- `player_view.png`: TableView's eye at (0, 2.32, -0.8) looking at (0, 0.9, -0.13), 56° vertical, 960 × 600. The tray is along the bottom, the instruments on the right, the dressing on the left.
- `three_quarter.png`: the stand from the front left.
- `room_view.png`: across the room at eye height, with the lamp over the Table.
- `front_low.png`: the drawer, apron, legs and stretchers.
- `lamp.png`, `lamp_side.png`: the lamp from below and from beside. The dark spot inside the shade in `lamp.png` is Workbench's shadow of the glass, not geometry.
- `instruments.png`, `dressing_chalk.png`, `dressing_incense.png`: close views of the instruments and the dressing.

## Unsure, or for the integrator to watch

- **Never in Unity:** the print's look (the oak's tones, the scorch ring's darkness, how the Flame oil reads through the Glass) has only been seen in Workbench.
- **The beam's height** (3.074) is read from the current `LabRoom.fbx`. If the room's beam or the Table's marker moves, change `BEAM_UNDER` in `table.py` and rebuild. The number of chain links follows it.
- **A herb bunch near the chain:** in `lab_room.py`, a bunch hangs from the same beam about 10 to 20 cm from the chain, on the player's side (room x ≈ 2.25), with its bottom at y ≈ 2.68. It should clear the shade, but it may look crowded. `hanging()` could skip x near the Table, as it already skips |x| < 1.6.
- **The cups:** a real token would drop 0.8 mm into its cup. The code lays tokens at 0.882, on the cups' rims, so a sliver of air under a token's edge is hidden inside its cup.
- **`noise_vector` is not deterministic:** in this Blender, `mathutils.noise.noise_vector` gives different values from one run to the next, while `noise.noise` does not. `table.py` builds its field from `noise.noise`. `apparatus.py`'s wobble and `unity_export.warp` use `noise_vector`, so their output probably changes slightly from build to build.
