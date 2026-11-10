# The ten plants (staging)

`Plants.fbx` holds the ten witch's plants of the bench, each in three growth stages, with the
cuttings as separate objects. It was made by `tools/blender/unity/plants.py`:

```bash
xvfb-run -a blender -b --factory-startup --python tools/blender/unity/plants.py -- art/staging/plants/Plants.fbx
# add PLANTS_PREVIEW=art/staging/plants/previews for the contact sheets (about a minute),
# PLANTS_SHEETS=bearing,close to render only some of them, PLANTS_ONLY=Fern,Rue to build only some plants
```

The build takes about 8 seconds and writes `Plants_stats.json` (triangles, height and spread of every
stage) next to the FBX. Previews: `previews/contact.png` (every plant at every stage, from about 2 m),
`bearing.png` (grown plants, close), `parts.png` (5, 2 and 0 cuttings left), `sprouts.png`,
`bench.png` (the ten from where the herbalist stands) and `close_<Plant>.png` (the grown plant from
three sides, the young plant, the sprout at three times its size). The pot in the previews is a
stand-in; the real one is modelled in `apparatus.py`.

## Naming contract

Every object is called `<Plant>__<Stage>__<What>`:

| What | In stages | What it is |
|---|---|---|
| `Leaves` | 1, 2, 3 | stems and foliage: what wilts. Several tints (upper side, underside, stem) |
| `Flowers` | 3 only (if the plant has blossoms that are not cut) | flowers, buds, calyces: they keep their own colours |
| `Root` | 1, 2, 3 (Mandrake, Fern, Hellebore only) | the crown at the soil: the mandrake's head and shoulders, the fern's scaly crown, the hellebore's black crown |
| `Part_0` .. `Part_4` | 3 only | one cutting each |

Stage 1 is the sprout (seed leaves, 3 to 5 cm), stage 2 the young plant (half size, no parts),
stage 3 the plant in bearing (full size, five parts). Every plant has five parts. **To show n
cuttings, show `Part_0` to `Part_(n-1)`.** The order is chosen so that any first few are spread round
the plant (and for the mandrake, alternate arm and knee). With every part hidden each plant still
looks whole: parts are things that come off (berries, pods, flower heads, root limbs), and the stems
under them stay.

Objects present (94 in all):

| Plant | Stage 1 | Stage 2 | Stage 3 |
|---|---|---|---|
| Mandrake | Leaves, Root | Leaves, Root | Leaves, Flowers, Root, Part_0-4 |
| Belladonna | Leaves | Leaves | Leaves, Flowers, Part_0-4 |
| Wolfsbane | Leaves | Leaves | Leaves, Flowers, Part_0-4 |
| Vervain | Leaves | Leaves | Leaves, Part_0-4 |
| Yarrow | Leaves | Leaves | Leaves, Part_0-4 |
| Fern | Leaves, Root | Leaves, Root | Leaves, Root, Part_0-4 |
| Henbane | Leaves | Leaves | Leaves, Flowers, Part_0-4 |
| Mugwort | Leaves | Leaves | Leaves, Part_0-4 |
| Rue | Leaves | Leaves | Leaves, Flowers, Part_0-4 |
| Hellebore | Leaves | Leaves, Root | Leaves, Flowers, Root, Part_0-4 |

## Axes, scale, placement

- Metres. In Blender, +Z is up and the origin of **every** object is the centre of the soil's surface
  (0, 0, 0). Objects have no transform of their own (identity rotation, unit scale), so a plant is
  placed by parenting its objects to a transform at the pot's soil point (`Pot.SoilY` = 0.125 above
  the pot's foot today).
- Exported with `unity_export.export()`, the same settings as `LabRoom.fbx` (forward -Z, up Y, space
  transform baked in). In Unity +Y is up, and a Blender point (x, y, z) arrives as (-x, z, -y): the
  same mapping as `LabSceneBuilder.B()`.
- Roots, tubers and stems reach down to 2 cm below the soil (z = -0.02); the soil disc hides them.
- Nothing sticks out of a circle of radius 0.095 m below 3 cm above the soil, so no leaf passes
  through the rim of a pot about 0.1 m in radius (the script checks this: `RIM_R`, `RIM_Z`). Leaves
  may arch out over the rim higher up.
