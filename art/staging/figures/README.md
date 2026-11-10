# Figures: a kit for the night callers

`Figures.fbx` is a kit of modelled pieces the game can put together into a caller standing in the snow outside the hatch. It would replace the figure `CallerFigure.cs` builds today from a cylinder, two spheres and some rods.

There are five bodies, one head, six head coverings, five carried things and a reaching forearm. Every piece is outdoors, so it all prints in the night's navy except the lantern's flame, which is amber. They are built for a figure seen at night through a small hatch, from about 1.6 m: big shapes, heavy vertical folds, a pale face and pale hands. Fine detail was not the aim.

The kit is made by `tools/blender/unity/figures.py`. It uses the room's own kit (`concepts/house_kit.py`, `lib.py`) and exporter (`unity/unity_export.py`: `bake()` then `export()`, unchanged, with no `merge()`). It is built the way `apparatus.py` and `bottles.py` are: a `piece()`/`grab()` per piece, `tag(...)` on everything, one join per material kind, and the half turn before export. Every mesh is made inside `unity_export.outdoors`.

```bash
FIGURES_PREVIEWS=art/staging/figures/previews FIGURES_STATS=art/staging/figures/Figures_stats.json FIGURES_VERIFY=1 \
  xvfb-run -a blender -b --factory-startup --python tools/blender/unity/figures.py -- art/staging/figures/Figures.fbx
```

- **Time:** a build takes about 2 seconds, or 100 with previews.
- **Reproducible:** every random choice uses a fixed seed, and all noise is `mathutils.noise.noise`, never `noise_vector`. Two builds parsed side by side have the same geometry, vertex colours, UVs and hierarchy; only the FBX's internal object IDs and timestamps differ.
- **Options:**
  - `FIGURES_ONLY=BodyCoat,Head` builds only those pieces, with no previews.
  - `FIGURES_STATS` writes every name, triangle count, bound and anchor (in Unity axes) as JSON.
  - `FIGURES_VERIFY=1` reads the written FBX back with Blender's own parser and prints what Unity will see (see "Axes" below).
- **Size:** the FBX is 0.7 MB, and everything in this folder is under 9 MB.
- **Nothing here has been opened in Unity.** No editor was run.

## The naming contract

```
Figures (FBX root)
  <Piece>                     an empty; its origin is the FIGURE's origin: the centre between the feet, on the snow
    <Piece>__Ink              all the piece's printed surfaces, one mesh
    <Piece>__Flame            CarryLantern only: the flame
    <Piece>__Anchor_<What>    empties
```

- **Material kind:** the kind is the text after the last `__`. Give `Ink` the Print Ink material and `Flame` the Print Flame material; these are the `ink` and `flame` that `CallerFigure.Build` already receives.
  - `LabSceneBuilder` takes the kind from `name.Split('_')[0]`, which here would give the piece's name. Use `name.Substring(name.LastIndexOf("__") + 2)`, as for the apparatus and bottles.
- **Where to put it:** as for `Apparatus.fbx`, put it in `Resources/Models/` so `ModelImport` keeps it readable, then find pieces by name.
- **Layout in the file:** the pieces are laid out in rows (bodies, heads and covers, carried things, the arm) so they can be looked at. That layout means nothing. Instantiate a piece's empty and set its `localPosition`, `localRotation` and `localScale` yourself (see "Putting a caller together").
- **Transforms:** every mesh sits at local (0, 0, 0) under its empty, and every rotation and scale in the file is identity. This was checked by parsing the FBX.
- **Print data** is baked exactly as for the room:
  - vertex rgb is the tone;
  - vertex alpha is (class + 0.5) / 16;
  - UV0 "Lines" holds the carved-line coordinates in metres, in the figure's own frame;
  - **UV1 "Place" is 1.0 on every vertex**, which means outdoors, printed in navy.
- **Repainting:** the head, skin and covers are separate pieces, so the game can repaint one (for instance a paler or darker face) without touching the rest. The Head mesh holds the face (0.86), the brows (0.18), the eyes (0.08), the mouth (0.28), the nose (0.7) and the neck (0.25, see below). Repaint by multiplying vertex colours, not by setting one colour, or the eyes and brows will vanish.

## Axes and scale (verified)

