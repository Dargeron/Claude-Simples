# Apparatus: modelled bodies for the stations, the cauldron bellows and the garden kit

`Apparatus.fbx` holds the static bodies of the six alchemy stations, a large pair of bellows to lie by the cauldron, and a garden kit. They are meant to replace the boxes and cylinders the stations build in their C# `Build()` methods. Parts that move or change colour stay in code. Each such part has a gap left for it and an empty marking where it goes.

Made by `tools/blender/unity/apparatus.py`, using the room's own kit (`concepts/house_kit.py`, `lib.py`) and exporter (`unity/unity_export.py`: `bake()` and `export()`, unchanged):

```bash
APPARATUS_PREVIEWS=art/staging/apparatus/previews \
  xvfb-run -a blender -b --factory-startup --python tools/blender/unity/apparatus.py -- art/staging/apparatus/Apparatus.fbx
```

The build takes about 10 seconds. `APPARATUS_ONLY=Calcination,Garden` builds only those groups. `APPARATUS_STATS=<file.json>` writes out every name, triangle count, bound and anchor. The build is deterministic: every random choice uses a fixed seed. Nothing here has been opened in Unity yet.

## The naming contract

```
Apparatus (FBX root)
  <Piece>                    an empty: the piece's origin = its station's origin
    <Piece>__Ink             one mesh per material kind: Ink, Living, Glass, Flame
    <Piece>__Glass
    <Piece>__Anchor_<What>   empties: where a code part sits, or a pivot
```

- **Material:** the kind comes after the last `__`. Note that `LabSceneBuilder` assigns materials by `name.Split('_')[0]`. For these names that gives the piece name, which falls back to Ink. Use `name.Substring(name.LastIndexOf("__") + 2)` instead. Ink and Living cast shadows, as in the room. Don't mark moving pieces as static.
- **Placing a piece:** instantiate `<Piece>` under its station's GameObject and set `localPosition = 0`, `localRotation = identity` and `localScale = 1`. In the file the pieces stand side by side (2.5 m apart) so they can be looked at; the layout means nothing. Every mesh child and anchor already sits at its station-local position, and every rotation and scale in the file is identity (checked by parsing the FBX).
- **Moving parts are separate pieces.** Their origin is still the station origin, and the pivot is an anchor. To pivot one, create a GameObject at the anchor's `localPosition` under the station, reparent the mesh to it (keeping its world pose), then rotate or scale that GameObject.
- **Print data** is baked exactly as for the room. Vertex rgb is the tone (or the hand-tint for Living), vertex alpha is (class + 0.5) / 16, UV0 "Lines" holds the carved-line coordinates in metres, and UV1 "Place" is 0 everywhere (indoors). The bake runs per group, before the layout, so the Lines coordinates are in each station's own frame.

## Axes and scale (verified)

- **Unity station frame:** y up, local -z toward the player (`HearthStation.ViewEye` looks from `-transform.forward`), +x to the player's right.
- **The room's export** (`unity_export.export`: axis_up Y, axis_forward -Z, bake_space_transform) maps Blender (x, y, z) to Unity (-x, z, -y). This is `LabSceneBuilder.B()`.
- **Modelling frame:** front toward Blender -Y, +Z up. Just before export each piece is turned 180° about Z, about its own origin. So in the FBX the pieces face Blender **+Y**, and a point modelled at Blender (x, y, z) arrives in Unity at **(x, z, y)** in the station frame. The coordinates in the C# were used directly with y and z swapped.
- **How this was checked:** I read `Apparatus.fbx` and `LabRoom.fbx` with Blender's own FBX parser (`io_scene_fbx.parse_fbx`):
  - Both files have the same GlobalSettings: UpAxis Y+, FrontAxis Z+, CoordAxis X+, UnitScaleFactor 100, meaning 1 file unit is 1 m. With Unity's default import (useFileScale on, globalScale 1, as `LabRoom.fbx.meta` has it), 1 Unity unit is 1 metre.
  - Applying Unity's handedness flip (-X, Y, Z) puts the room's `Door` marker at (3.3, 0, 4.0), which is `B(-3.3, -4, 0)`.
  - The same reading of `Apparatus.fbx` gives `Distillation__Anchor_SpoutTip` at (0.36, 0.162, 0) and `Distillation__Anchor_FlaskOut` at (0.36, 0, -0.22), matching `dropFrom` and `flaskOut_` in Distillation.cs. `Calcination__Anchor_Crucible` comes out at (0, -0.07, 0), matching Calcination.cs. The glowing coals in the furnace doors come out at -z, toward the player.
  - This was not confirmed inside Unity itself; no editor was run.