- The plants look much the same from every side (the bench turns each pot 47 degrees more than the
  last).

## Vertex data (for the Living shader)

Written by `unity_export.bake()`, then each face given its own tint:

- **Colour** (`Col`, sRGB bytes, per corner): rgb = the hand tint of that face; alpha = (12 + 0.5) / 16
  = 0.78 (class LIVING), or **1.0 for the fern-seed**, which the Living shader then lights by itself
  (a glow). Nothing else glows.
- **UV0** `Lines`: line coordinates in metres (unused by the Living shader). **UV1** `Place`: x = 0
  (inside the house).
- Every object is meant for the **Living** material.
- Leaves and petals are **two sheets 1.2 mm apart**, wound opposite ways, so they print from both
  sides and their normals face outward even if a shader culls back faces (the Living shader doesn't,
  but the depth-normals pass that draws the outlines doesn't flip them).
- Smooth normals, hard edges over 60 degrees.

## Triangles

Under 2,400 for any plant at any stage, parts included (the budget was about 2,500).

| Plant | Stage 1 | Stage 2 | Stage 3 total | Stage 3: Leaves / Flowers / Root / each part |
|---|---|---|---|---|
| Mandrake | 170 | 720 | 2,109 | 864 / 480 / 144 / 103-142 |
| Belladonna | 131 | 736 | 2,353 | 1,103 / 480 / - / 154 |
| Wolfsbane | 223 | 674 | 2,153 | 949 / 784 / - / 84 |
| Vervain | 163 | 728 | 2,084 | 1,284 / - / - / 160 |
| Yarrow | 288 | 990 | 2,274 | 1,674 / - / - / 120 |
| Fern | 358 | 1,023 | 2,083 | 1,555 / - / 28 / 100 |
| Henbane | 163 | 432 | 1,942 | 742 / 600 / - / 120 |
| Mugwort | 131 | 927 | 2,330 | 1,395 / - / - / 187 |
| Rue | 137 | 945 | 2,210 | 1,320 / 210 / - / 136 |
| Hellebore | 307 | 976 | 2,302 | 1,392 / 552 / 28 / 66 |

Grown sizes (height above the soil, widest reach from the stem): Mandrake 0.12 m / 0.16, Belladonna
0.39 / 0.15, Wolfsbane 0.46 / 0.12, Vervain 0.39 / 0.10, Yarrow 0.40 / 0.14, Fern 0.18 / 0.20 (arching
fronds), Henbane 0.38 / 0.11, Mugwort 0.41 / 0.14, Rue 0.27 / 0.11, Hellebore 0.24 / 0.18. The mandrake
is a low rosette and the fern a shuttlecock, so both stand lower than the 0.25 m of the brief.

## The plants, their parts and their colours

Colours are sRGB hex. "Leaf / under" are the upper and lower faces of the leaves.

| Plant | The plant | Its five parts | Colours |
|---|---|---|---|
| Mandrake | A rosette of broad, crinkled leaves; violet bells in its heart; a pale, man-shaped root whose head and shoulders heave out of the soil | The root's limbs: right arm, left knee, left arm, right knee, a tail root behind. Each arches out of the soil and back in, with root hairs | leaf `4e7a3c`, under `87a56a`, root `c9a77b`, root hairs `9c7a52`, flower `8467b0`, inside `5a4486` |
| Belladonna | A forked bush of soft, pointed leaves in unequal pairs; dull purple bells hang from the forks | Five glossy black berries, each on its stalk in a green five-pointed calyx, with a pale highlight | leaf `537a3a`, under `8ba46b`, stem `737a48`, bell `7b4d6b`, inside `4f3444`, calyx `6b8b3d`, berry `2b1931`, highlight `d8cde2` |
| Wolfsbane | One tall stem of deeply cut, hand-shaped leaves; a spike of hooded blue-violet flowers (and a short side spike), each helmet leaning over a dark mouth | Five dark tubers heaving half out of the soil round its foot | leaf `3f6a43`, under `78997b`, stem `5c7a48`, flower `4b58a8`, mouth `25295b`, bud `5d6aa8`, tuber `5b4331`, tuber top `7a5e42` |
| Vervain | Lobed leaves at its foot; square, wiry stems branching like a candelabrum, with small toothed leaves in pairs | The five slender flower spikes: little lilac flowers and darker buds along the top half of each stem (the green stems stay) | leaf `62824a`, under `90a777`, stem `789a56`, flower `c2aee0`, bud `9d7fb3` |
| Yarrow | Feathery, finely cut leaves; straight stems, each ending in a green corymb | The five flat white flower heads (florets in two whites) | leaf `5d8a4c`, under `8aab77`, stem `7b9a5a`, flower `efe8d8` and `e3dac6` |
| Fern | A shuttlecock of six arching fronds from a scaly crown, one fiddlehead uncurling in the middle | The fern-seed: five little clusters of glowing gold beads on five fronds | frond `4d8648`, under `7fa56f`, stalk `6c7a42`, crown `7a5a3a`, seed `f2c23c` (glows) |
| Henbane | A stout, sticky grey-green plant with big toothed leaves; up the stem, each with a leafy bract, three pale yellow funnel flowers veined purple round a dark heart. Young (stage 2): a first-year rosette | Five urn-shaped seed pods with toothed rims, set along the stem under the flowers | leaf `768a5a`, under `a6b08b`, stem `8a9662`, flower `ddcc86`, veins `7d4568`, heart `40203b`, pod `aaa66d`, pod rim and calyx `86965a` |
| Mugwort | A clump of five tall purple-red stems with deeply cut leaves, dark green above, silver below | The five leafy top sprays: silvery young leaves and rusty buds (the stems below stay, cut) | leaf `557a4f`, under (silver) `c6cdbf`, spray leaves `91a78c`, stem `8a5552`, bud `9c6e56` |
| Rue | A small, rounded blue-green shrub of spoon-shaped leaflets in threes; yellow four-petalled flowers at the tips | Five fresh, paler leafy sprigs standing out from the bush | leaf `6c998b`, under `a0beb2`, stem `87a080`, sprig `88b8a4`, flower `d8c03e`, eye `a3a548` |
| Hellebore | Dark, leathery, hand-shaped leaves on long stalks; three wide green-white cups (the Christmas rose) with yellow stamens, and a nodding bud | Five knuckles of its black root broken out of the soil round the crown | leaf `2f5a3d`, under `617f67`, stem `6e6a48`, flower `e4e9d2`, flower base and bud `c3d3a2`, stamens `d9c963`, carpels `86a050`, root `2e2528` |

## For the game code (seen in the working copy of `PlantShapes.cs` and `Pot.cs`)

- `PlantShapes.FromLibrary` loads `Resources/Models/Plants`: copy `Plants.fbx` to
  `unity/Assets/Simples/Resources/Models/Plants.fbx`. It takes `Leaves` as the leaves and makes
  every other object of the stage too (`Flowers`, `Root`), which is what these files expect.
- `Pot.ShowWater` paints the whole `Leaves` mesh one colour for the plant's mood. That works (flowers
  and roots are separate objects, so they keep their colours) but loses the leaves' own three tints;
  multiplying the imported colours by a mood tint would keep them. Painting a mesh needs
  **Read/Write enabled** in the FBX import settings.
- `Pot.ShowWater` also tilts and squashes `Leaves` to droop. `Flowers`, `Root` and the parts are its
  siblings, so they would stay where they are while the stems move away from them. Tilting a parent
  of all of them would keep them together.
- `Pot.Refresh` uses look 2 for a weak plant in bearing. As the brief asked, stage 2 has no parts, so
  a weak bearing plant would show no cuttings. Either show stage 3 (perhaps scaled down a little) for a
  weak bearing plant, or stage 2 needs parts of its own.

## Not certain

- Only seen in Blender renders made to imitate the print (two flat steps of shade, darker edges,
  ink outlines). Not seen in Unity, with the real outline pass, or on the tablet.
- At 2 m the thinnest stems (vervain's, yarrow's) are 3 to 4 pixels wide and will print mostly as
  ink lines; their colour shows from about 1.5 m.
- The rim check assumes a pot of about 0.1 m radius with its rim up to 3 cm above the soil. If the
  new pot is narrower, change `RIM_R` / `RIM_Z` and look at what the script reports.