- **Modelling frame:** every piece is modelled in Blender with +Z up, the figure facing Blender **-Y**, and its right hand at Blender -X.
- **The half turn:** just before export each piece's meshes and anchors are turned 180° about Z, about the figure's origin, as `apparatus.py` does. The export (axis_up Y, axis_forward -Z, bake_space_transform) maps Blender (x, y, z) to Unity (-x, z, -y), which is `LabSceneBuilder.B()`. Combined with the turn, **a point modelled at (x, y, z) lands at Unity (x, z, y)** in the figure's frame.
- **In Unity's figure frame:**
  - y is up, and the feet are on y = 0;
  - **the face looks toward local -z**, the same as today's `CallerFigure` (its arms reach to -z). `Door.cs` turns the figure's root with `LookRotation(...) * Euler(0, 180, 0)`, which points local -z at the door, so the face looks through the hatch with no change to `Door.cs`;
  - **the right hand is at local -x.** A figure facing -z has its right at -x, so the player sees the carried thing on the screen's left of the figure. (Today's code holds things at +x, the figure's left.)
- **How this was checked:** `FIGURES_VERIFY=1` reads `Figures.fbx` with `io_scene_fbx.parse_fbx` and applies Unity's import flip (x → -x):
  - **GlobalSettings:** UpAxis Y+, FrontAxis Z+, CoordAxis X+, UnitScaleFactor 100. These match `Apparatus.fbx`, `Bottles.fbx` and `LabRoom.fbx`. The vertex values are in metres.
  - **Transforms:** no model has a rotation or a scale, and no mesh has an offset from its empty.
  - **The face:** the head's most forward vertex, the nose tip, is at (0, 1.555, -0.122).
  - **The hands and neck:** `BodyCloak__Anchor_HandR` is at (-0.170, 0.975, -0.280), in front of the figure and to its right. `Neck` is at (0, 1.400, 0).
  - **The reach:** `Quaternion.AngleAxis(+40, Vector3.right)` about `ArmReach__Anchor_Elbow` moves `__Anchor_Palm` from (0.159, 0.972, -0.258) to (0.159, 1.161, -0.253), so it lifts. A negative angle lowers it.
  - The numbers use Unity's own rotation formula, which is the right-hand formula applied numerically.
  - This was not confirmed inside Unity itself.

## Pieces

All sizes and bounds are in Unity figure-local metres for a body of height 1.0: x is the figure's left, y is up, z is behind the figure (the face looks to -z). Triangle counts are after triangulation; the budgets are the brief's.