- **Units:** metres throughout.

## Pieces

Sizes and bounds are in Unity station-local metres (x right, y up, z away from the player). Triangle counts are after triangulation. The budget was 6,000 per station piece and 1,500 per garden piece; the whole file has 28,162 triangles.

| Piece | Objects (triangles) | Tris | Size x × y × z | Bounds |
|---|---|---|---|---|
| Calcination | Ink (5330), Flame (360) | 5690 | 1.17 × 0.64 × 0.75 | x -0.78..0.39, y -0.64..0.00, z -0.42..0.33 |
| Fermentation | Ink (3870) | 3870 | 0.80 × 0.69 × 0.45 | x -0.56..0.23, y -0.43..0.26, z -0.21..0.24 |
| Distillation | Ink (2422), Glass (1004), Living (160), Flame (120) | 3706 | 0.69 × 0.40 × 0.32 | x -0.25..0.44, y -0.03..0.38, z -0.16..0.16 |
| Trituration | Ink (658), Living (1016) | 1674 | 0.68 × 0.07 × 0.33 | x -0.53..0.15, y -0.07..0.00, z -0.18..0.15 |
| Pendulum | Ink (544) | 544 | 0.20 × 0.40 × 0.10 | x 0.20..0.40, y -0.04..0.36, z 0.10..0.20 |
| PendulumBob (moves) | Ink (164) | 164 | 0.05 × 0.27 × 0.02 | x 0.27..0.33, y 0.04..0.31, z 0.10..0.12 |
| Decoction | Ink (3534), Flame (280) | 3814 | 0.69 × 1.65 × 0.61 | x -0.39..0.30, y -0.55..1.10, z -0.27..0.34 |
| Sublimation | Ink (1678), Glass (520), Flame (180) | 2378 | 0.53 × 0.38 × 0.45 | x -0.19..0.34, y -0.02..0.36, z -0.25..0.20 |
| SubBellows (optional) | Ink (520) | 520 | 0.39 × 0.05 × 0.24 | x -0.54..-0.15, y -0.03..0.02, z -0.27..-0.03 |
| SubBellowsTop (moves) | Ink (368) | 368 | 0.29 × 0.07 × 0.19 | x -0.53..-0.24, y 0.00..0.07, z -0.26..-0.08 |
| SubBellowsLeather (scales) | Ink (248) | 248 | 0.23 × 0.04 × 0.17 | x -0.48..-0.25, y 0.00..0.04, z -0.25..-0.08 |
| Bellows | Ink (888) | 888 | 0.60 × 0.11 × 0.61 | x -0.88..-0.27, y -0.90..-0.79, z 0.27..0.88 |
| BellowsTop (moves) | Ink (744) | 744 | 0.46 × 0.12 × 0.46 | x -0.87..-0.41, y -0.82..-0.70, z 0.41..0.87 |
| BellowsLeather (scales) | Ink (248) | 248 | 0.42 × 0.08 × 0.42 | x -0.83..-0.42, y -0.82..-0.74, z 0.42..0.83 |
| Pot | Ink (528) | 528 | 0.23 × 0.14 × 0.23 | x ±0.116, y 0..0.140, z ±0.116 |
| PotSaucer | Ink (240) | 240 | 0.28 × 0.02 × 0.28 | x ±0.14, y -0.004..0.013, z ±0.14 |
| PotSoil (recoloured) | Ink (192) | 192 | 0.20 × 0.01 × 0.20 | x ±0.098, y 0.113..0.127, z ±0.098 |
| Can | Ink (956) | 956 | 0.17 × 0.26 × 0.38 | x ±0.085, y 0..0.26, z -0.09..0.29 |
| Bucket | Ink (950) | 950 | 0.32 × 0.27 × 0.29 | x ±0.16, y 0..0.27, z -0.14..0.15 |
| BucketLadle | Ink (200) | 200 | 0.23 × 0.14 × 0.08 | x -0.02..0.22, y 0.17..0.31, z -0.07..0.01 |
| SeedTwist | Ink (140), Living (100) | 240 | 0.14 × 0.04 × 0.05 | x -0.04..0.09, y 0..0.04, z -0.02..0.03 |

### Anchors (Unity station-local metres)

| Anchor | Position | What sits there |
|---|---|---|
| Calcination__Anchor_Crucible | (0, -0.07, 0) | the crucible (code) in its bed of coals |
| Calcination__Anchor_CruciblePulled | (0.05, 0.16, -0.05) | where the code lifts it to |
| Fermentation__Anchor_Lid | (0, 0.26, 0) | the lid (code) on the crock's rim |
| Fermentation__Anchor_Foam | (0, 0.255, 0) | the foam disc (code) in the crock's mouth (inner radius 0.109) |
| Distillation__Anchor_SpoutTip | (0.36, 0.162, 0) | where the drops leave the beak (code `dropFrom` is 0.16) |
| Distillation__Anchor_FlaskIn | (0.36, 0, 0) | the receiving flask (code), in its dish |
| Distillation__Anchor_FlaskOut | (0.36, 0, -0.22) | the flask swapped out |
| Trituration__Anchor_Mortar | (0, 0, 0) | the mortar (code) on the granite block |
| Pendulum__Anchor_Pivot, PendulumBob__Anchor_Pivot | (0.3, 0.302, 0.112) | the bob's pivot |
| Decoction__Anchor_Hook | (0, 0.95, 0) | the top of the code's pot-hook rod, under the crane arm's end |
| Decoction__Anchor_PotLow / PotHigh | (0, -0.05, 0) / (0, 0.25, 0) | the pot's range (code: `y = -0.05 + lift * 0.3`) |
| Sublimation__Anchor_Foot | (0, 0.06, 0) | the aludel's foot (code, glows), sunk in the sand |
| Sublimation__Anchor_Lid | (0, 0.36, 0) | the lid (code) on the upper pot |
| Sublimation__Anchor_Cloth | (0.18, 0.02, -0.12) | the wet cloth's resting place (code) |
| SubBellows__Anchor_Nozzle | (-0.15, -0.004, -0.035) | the nozzle's tip, at the coal dish |
| SubBellows / SubBellowsTop / SubBellowsLeather __Anchor_Hinge | (-0.256, -0.004, -0.096) | the hinge |
| Bellows__Anchor_Nozzle | (-0.279, -0.822, 0.279) | the nozzle's tip, into the fire under the cauldron |
| Bellows / BellowsTop / BellowsLeather __Anchor_Hinge | (-0.438, -0.822, 0.438) | the hinge |
| Pot__Anchor_Soil | (0, 0.125, 0) | the soil's top, where plants stand |
| Can__Anchor_Spout | (0, 0.212, 0.278) | the face of the rose (WateringCan.cs puts its Spout at (0, 0.205, 0.27)) |
| BucketLadle__Anchor_Grip / Bowl | (0.215, 0.308, -0.012) / (0.025, 0.192, -0.03) | the dipper's handle end and bowl |

## Each piece

**1. Calcination** (origin: `Station_Calcination`, which is 0.62 above the floor; the floor is at local y = -0.62)
- A squat, pot-bellied clay furnace on two flat stones, bound with two iron hoops.
- Its mouth (inner radius 0.13) holds a bed of coals. Embers (Flame) and dark coals ring the crucible's seat, and the crucible's top shows about 4 to 5 cm above the rim.
- At the front, an ash door: a dark recess under a stone lintel and jambs, with glowing coals in it.
- On the left, a clay tuyere with a small hand bellows lying from it to the floor, nozzle inside. This bellows is static.
- On the right, a spy-hole with a clay bung, and a heap of charcoal at the back.
- Long crucible tongs hook over the rim and lean to the floor at the front right.
- Replaces the code's tongs. The crucible stays in code.