| Piece | What it is | Tris (budget) | Bounds x / y / z |
|---|---|---|---|
| BodyCloak | a long traveller's cloak closed at the front, one edge over the other, a clasp at the throat; boot toes under the hem; the forearms come out through the front | 1500 (2500) | -0.36..0.36 / 0..1.42 / -0.32..0.27 |
| BodyRobe | a friar's or priest's habit: belted with a rope girdle, its knotted ends hanging at the right; a scapular panel down the front; wide hanging sleeves | 2450 (2500) | -0.31..0.29 / 0..1.44 / -0.32..0.26 |
| BodyDress | a long full-skirted kirtle, fitted at the waist; a shawl over the shoulders crossing in a V at the breast and pointed down the back | 2312 (2500) | -0.35..0.35 / 0..1.43 / -0.32..0.31 |
| BodyCoat | a man's knee-length coat with a standing collar and a belt with a buckle, a purse at the right hip and a knife at the left; hose, and boots with turned-down tops | 2280 (2500) | -0.26..0.27 / 0..1.44 / -0.32..0.20 |
| BodySmall | a child's smock to the knee, hose and little boots; about 1.0 m to the neck, not to be shrunk | 1340 (2500) | -0.21..0.20 / 0..1.02 / -0.24..0.17 |
| Head | a bald head: a big wedge nose, heavy dark brows, dark diamond eyes, a mouth, ears, a squared chin, a neck reaching down into the collar | 626 (800) | -0.09..0.09 / 1.33..1.69 / -0.12..0.10 |
| CoverHood | a hood pulled up, deep enough to shadow the face, with a dark lining and a roll round the opening; a short dagged shoulder cape and a tail (liripipe) down the back | 768 (800) | -0.29..0.30 / 1.19..1.79 / -0.23..0.24 |
| CoverCowl | a monk's cowl thrown back and bunched round the neck, the empty hood hanging behind, on a round shoulder cape to the elbows; a tonsure | 784 (800) | -0.35..0.34 / 1.08..1.66 / -0.28..0.29 |
| CoverCap | a pale linen coif over the ears, baggy behind, with a hemmed edge and a dark ragged fringe under it | 470 (800) | -0.11..0.11 / 1.52..1.71 / -0.11..0.16 |
| CoverHat | a broad-brimmed felt hat with a low round crown and a band, the brim drooping in front and behind; hair at the back and sides | 498 (800) | -0.20..0.21 / 1.53..1.76 / -0.19..0.20 |
| CoverVeil | a dark veil close round the face (with a roll at its edge), one end wrapped across the throat, falling in folds over the shoulders and back | 732 (800) | -0.30..0.29 / 1.12..1.73 / -0.16..0.26 |
| CoverBare | cropped hair, a ragged fringe, a few tufts so the outline is hair and not a helmet | 304 (800) | -0.10..0.10 / 1.53..1.71 / -0.10..0.14 |
| CarryLantern | an iron lantern: a base, four corner bars, a cone top and a ring through the fist; horn panes on three sides, the front's little door open and swung aside so the flame shows; a candle stub. `__Flame` is a round teardrop (48 tris) | 436 (600) | -0.24..-0.04 / 0.65..0.98 / -0.35..-0.21 |
| CarryStaff | a tall walking staff, slightly crooked, with a knob and an iron ferrule; planted in the snow ahead and to the right | 140 (600) | -0.22..-0.12 / 0..1.67 / -0.35..-0.22 |
| CarryCrook | (extra) a shepherd's crook with its hook turned out to the right, the same shaft | 264 (600) | -0.33..-0.12 / 0..1.72 / -0.35..-0.23 |
| CarryBasket | a wicker basket with a rim, a linen cloth tucked over it and its handle through the fist; it hangs in front of the right thigh | 474 (600) | -0.35..0.02 / 0.62..0.99 / -0.47..-0.21 |
| CarryBundle | a cloth bundle knotted on top, its two ears up, held at the breast on the right forearm | 368 (600) | -0.22..0.12 / 0.98..1.26 / -0.41..-0.21 |
| ArmReach | the left forearm in a sleeve with a cuff, and the hand palm-up with the thumb inward; this is the left forearm every body leaves out | 208 (400) | 0.12..0.26 / 0.93..1.12 / -0.32..0.05 |

The whole kit is 15,954 triangles. One caller on screen uses a body, the head, a cover, perhaps a carried thing and the arm: at most about 4,300 triangles (the robe with the cowl and a lantern).

### Anchors (Unity figure-local metres)