**2. Fermentation** (origin: `Station_Fermentation`, the stand's top; floor at y = -0.42)
- I decided to model the crock body as static: in the code it neither moves nor changes colour. Only the lid (which rattles and lifts) and the foam (recoloured) move, and both stay in code.
- The crock is stoneware: a pale body under a dark glaze, with a few glaze drips and two lug handles. Its mouth fits the code's parts: rim top at y 0.26, inner lip radius 0.109; the foam disc is radius 0.105 and the lid 0.115. Inside is a dark must surface at y 0.229.
- It stands on a three-legged oak stand with rungs.
- A wooden ladle hangs from the front-right lug with its bowl on the stand. A linen cloth is thrown over the stand's left edge.
- A small hooped cask with a spigot and a cup stands on the floor at the left.
- Replaces the code's crock body.

**3. Distillation** (origin: `Station_Distillation`, 0.02 above the stove bench's top)
- A small round brick furnace: three courses, a door with embers under an iron lintel, and a clay collar on top.
- The glass cucurbit sits in the collar with a green liquor inside (Living, colour 6e8f3c), so it can be recoloured or hidden.
- On top, a glass alembic head with a gutter rim, sealed with a clay lute. A long glass beak runs down to the tip at x 0.36.
- An earthenware dish stands under the drip, where the code's flask sits. A poker leans on the furnace, with charcoal on the bench.
- Replaces the code's cucurbit, head, spout and slop bowl. The flask and drops stay in code.

**4. Trituration** (origin: `Station_Trituration`, 0.04 above the worktable's top)
- A granite block (top at y 0, sunk 2.5 cm into the table) lifts the code's mortar to its origin.
- To the left, an oak cutting board with a knife, four cut sprigs and chopped leaves (Living).
- **Pendulum:** an oak post on an oak plinth at the back right, with a brass arm, pivot block and finial, and a brass scale arc with ticks every 6° out to ±18°.
- **PendulumBob** is the rod, the eye and a brass lens bob. The pivot-to-bob length is 0.236 m, so a free swing has a period of about 0.97 s, close to the trituration pace of 1.1 turns a second.
- To swing it, rotate PendulumBob about **Unity local +z** (the station's forward axis) through its pivot. A positive angle moves the bob toward +x (the player's right). The scale is drawn for ±18°.

**5. Decoction** (origin: `Station_Decoction`; floor at y = -0.55)
- An iron brazier on three legs with scroll feet and a ring stretcher. Its coals are heaped so that the code's pot, lowered all the way (bottom at y -0.19), sits in them. Embers are Flame.
- A crane: an oak post in a footing stone at the back left (x -0.3, z 0.25), with iron straps, an iron arm at y 0.95 reaching over the pot, and a brace with a scroll.
- A notched trammel bar hangs on rings from the arm's end, 8 to 40 mm behind the code's pot-hook (z +0.008..+0.04, y 0.54..0.905). The rod reads as sliding down a notched bar.
- Replaces the code's trammel post and arm. The pot, its water and the hook rod stay in code. The arm runs over the trammel bar (its centreline crosses x = 0 at z = 0.024), so the top of the code's rod at (0, 0.95, 0) stands about 1 cm in front of the arm's face. From the player's side it reads as hanging from the arm; to close the gap, hang the rod at z ≈ 0.012.
- I moved the post from the code's x -0.42 to clear the hearth's kerb stones.

**6. Sublimation** (origin: `Station_Sublimation`, 0.02 above the stove bench)
- A shallow iron dish of coals and embers on the bench, with three iron prongs holding an iron sand bath over it. The sand is pale and mounded round the foot.
- Two glass aludel pots, gourd-shaped, sealed with clay lutes. They keep the code's heights: the foot (code) runs y 0.06..0.14 and the lid (code) sits at 0.36, so the code's foot, lid and cloth positions need no change.
- A wooden basin of water at the back right, and a feather (for sweeping the flowers off the lid) at the front left.
- Replaces the code's brazier and its tinted "Aludel" body.
- **Optional:** SubBellows, SubBellowsTop and SubBellowsLeather are a hand bellows on the bench at the left, nozzle at the coals. They are built like the great bellows and can replace the code's scaled box. Rest opening is 10°. Hinge axis (Unity local) **(0.5026, 0, -0.8645)**; a positive angle opens it. Skip them if the box is kept.

**7. Bellows by the cauldron** (origin: the **Brew** GameObject at the room's `Cauldron` marker, the brew's surface. Brew has identity rotation, so this frame is Unity's world frame, and +z points toward the room's front, where the player stands.)
- **Placement:** they lie on the hearth bed (local y -0.894 nominal) at the cauldron's front right as the player sees it. In the room's Blender coordinates that is south-east. The nozzle points into the fire between two of the cauldron's feet. They are clear of the ash disc and of the kerb.
- **Bellows (fixed):** the bottom board with its handle, two feet, the head block, a brass nozzle and brass nails.
- **BellowsTop (moves):** the top board with its handle, a brass boss, nails, and an iron strap hinge. It is modelled open by 9°.
  - Hinge at (-0.438, -0.822, 0.438).
  - Axis (Unity local) **(-0.7071, 0, -0.7071)**: `Quaternion.AngleAxis(+deg, axis)` about the hinge opens it (lifts the handle end); a negative angle closes it.
  - Suggested pumping range: open 2° to 14°, which is a rotation of -7° to +5° from rest.
- **BellowsLeather (scales):** the pleated leather between the boards. Its bottom edge lies exactly on the hinge's height. Scale it in **local y only** about the hinge, by `s = tan(opening) / tan(9°)`, and it follows the top board.

**8. Garden kit** (each piece has its own origin at its base centre, on the surface it stands on)
- **Pot:** a clay pot: base radius 0.086, rim 0.116, 0.14 high, with a rolled rim.
- **PotSaucer:** the saucer that `Pot.cs` now draws under the pot (radius 0.13 to 0.14, y -0.004 to 0.013). It is a separate piece so it can be left out.
- **PotSoil:** a separate, slightly domed disc, radius 0.098. Its top is at 0.125 (0.1255 at the centre, 0.122 at the edge), which is `Pot.SoilY`. It is baked as `Pot.cs` paints it: class 6, tone 0.4 (dry). `Pot.ShowWater` repaints it with `PlantShapes.Paint(soil, MeshKit.Ink(tone, 6))`, tone 0.44 (dry) to 0.05 (wet), and that works on this mesh unchanged.
- **Can:** a tin watering can whose spout and rose point **+z**, forward, as in `WateringCan.cs`. A positive rotation about local +x tips the rose down to pour. Its size is close to the code's can: body radius 0.083 and 0.19 high, rose at (0, 0.212, 0.278).
- **Bucket:** a staved bucket with hoops, ears, a bail laid back and dark water at y 0.19.
- **BucketLadle:** a wooden dipper resting in the bucket. It shares the bucket's origin, so place it under the same parent as the bucket.
- **SeedTwist:** a paper twist lying on its side, with five spilled seeds (Living).

## What the integrator must also do

1. **Remove the room's stand-ins in `tools/blender/unity/lab_room.py`,** or they will poke through the models. Then re-export the room.
   - In `hearth()`: the "little furnace for calcining" (five `stone_block`s and their embers) and the decoction "brazier" (lathe, three legs, embers).
   - In `floor_things()`: the fermentation crock's "stand" and its three legs.
   - Optional: the cloth "bellows" leaning by the hearth, the water "bucket" at (0.85, HY - 1.75), and the watering "can" and "spout" under the plant bench, which the garden kit replaces.
   - The east bench's firemouths and embers can stay; they read as the stove's fire under the small furnaces.
2. **Remove the code-built shapes the models replace:**
   - Calcination: the tongs.
   - Fermentation: the crock body.
   - Distillation: the cucurbit, the head and spout, and the slop bowl.
   - Decoction: the trammel.
   - Sublimation: the brazier and the aludel body, plus the bellows box if SubBellows is used.
   - Pot.cs: the pot, saucer and soil; WateringCan.cs: the can's body. Do this only if the garden kit is used.
   - Keep the parts listed under each piece above as code.
3. **The room's crookify bends its floors and benches by up to a few centimetres**, so the real surfaces are not exactly at the nominal heights used here (floor at y 0, bench tops 0.9, worktable 0.86, hearth bed 0.2). Margins built in:
   - The Trituration block sinks 2.5 cm into the table.
   - Legs and feet end at the nominal floor, and the bellows' feet at the nominal hearth bed.
   - Look at each station in the scene and nudge the piece's `localPosition.y` if something floats or sinks. Its anchors move with it.
4. **Walk colliders** (`LabSceneBuilder.MakeWalls`): the furnace, brazier and crock-stand boxes are smaller than the new footprints. The hand bellows at Calcination reaches local x -0.78, the Decoction crane post stands at (-0.3, 0.25), and the cask at Fermentation is at x -0.44. Enlarge the boxes if the walker should not pass through these.

## Style notes, and what I'm unsure of

- **Tones:** iron 0.07 to 0.14, wood 0.26 to 0.5, clay and plaster about 0.6, stone 0.5, sand 0.8, linen 0.86, paper 0.92, brass about 0.66 (class Brass, Ink material). Colour appears only on the herbs, the liquor and the seeds.
- **Wobble:** a smooth noise field (up to about 1 cm on the furnaces and the crane), held still at each station's critical point (the crucible, the crock's base, the still's mouth, the hook, the sand). Glassware, round vessels (crock, pot, dish, sand bath) and every moving part are left true.
- **Glass** is modelled as closed solids, as `house_kit.jar` does. The head overlaps the cucurbit's neck, and the upper aludel pot sleeves over the lower pot's neck. I have not seen how the Unity Glass shader prints such overlaps; look at them in the game.
- **The herb leaves** are one-sided, facing up, as in the room's herbs. They lie flat on the board, so culling should not show.
- **Calcination** is the heaviest piece at 5,690 triangles, under the 6,000 budget. The stones' subdivision for the wobble accounts for much of it.
- **Previews** (`previews/<Group>_view.png` is the game's own station camera, `<Group>_3q.png` a three-quarter view) are Workbench renders, not the print shader:
  - grey is each part's print tone; orange is the code's own moving parts, drawn from their `Build()` sizes to check the fit; magenta dots are anchors; the slab is the floor or bench; amber is Flame, pale blue is Glass.
  - The cauldron, its feet and the hearth kerb in `Bellows_*.png` are context drawn from lab_room.py, and are not exported.
- **Not checked:** how the pieces look under the real print shader, on the tablet, or in Unity at all.