| Anchor | Position | What it marks |
|---|---|---|
| Body{Cloak,Robe,Dress,Coat}__Anchor_Neck | (0, 1.400, 0) | where the head's neck meets the collar (the same on all four adult bodies) |
| Body{Cloak,Robe,Dress,Coat}__Anchor_HandR | (-0.170, 0.975, -0.280) | the middle of the right fist: what is carried is held here |
| Body{Cloak,Robe,Dress,Coat}__Anchor_ElbowL | (0.205, 1.060, 0.005) | the left elbow: ArmReach's hinge |
| BodySmall__Anchor_Neck | (0, 1.010, 0) | |
| BodySmall__Anchor_HandR | (-0.125, 0.705, -0.205) | |
| BodySmall__Anchor_ElbowL | (0.155, 0.765, 0.005) | |
| Head__Anchor_Neck | (0, 1.400, 0) | the head's own attach point (= an adult body's Neck) |
| Head__Anchor_Crown | (0, 1.691, -0.004) | the top of the skull |
| Cover*__Anchor_Neck | (0, 1.400, 0) | the same as Head's: covers share the head's origin and move with it |
| Carry*__Anchor_Grip | (-0.170, 0.975, -0.280) | the carried thing's attach point (= an adult body's HandR) |
| CarryLantern__Anchor_Flame | (-0.170, 0.733, -0.280) | the flame's middle: put the lantern's point light here, or a little in front |
| ArmReach__Anchor_Elbow | (0.205, 1.060, 0.005) | the hinge (= an adult body's ElbowL) |
| ArmReach__Anchor_Palm | (0.159, 0.972, -0.258) | the middle of the palm at rest: where a bottle would sit in the hand |

## Putting a caller together

On an adult body of height 1.0, every piece drops in at the figure's origin with no offset: a body, the Head, one Cover, a Carry and ArmReach, all at local (0, 0, 0). To scale for the look, do it in Unity's figure frame like this. The previews were assembled with exactly this recipe, in Blender (`assembly()` in the script).

```csharp
// root: the caller (Door.cs turns it to face the door). Everything below it is local.
float k = Mathf.Clamp(look.height, 0.6f, 1.2f), g = Mathf.Clamp(look.girth, 0.7f, 1.5f);
string bodyName = BodyFor(look);                       // see the mapping below
bool small = bodyName == "BodySmall";
Vector3 S = small ? Vector3.one : new Vector3(g, k, g);              // the body: wider with girth, taller with height

var lean = new GameObject("Lean").transform;           // stoop: the whole figure leans forward about its feet
lean.SetParent(root, false);
lean.localRotation = Quaternion.Euler(-Mathf.Clamp01(look.stoop * 2f) * 9f, 0f, 0f);   // negative x leans toward -z, the door

var body = Place(bodyName, lean, Vector3.zero, S);
Vector3 neck  = Vector3.Scale(Anchor(bodyName, "Neck"), S);
Vector3 hand  = Vector3.Scale(Anchor(bodyName, "HandR"), S);
Vector3 elbow = Vector3.Scale(Anchor(bodyName, "ElbowL"), S);

// head and cover: at the neck, a little bigger or smaller with height and girth (half as much as the body)
float hw = small ? 0.88f : Mathf.Lerp(1f, g, 0.5f), hk = small ? 0.88f : Mathf.Lerp(1f, k, 0.5f);
Vector3 H = new Vector3(hw, hk, hw);
Place("Head", lean, neck - Vector3.Scale(new Vector3(0, 1.4f, 0), H), H);
// covers that lie on the shoulders (hood, cowl, veil) widen with the body, so the body never pokes through their capes
bool caped = look.head == "hood" || look.head == "cowl" || look.head == "veil";
float cw = small ? 0.88f : (caped ? Mathf.Max(hw, g) : hw);
Vector3 C = new Vector3(cw, hk, cw);
Place(CoverFor(look.head), lean, neck - Vector3.Scale(new Vector3(0, 1.4f, 0), C), C);

// what is carried: its Grip at the fist, not scaled (a child's: 0.8)
if (look.carries != "none") { float c = small ? 0.8f : 1f; Place(CarryFor(look), lean, hand - Grip * c, Vector3.one * c); }

// the left forearm: a hinge at the elbow that turns about x; the forearm scaled as the body is, INSIDE the hinge
var hinge = new GameObject("Elbow").transform;
hinge.SetParent(lean, false);
hinge.localPosition = elbow;
Vector3 A = small ? Vector3.one * 0.78f : S;
Place("ArmReach", hinge, -Vector3.Scale(new Vector3(0.205f, 1.06f, 0.005f), A), A);
// to reach for a bottle: hinge.localRotation = Quaternion.AngleAxis(reachDeg, Vector3.right);
```

`Place(name, parent, localPosition, localScale)` instantiates the piece's empty. `Anchor()` and `Grip` read the anchors' `localPosition` (e.g. `Grip` = (-0.17, 0.975, -0.28)).

- **Why the scale goes inside the hinge:** if the hinge itself were scaled (g, k, g) and then turned, the forearm would shear as it turns.
- **The body's own right forearm** is part of the body mesh, so it scales with the body. ArmReach is scaled the same way so the two match.

### Which pieces for which look

| look | piece |
|---|---|
| head: hood, cowl, cap, hat, veil, bare | CoverHood, CoverCowl, CoverCap, CoverHat, CoverVeil, CoverBare |
| carries: lantern, staff, basket, bundle | CarryLantern, CarryStaff, CarryBasket, CarryBundle (none: nothing) |
| body (there is no field for it yet) | height < 0.8 → BodySmall; else by head: cowl → BodyRobe, veil → BodyDress, hood → BodyCloak, hat / cap / bare → BodyCoat |

Looked at against the callers' files, that fallback gives everyone a sensible body, with these exceptions:

- **The priest** (bare, lantern) would get a coat; he should have **BodyRobe**.
- **The pedlar** (hat, staff, girth 1.2) gets a coat; a **BodyCloak** suits a traveller better and reads as a big tent with a broad hat over it (see the previews).
- **Hob the shepherd** would be best with **CarryCrook** instead of CarryStaff.

I suggest two optional fields in `Look`. These are content changes for whoever owns the callers; `tools/check_callers.py` lists the allowed values in `HEADS` and `CARRIES`, and the new value would be added there too.

- `body` ("cloak", "robe", "dress", "coat", "small"), falling back to the mapping above.
- `"crook"` as a value of `carries`.

The child bodies:

- Nessa (0.70) and Alys (0.72) are drawn as children, and Tobin (0.78) as a boy, on BodySmall.
- BodySmall's shoulders are where today's code puts a 0.72-height caller's (1.36 × 0.72 ≈ 0.98). It is not shrunk further: at 0.7 the child is about 1.27 m tall with the head at 0.88.
- If a taller child is wanted, scale BodySmall uniformly by up to height / 0.72.

### Stoop

Today's code leans the whole figure up to 16°. The modelled figures look better leaning less: the previews use at most **9°**, about the feet, with stoop × 2 clamped to 1.

- Lean the whole figure as one. Don't tilt the head on its own: the hood's, cowl's and veil's capes would swing into the chest.
- A staff planted in the snow sinks a few centimetres when its holder leans. Nobody will see it through the hatch.

### The reach

- **The axis:** `hinge.localRotation = Quaternion.AngleAxis(deg, Vector3.right)` about the elbow; **positive lifts.**
- **Rest:** at 0° the forearm points forward and 18.5° down, palm up, with the hand resting at the belly.
- **Suggested angles:**
  - +18° brings the forearm level;
  - **+30° to +35° is a natural "hand it here"**;
  - +60° or more brings the hand up toward the face.
- **Where the bottle goes:** at `Palm` (rotate it with the hinge).
- **Through the hatch:** the hatch is 1.5 m away, so the hand cannot really reach it; this is a gesture. To pass a bottle across, fly the bottle from the hatch to `Palm`.

## The lantern

- **Hanging:** the lantern hangs from the right fist by its ring.
- **The flame:** `CarryLantern__Flame` is a round teardrop, never flat, because the flame shader prints flat faces seen square-on as paper. Its origin is the piece origin, so flicker it by scaling about `__Anchor_Flame`, not about its own pivot.
- **The front is open:** the door is swung aside, so the flame shows to the player. The three horn panes are pale (0.82): lit by the flame they print as paper, which reads as glowing horn.
- **The light:** today's code adds a point light and a `Flicker` itself. Keep doing that at `Flame` + (0, 0.03, -0.06).

## The print

Classes and tones (0 black .. 1 paper):

| Class | Number | Used for (tone) |
|---|---|---|
| CLOTH | 10 | every garment: cloak 0.22, habit 0.18, kirtle 0.2, shawl 0.3, coat 0.24, smock 0.3, hose 0.15; hood 0.2, cowl 0.17, hat 0.15, veil 0.14; hair 0.24; linen coif 0.76, basket cloth 0.8, bundle 0.6, rope 0.34 |
| DEFAULT | 0 | face and hands 0.86, nose 0.7, neck 0.25, brows 0.18, eyes 0.08, mouth 0.28; boots 0.1, belt 0.12 |
| WOOD | 1 | staff and crook 0.3, wicker 0.45 |
| IRON | 4 | lantern frame 0.1, ferrules, the cloak's clasp 0.16 |
| FLAME | 9 | the lantern's flame (Flame kind) |

Nothing uses SNOW (6), PINE (7) or SKY (15). UV1.x is 1 everywhere, so all of it prints in the outdoor navy.

- **Vertical lines on the cloth.** `bake()` cuts rings (horizontal lines) on CLOTH whose grain is near vertical. For gowns hanging in folds the carving wants vertical lines, as today's `MeshKit` figure has, so every garment is split before the bake by the way its faces face: front, back, the two sides, the diagonals between them, and up/down. Each part's grain is tilted 28° toward its faces. `bake()` then picks the horizontal axis on every part, so the lines run straight down the folds. The parts are welded back together after the bake, and the UV seams stay per corner.
- **The neck prints darker (0.25).** The game's exposure is 2.0 with paper above 0.45, so anything paler than about 0.22 in full light prints as bare paper. With the hatch's light straight on, a pale neck ran into the pale face as one long shape. Printed at 0.25, the neck takes lines like the shadow under a jaw in a woodcut, and the face reads apart from it. If a pale neck is wanted, repaint the Head mesh's vertices whose tone is 0.25: those are exactly the neck. Every Head vertex below y 1.475 is neck, and the neck reaches up to y 1.52 inside the jaw.
- **Where the light falls:** faces and hands lit from the hatch print as paper with dark eyes, brows and mouth. Garments facing the hatch print as light hatching; their sides and undersides print as solid ink.

## Previews (`previews/`)

All are Workbench renders, except `print_hatch.png`, which is EEVEE with a material that does roughly what `PrintInk` does with the baked data:

- tone = vertex tone × diffuse light × 2;
- solid below 0.06, paper above 0.45;
- line width (1 - t) × 0.9 + 0.05 of the class's period, across UV0.x;
- ink (30, 36, 72) on paper (241, 234, 217).

There is a warm point light at the hatch, a dim moon behind, and the lantern's own light. The preview does not draw the game's line wobble, dashes or screen-space octaves.

| File | What it shows |
|---|---|
| `print_hatch.png` | **the main check**: twelve callers from the hatch (eye 1.5 m high, 1.6 m away, looking a little down, 58° field), printed. Top row: a hooded boy with a lantern (cloak, 0.84), the shepherd (coat, coif, crook), Brother Anselm (robe, cowl, lantern, girth 1.25, reaching 35°), the widow (dress, veil, basket), the bailiff (coat, hat, girth 1.25), the pedlar (cloak, hat, bundle). Bottom row: Old Wat (coat, bare, staff, stoop 0.4), the lady's maid (dress, coif), Nessa (small, hood), Alys (small, bare), Ellen Wray (cloak, hood, staff, stoop 0.4), the priest (robe, bare, lantern) |
| `callers_front.png`, `callers_3q.png` | the eight callers of the top row and Wat and the maid, side by side, from the front and from three-quarters |
| `callers_more.png` | Nessa, Alys, Ellen, the priest, Lady Isolde veiled, and Hob hooded with a crook |
| `hatch_view.png` | three callers from the hatch, unprinted (the boy, Anselm reaching, the widow) |
| `kit_bodies.png` | the five bodies with ArmReach at rest, front and side |
| `kit_heads.png` | the six covers on the head, and the bare head: front, three-quarters, side |
| `kit_carried.png` | the five carried things |
| `kit_reach.png` | the maid with ArmReach at 0°, 30°, 60° and 90° |

## Not certain, or not done

- **Nothing was seen in Unity.** In particular, check that the Print Ink material shows the outdoor navy, with UV1 "Place" read as the second UV channel, as on the room's snow.
- **The print preview is an approximation.** Its lights are not the game's, so the balance of solid, hatching and paper will differ. Check the hatch view in a build.
- **Matched to the woodcut portraits, against the brief in two places:**
  - **CoverCowl is the cowl thrown back over a tonsure,** as Anselm's portrait shows, rather than worn up. The brief's cowl was up; worn up it looked almost the same as the hood from the hatch.
  - **CoverVeil is a dark veil wrapped round the face and throat** (Agnes, Isolde), not a white wimple. A wimple version was built first and read strongly as a nun.
  - **CoverCap is a pale linen coif** (Tobin, Wenna, the maid), not a dark wool cap. The wool cap kept reading as a bowler.
  - Each is a short change in the script if the brief's version is wanted.
- **CarryCrook is an extra piece.** It needs a look value, or a rule for Hob.
- **A carried thing on BodySmall:** no child in the callers' files carries anything. The 0.8 scale is a guess.
- **Extreme girth with a tight cover:** girth 1.5 is outside the files' range (0.8 to 1.25). Above about 1.3, a body's shoulders may show through the hood's cape unless the cover is widened with `Mathf.Max(hw, g)`, as the recipe does.
- **The walk:** the figures have no legs that move. The coat's legs simply glide when `Door.cs` walks a caller up the lane, as today's figure does.
