using System.Collections;
using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The Alchemy Table, built in code: an oak stand, a round brass field where
	/// doubled Ingredients may lie, and the square brass plate engraved with the
	/// 25 x 25 map (the engraving maps come from tools/alchemy/plate_texture.py).
	/// It holds the state of a brew being planned: tokens on the tray or the plate,
	/// the halving compass, nails, silk threads, and the squares already found.
	/// TableView is how the player works it.
	///
	/// Local space: Y up, the plate centred over the origin, +Z toward Fire (the top
	/// of the map), +X toward Air. Map units are squares, x and y from -12.5 to 12.5.
	public class AlchemyTable : MonoBehaviour
	{
		public Material ink, metal, plateMetal, diskMetal, living, glass, flame;
		public TextAsset plantsJson, potionsJson, regionsJson;

		public const float OakTop = 0.87f, DiskTop = 0.886f, PlateTop = 0.9f;
		public const float PlateSize = 0.82f, DiskRadius = 0.66f, OakSize = 1.6f;
		public const float Cell = PlateSize * 25f / 27.4f / 25f;      // one square: about 3 cm
		public const float TokenRadius = 0.0115f, TokenHeight = 0.006f;
		public const float SnapSquares = 1.6f;                        // how near its square a token must be dropped

		static readonly Color Brass = new Color(0.86f, 0.66f, 0.32f);
		static readonly Color Silver = new Color(0.84f, 0.86f, 0.88f);
		static readonly Color Silk = new Color(0.78f, 0.12f, 0.12f, 0.5f);

		public class Token
		{
			public Ingredient ing;
			public GameObject go;
			public bool onPlate;
			public int traySlot;
			public bool proof;      // a tin copy for planning: free, and no use in the cauldron
		}
		public class Nail { public Vector2 map; public GameObject go; }
		public class Thread { public Token from; public Nail to; public GameObject go; }

		public readonly List<Token> tokens = new List<Token>();
		public readonly List<Nail> nails = new List<Nail>();
		public readonly List<Thread> threads = new List<Thread>();
		public readonly HashSet<Vector2Int> found = new HashSet<Vector2Int>();
		GameObject compass, compassResting, highlight, crossMark;
		Transform tray, built;

		public static AlchemyTable Instance { get; private set; }

		void Awake()
		{
			Instance = this;
			if (plantsJson != null)
				AlchemyData.Load(plantsJson, potionsJson, regionsJson);
			Build();
		}

		// ---------------------------------------------------------------- building

		void Build()
		{
			built = new GameObject("Built").transform;
			built.SetParent(transform, false);
			var w = transform.localToWorldMatrix;

			ApparatusKit.Use(ink, glass, living, flame);
			bool modelled = ApparatusKit.Attach("TableOak", built, null, true, "Table") != null;
			if (modelled)
			{
				ApparatusKit.Attach("TableDressing", built, null, true, "Table");
				BuildPlate(w);
				return;
			}
			// the oak stand: a thick top, an apron, four legs; the grain runs across the top
			var oak = new MeshKit(w).Paint(MeshKit.Ink(0.48f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			oak.Box(new Vector3(0, OakTop - 0.03f, 0), new Vector3(OakSize, 0.06f, OakSize));
			oak.Paint(MeshKit.Ink(0.36f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			float l = OakSize * 0.5f - 0.11f;
			foreach (var c in new[] { new Vector2(-l, -l), new Vector2(l, -l), new Vector2(-l, l), new Vector2(l, l) })
				oak.Box(new Vector3(c.x, (OakTop - 0.06f) * 0.5f, c.y), new Vector3(0.1f, OakTop - 0.06f, 0.1f));
			oak.Paint(MeshKit.Ink(0.32f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			oak.Box(new Vector3(0, OakTop - 0.13f, -l), new Vector3(OakSize - 0.24f, 0.12f, 0.04f));
			oak.Box(new Vector3(0, OakTop - 0.13f, l), new Vector3(OakSize - 0.24f, 0.12f, 0.04f));
			oak.Paint(MeshKit.Ink(0.32f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.forward);
			oak.Box(new Vector3(-l, OakTop - 0.13f, 0), new Vector3(0.04f, 0.12f, OakSize - 0.24f));
			oak.Box(new Vector3(l, OakTop - 0.13f, 0), new Vector3(0.04f, 0.12f, OakSize - 0.24f));
			// stretchers near the floor
			oak.Box(new Vector3(0, 0.12f, -l), new Vector3(OakSize - 0.24f, 0.06f, 0.05f));
			oak.Box(new Vector3(0, 0.12f, l), new Vector3(OakSize - 0.24f, 0.06f, 0.05f));
			// the tray along the near edge, for tokens not yet on the map
			oak.Paint(MeshKit.Ink(0.55f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			oak.Box(new Vector3(0, OakTop + 0.006f, -0.72f), new Vector3(0.9f, 0.012f, 0.12f));
			oak.Box(new Vector3(0, OakTop + 0.016f, -0.78f), new Vector3(0.9f, 0.02f, 0.012f));
			oak.Box(new Vector3(0, OakTop + 0.016f, -0.66f), new Vector3(0.9f, 0.02f, 0.012f));
			oak.Make("Oak stand", built, ink);
			BuildPlate(w);
		}

		/// The brass field, the plate, the tray, the instruments and the lamp: modelled ones if the Table
		/// model has them (tools/blender/unity/table.py), else simple shapes.
		void BuildPlate(Matrix4x4 w)
		{
			// the round brass field and the square plate on it
			var disk = new MeshKit(w).Paint(Brass * 0.93f, MeshKit.Uv.None).Planar(Vector3.zero, new Vector2(DiskRadius * 2, DiskRadius * 2));
			disk.Cylinder(new Vector3(0, OakTop, 0), DiskRadius, DiskTop - OakTop, 96);
			disk.Make("Brass field", built, diskMetal);
			var plate = new MeshKit(w).Paint(Brass, MeshKit.Uv.None).Planar(Vector3.zero, new Vector2(PlateSize, PlateSize));
			plate.Box(new Vector3(0, (DiskTop + PlateTop) * 0.5f, 0), new Vector3(PlateSize, PlateTop - DiskTop, PlateSize));
			plate.Make("Brass plate", built, plateMetal);

			tray = new GameObject("Tray").transform;
			tray.SetParent(transform, false);
			tray.localPosition = new Vector3(0, OakTop + 0.012f, -0.72f);

			// the instruments resting on the right of the stand: the silver compass,
			// a spool of red silk, a dish of nails
			compassResting = new GameObject("Compass (resting)");
			compassResting.transform.SetParent(transform, false);
			if (Part("CompassResting", compassResting.transform, TablePart.Kind.Compass) == null)
				OldCompass();
			if (Part("Spool", built, TablePart.Kind.Thread) == null)
				OldSpool(w);
			if (Part("NailDish", built, TablePart.Kind.Clear) == null)
				OldNails(w);
			BuildLamp(w);
		}

		/// A modelled instrument: each of its meshes takes clicks as the given part of the Table.
		Transform Part(string piece, Transform parent, TablePart.Kind kind)
		{
			var root = ApparatusKit.Attach(piece, parent, null, true, "Table");
			if (root == null)
				return null;
			foreach (var mf in root.GetComponentsInChildren<MeshFilter>())
			{
				mf.gameObject.AddComponent<BoxCollider>();
				mf.gameObject.AddComponent<TablePart>().kind = kind;
			}
			return root;
		}

		void OldCompass()
		{
			var cr = new MeshKit(transform.localToWorldMatrix).Paint(Silver, MeshKit.Uv.None);
			Vector3 hinge = new Vector3(0.6f, OakTop + 0.012f, 0.2f);
			cr.Rod(hinge, hinge + new Vector3(0.012f, 0, -0.17f), 0.008f);
			cr.Rod(hinge, hinge + new Vector3(-0.012f, 0, -0.17f), 0.008f);
			cr.Cylinder(hinge - new Vector3(0, 0.008f, 0), 0.012f, 0.016f, 20);
			var crgo = cr.Make("Compass", compassResting.transform, metal);
			crgo.AddComponent<BoxCollider>();
			crgo.AddComponent<TablePart>().kind = TablePart.Kind.Compass;
		}

		void OldSpool(Matrix4x4 w)
		{
			var spool = new MeshKit(w).Paint(Brass * 0.8f, MeshKit.Uv.None);
			Vector3 sp = new Vector3(0.62f, OakTop, -0.12f);
			spool.Cylinder(sp, 0.026f, 0.006f, 24);
			spool.Cylinder(sp + Vector3.up * 0.046f, 0.026f, 0.006f, 24);
			spool.Cylinder(sp + Vector3.up * 0.006f, 0.008f, 0.04f, 12);
			var spgo = spool.Make("Spool", built, metal);
			var silk = new MeshKit(w).Paint(new Color(Silk.r, Silk.g, Silk.b, 0.5f), MeshKit.Uv.None);
			silk.Cylinder(sp + Vector3.up * 0.007f, 0.019f, 0.038f, 24);
			var sgo = silk.Make("Silk", spgo.transform, living);
			spgo.AddComponent<BoxCollider>();
			spgo.AddComponent<TablePart>().kind = TablePart.Kind.Thread;
		}

		void OldNails(Matrix4x4 w)
		{
			var dish = new MeshKit(w).Paint(Silver * 0.9f, MeshKit.Uv.None);
			Vector3 dp = new Vector3(0.6f, OakTop, -0.4f);
			dish.Cylinder(dp, 0.05f, 0.012f, 28, 0.06f, true);
			for (int k = 0; k < 7; k++)
			{
				float a = k * 2.4f;
				Vector3 c = dp + new Vector3(Mathf.Cos(a) * 0.025f, 0.016f, Mathf.Sin(a) * 0.025f);
				dish.Rod(c, c + new Vector3(Mathf.Sin(a) * 0.03f, 0.003f, Mathf.Cos(a) * 0.03f), 0.003f, 5);
			}
			var dgo = dish.Make("Nails", built, metal);
			dgo.AddComponent<BoxCollider>();
			dgo.AddComponent<TablePart>().kind = TablePart.Kind.Clear;
		}

		void BuildLamp(Matrix4x4 w)
		{
			// a lamp hangs low over the plate, so the engraving can be read
			var lamp = new GameObject("Lamp over the Table");
			lamp.transform.SetParent(transform, false);
			lamp.transform.localPosition = new Vector3(0, PlateTop + 1.35f, 0.05f);
			var li = lamp.AddComponent<Light>();
			// a spot looking down: one shadow map, not a point light's six (the tablet's GPU)
			li.type = LightType.Spot;
			lamp.transform.localRotation = Quaternion.Euler(90f, 0f, 0f);
			li.spotAngle = 118f;
			li.innerSpotAngle = 70f;
			li.color = new Color(1f, 0.8f, 0.55f);
			li.intensity = 3.4f;
			li.range = 4.2f;
			li.shadows = LightShadows.Soft;
			var lampAnchors = new Dictionary<string, Vector3>();
			if (ApparatusKit.Attach("TableLamp", built, lampAnchors, false, "Table") != null)
			{
				if (lampAnchors.TryGetValue("Light", out var lp))
					lamp.transform.localPosition = lp;
			}
			else
			{
				var lampBody = new MeshKit(w).Paint(MeshKit.Ink(0.3f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
				lampBody.Cylinder(lamp.transform.localPosition + Vector3.up * 0.06f, 0.07f, 0.12f, 16, 0.03f);
				lampBody.Rod(lamp.transform.localPosition + Vector3.up * 0.18f, lamp.transform.localPosition + Vector3.up * 1.6f, 0.006f);
				lampBody.Make("Lamp", built, ink, false);
			}

			var col = gameObject.AddComponent<BoxCollider>();
			col.center = new Vector3(0, OakTop * 0.5f, 0);
			col.size = new Vector3(OakSize, OakTop + 0.04f, OakSize);
		}

		// ---------------------------------------------------------------- map and places

		/// The height of whatever surface lies under a map point.
		public static float SurfaceAt(Vector2 map)
		{
			float half = PlateSize * 0.5f / Cell;
			if (Mathf.Abs(map.x) <= half && Mathf.Abs(map.y) <= half)
				return PlateTop;
			return map.magnitude * Cell <= DiskRadius ? DiskTop : OakTop;
		}

		public static Vector3 MapToLocal(Vector2 map) => new Vector3(map.x * Cell, SurfaceAt(map), map.y * Cell);
		public Vector3 MapToWorld(Vector2 map) => transform.TransformPoint(MapToLocal(map));
		public Vector2 WorldToMap(Vector3 world)
		{
			Vector3 l = transform.InverseTransformPoint(world);
			return new Vector2(l.x / Cell, l.z / Cell);
		}
		public static bool OnField(Vector2 map) => map.magnitude * Cell <= DiskRadius;

		public const int TraySlots = 12;
		public int TrayFree => TraySlots - tokens.FindAll(t => !t.onPlate && !t.proof).Count;
		static readonly Color Tin = new Color(0.62f, 0.66f, 0.68f);

		Vector3 TraySpot(int slot) => tray.localPosition + new Vector3(-0.39f + slot * 0.065f, TokenHeight * 0.5f, 0);

		// ---------------------------------------------------------------- tokens

		/// A made Ingredient's brass token, set on the tray. (With proof: a tin copy, set
		/// straight on the map; see AddProof.)
		public Token AddToken(Ingredient ing, bool proof = false)
		{
			int slot = 0;
			while (tokens.Exists(t => !t.onPlate && t.traySlot == slot))
				slot++;
			var t = new Token { ing = ing, traySlot = slot, proof = proof };
			if (!proof)
			{
				// once made, an Ingredient's place is known for good: its proof goes in the drawer
				string key = ing.plant.name + "|" + ing.path;
				if (!ing.doubled && !Game.S.proofs.Contains(key))
					Game.S.proofs.Add(key);
			}
			var go = new GameObject((proof ? "Proof " : "Token ") + ing.Name);
			go.transform.SetParent(transform, false);
			var k = new MeshKit(Matrix4x4.identity).Paint(proof ? Tin : Brass * 1.02f, MeshKit.Uv.None);
			k.Cylinder(new Vector3(0, -TokenHeight * 0.5f, 0), TokenRadius, TokenHeight, 28, TokenRadius * 0.86f);
			k.Make("Disc", go.transform, metal);
			var marks = new MeshKit(Matrix4x4.identity).Paint(ing.doubled ? new Color(0.35f, 0.5f, 0.9f) : new Color(0.25f, 0.2f, 0.15f), MeshKit.Uv.None);
			marks.Cylinder(new Vector3(0, TokenHeight * 0.5f, 0), TokenRadius * 0.35f, 0.0008f, 16);
			marks.Make("Stamp", go.transform, living, false);
			var sc = go.AddComponent<SphereCollider>();
			sc.radius = TokenRadius * 1.6f;
			go.AddComponent<TablePart>().token = t;
			go.transform.localPosition = TraySpot(slot);
			t.go = go;
			tokens.Add(t);
			return t;
		}

		/// Lay a tin proof of a known Ingredient on the map, to plan a brew without spending anything.
		public Token AddProof(Ingredient ing)
		{
			var t = AddToken(ing, true);
			t.onPlate = true;
			t.go.transform.localPosition = TokenRest(t);
			return t;
		}

		public void ClearProofs()
		{
			foreach (var t in tokens.FindAll(x => x.proof))
				Remove(t);
		}

		/// The trigon: halves two sides and ties both threads in one move.
		public bool Trigon()
		{
			var on = tokens.FindAll(t => t.onPlate);
			if (on.Count != 3)
				return false;
			ClearConstruction();
			Tie(on[0], Halve(on[1], on[2]));
			Tie(on[1], Halve(on[0], on[2]));
			PutCompassAway();
			return true;
		}

		public Vector3 TokenRest(Token t) => t.onPlate ? MapToLocal(t.ing.Point) + Vector3.up * TokenHeight * 0.5f : TraySpot(t.traySlot);

		/// Would dropping this token at map point m set it on its own square?
		public static bool NearItsPlace(Token t, Vector2 m) => (m - t.ing.Point).magnitude <= SnapSquares;

		public void SetOnPlate(Token t, bool on)
		{
			t.onPlate = on;
			if (!on)
			{
				int slot = 0;
				while (tokens.Exists(o => o != t && !o.onPlate && o.traySlot == slot))
					slot++;
				t.traySlot = slot;
				// threads tied to it come away
				foreach (var th in threads.FindAll(x => x.from == t))
					RemoveThread(th);
			}
			StartCoroutine(Slide(t.go.transform, TokenRest(t)));
		}

		public void Remove(Token t)
		{
			foreach (var th in threads.FindAll(x => x.from == t))
				RemoveThread(th);
			tokens.Remove(t);
			Destroy(t.go);
		}

		IEnumerator Slide(Transform tr, Vector3 to)
		{
			Vector3 from = tr.localPosition;
			float lift = 0.03f;
			for (float s = 0; s < 1f; s += Time.deltaTime / 0.25f)
			{
				float e = s * s * (3 - 2 * s);
				tr.localPosition = Vector3.Lerp(from, to, e) + Vector3.up * lift * Mathf.Sin(e * Mathf.PI);
				yield return null;
			}
			tr.localPosition = to;
		}

		// ---------------------------------------------------------------- the halving compass and nails

		/// Open the compass across two tokens and drive a nail at their exact middle.
		public Nail Halve(Token a, Token b)
		{
			Vector2 mid = (a.ing.Point + b.ing.Point) * 0.5f;
			var existing = nails.Find(n => (n.map - mid).sqrMagnitude < 1e-4f);
			ShowCompass(a.ing.Point, b.ing.Point);
			if (existing != null)
				return existing;
			var nail = new Nail { map = mid };
			var go = new GameObject("Nail");
			go.transform.SetParent(transform, false);
			var k = new MeshKit(Matrix4x4.identity).Paint(Silver, MeshKit.Uv.None);
			k.Cylinder(Vector3.zero, 0.0016f, 0.014f, 8);
			k.Cylinder(new Vector3(0, 0.014f, 0), 0.0045f, 0.0025f, 14);
			k.Make("Pin", go.transform, metal);
			go.AddComponent<SphereCollider>().radius = 0.012f;
			go.AddComponent<TablePart>().nail = nail;
			go.transform.localPosition = MapToLocal(mid);
			nail.go = go;
			nails.Add(nail);
			return nail;
		}

		void ShowCompass(Vector2 a, Vector2 b)
		{
			if (compass != null)
				Destroy(compass);
			compassResting.SetActive(false);
			Vector3 pa = MapToLocal(a), pb = MapToLocal(b);
			Vector3 mid = (pa + pb) * 0.5f;
			Vector3 side = Vector3.Cross((pb - pa).normalized, Vector3.up);
			// the hinge stands up off the plate, toward the player's side
			if (side.z > 0) side = -side;
			Vector3 hinge = mid + Vector3.up * Mathf.Min(0.12f, (pb - pa).magnitude * 0.3f) + side * 0.03f;
			var k = new MeshKit(transform.localToWorldMatrix).Paint(Silver, MeshKit.Uv.None);
			k.Rod(hinge, pa, 0.006f);
			k.Rod(hinge, pb, 0.006f);
			k.Cylinder(hinge - Vector3.up * 0.009f, 0.011f, 0.018f, 18);
			// the scribe line down to the nail
			k.Rod(hinge, mid, 0.0015f, 4);
			compass = k.Make("Compass (open)", transform, metal);
		}

		public void PutCompassAway()
		{
			if (compass != null)
				Destroy(compass);
			compass = null;
			compassResting.SetActive(true);
		}

		// ---------------------------------------------------------------- threads

		public Thread Tie(Token from, Nail to)
		{
			if (threads.Exists(t => t.from == from && t.to == to))
				return null;
			var th = new Thread { from = from, to = to };
			Vector3 a = MapToLocal(from.ing.Point) + Vector3.up * TokenHeight;
			Vector3 b = MapToLocal(to.map) + Vector3.up * 0.012f;
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(Silk.r, Silk.g, Silk.b, 1f), MeshKit.Uv.None);
			k.Rod(a, b, 0.0045f, 6);
			th.go = k.Make("Silk thread", transform, living, false);
			threads.Add(th);
			UpdateCrossing();
			return th;
		}

		void RemoveThread(Thread th)
		{
			threads.Remove(th);
			Destroy(th.go);
			UpdateCrossing();
		}

		/// Take up every nail and thread, and put the compass back.
		public void ClearConstruction()
		{
			foreach (var th in threads)
				Destroy(th.go);
			threads.Clear();
			foreach (var n in nails)
				Destroy(n.go);
			nails.Clear();
			PutCompassAway();
			UpdateCrossing();
		}

		/// Where two threads cross, if they do: the potion's point.
		public bool Crossing(out Vector2 at)
		{
			at = default;
			for (int i = 0; i < threads.Count; i++)
				for (int j = i + 1; j < threads.Count; j++)
					if (Intersect(threads[i].from.ing.Point, threads[i].to.map, threads[j].from.ing.Point, threads[j].to.map, out at))
						return true;
			return false;
		}

		static bool Intersect(Vector2 p, Vector2 p2, Vector2 q, Vector2 q2, out Vector2 at)
		{
			at = default;
			Vector2 r = p2 - p, s = q2 - q;
			float d = r.x * s.y - r.y * s.x;
			if (Mathf.Abs(d) < 1e-6f)
				return false;
			Vector2 qp = q - p;
			float t = (qp.x * s.y - qp.y * s.x) / d, u = (qp.x * r.y - qp.y * r.x) / d;
			if (t < -0.02f || t > 1.02f || u < -0.02f || u > 1.02f)
				return false;
			at = p + r * t;
			return true;
		}

		public Vector2Int? CrossedSquare { get; private set; }

		void UpdateCrossing()
		{
			if (highlight != null)
				Destroy(highlight);
			if (crossMark != null)
				Destroy(crossMark);
			CrossedSquare = null;
			if (!Crossing(out var at))
				return;
			var sq = AlchemyData.SquareOf(at);
			if (!AlchemyData.OnGrid(sq))
				return;
			CrossedSquare = sq;
			var c = AlchemyData.SquareCentre(sq);
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(1f, 0.9f, 0.55f, 1f), MeshKit.Uv.None);
			float h = Cell * 0.5f;
			Vector3 p0 = MapToLocal(c) + Vector3.up * 0.0012f;
			k.Box(p0 + new Vector3(0, 0, h - 0.0012f), new Vector3(Cell, 0.0016f, 0.0024f));
			k.Box(p0 + new Vector3(0, 0, -h + 0.0012f), new Vector3(Cell, 0.0016f, 0.0024f));
			k.Box(p0 + new Vector3(h - 0.0012f, 0, 0), new Vector3(0.0024f, 0.0016f, Cell));
			k.Box(p0 + new Vector3(-h + 0.0012f, 0, 0), new Vector3(0.0024f, 0.0016f, Cell));
			highlight = k.Make("Crossed square", transform, living, false);
			var m = new MeshKit(Matrix4x4.identity).Paint(new Color(1f, 0.95f, 0.8f, 1f), MeshKit.Uv.None);
			m.Cylinder(MapToLocal(at), 0.0035f, 0.003f, 14);
			crossMark = m.Make("Crossing", transform, living, false);
		}

		// ---------------------------------------------------------------- found potions

		/// Set an enamel inlay into a square whose potion has been found.
		public void MarkFound(Vector2Int sq, bool fresh = true)
		{
			if (!found.Add(sq))
				return;
			string key = Game.Sq(sq);
			if (!Game.S.found.Contains(key))
				Game.S.found.Add(key);
			if (fresh)
				Sfx.Play("chime", 0.5f);
			var col = AlchemyData.BranchColour(AlchemyData.RegionOf(sq));
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(col.r, col.g, col.b, 0.5f), MeshKit.Uv.None);
			Vector3 p = MapToLocal(AlchemyData.SquareCentre(sq));
			k.Box(p + Vector3.up * 0.0006f, new Vector3(Cell * 0.78f, 0.0012f, Cell * 0.78f));
			k.Make("Enamel " + AlchemyData.SquareName(sq), built, living, false);
		}

		readonly HashSet<Vector2Int> hinted = new HashSet<Vector2Int>(), missed = new HashSet<Vector2Int>();

		/// Scribe a ring round a square where lore or incense says a potion lies.
		public void MarkHint(Vector2Int sq)
		{
			if (!hinted.Add(sq))
				return;
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(0.55f, 0.16f, 0.1f, 0.5f), MeshKit.Uv.None);
			Vector3 p = MapToLocal(AlchemyData.SquareCentre(sq)) + Vector3.up * 0.0009f;
			float a = Cell * 0.46f, w = Cell * 0.09f;
			k.Box(p + new Vector3(0, 0, a), new Vector3(Cell, 0.0012f, w));
			k.Box(p - new Vector3(0, 0, a), new Vector3(Cell, 0.0012f, w));
			k.Box(p + new Vector3(a, 0, 0), new Vector3(w, 0.0012f, Cell));
			k.Box(p - new Vector3(a, 0, 0), new Vector3(w, 0.0012f, Cell));
			k.Make("Scribed " + AlchemyData.SquareName(sq), built, living, false);
		}

		/// A dot of ash where incense was burned and found nothing in its nine squares.
		public void MarkMiss(Vector2Int sq)
		{
			if (!missed.Add(sq))
				return;
			var k = new MeshKit(Matrix4x4.identity).Paint(new Color(0.2f, 0.17f, 0.15f, 0.5f), MeshKit.Uv.None);
			Vector3 p = MapToLocal(AlchemyData.SquareCentre(sq)) + Vector3.up * 0.0007f;
			k.Cylinder(p, Cell * 0.13f, 0.001f, 10);
			k.Make("Ash " + AlchemyData.SquareName(sq), built, living, false);
		}

		/// Incense smoke: pale puffs rise from the square it burns on. If something lies near they
		/// lean over and gather on it; if not they thin away.
		IEnumerator Smoke(Vector2Int from, Vector2Int? to)
		{
			var puffs = new List<Transform>();
			Vector3 a = MapToLocal(AlchemyData.SquareCentre(from)) + Vector3.up * 0.004f;
			Vector3 b = to.HasValue ? MapToLocal(AlchemyData.SquareCentre(to.Value)) + Vector3.up * 0.004f : a;
			for (int i = 0; i < 7; i++)
			{
				var k = new MeshKit(Matrix4x4.identity).Paint(new Color(0.95f, 0.93f, 0.88f, 1f), MeshKit.Uv.None);
				k.Sphere(Vector3.zero, 0.006f, 5, 8);
				var go = k.Make("Smoke", transform, living, false);
				go.transform.localPosition = a;
				puffs.Add(go.transform);
			}
			for (float t = 0; t < 1f; t += Time.deltaTime / 2.4f)
			{
				for (int i = 0; i < puffs.Count; i++)
				{
					float s = Mathf.Clamp01(t * 1.4f - i * 0.06f);
					float rise = Mathf.Sin(s * Mathf.PI) * (0.03f + 0.012f * i);
					Vector3 sway = new Vector3(Mathf.Sin(t * 9f + i * 1.7f), 0, Mathf.Cos(t * 7f + i * 2.3f)) * 0.006f * (1f - s);
					puffs[i].localPosition = Vector3.Lerp(a, b, s * s) + Vector3.up * rise + sway;
					puffs[i].localScale = Vector3.one * (to.HasValue ? Mathf.Lerp(1.6f, 0.9f, s) : Mathf.Lerp(1.6f, 0f, s));
				}
				yield return null;
			}
			foreach (var p in puffs)
				Destroy(p.gameObject);
		}

		readonly Dictionary<Vector2Int, GameObject> chalked = new Dictionary<Vector2Int, GameObject>();
		static readonly string[] ChalkName = { "", "a tick", "a query", "a cross" };

		/// The player's own chalk on a square: 0 none, 1 a tick, 2 a ring (a query), 3 a cross.
		/// The game never reads these marks; they are the player's notes to themselves.
		public void SetChalk(Vector2Int sq, int kind, bool record = true)
		{
			if (chalked.TryGetValue(sq, out var old))
			{
				Destroy(old);
				chalked.Remove(sq);
			}
			string key = Game.Sq(sq);
			if (record)
				Game.S.chalk.RemoveAll(k => k.StartsWith(key + ":"));
			if (kind <= 0 || kind > 3)
				return;
			if (record)
				Game.S.chalk.Add(key + ":" + kind);
			var k2 = new MeshKit(Matrix4x4.identity).Paint(new Color(0.96f, 0.95f, 0.9f, 0.5f), MeshKit.Uv.None);
			Vector3 p = MapToLocal(AlchemyData.SquareCentre(sq)) + Vector3.up * 0.0016f;
			float a = Cell * 0.3f, w = Cell * 0.1f, h = 0.0012f;
			if (kind == 1)
			{
				k2.Box(p + new Vector3(-a * 0.45f, 0, -a * 0.15f), new Vector3(a * 0.9f, h, w), Quaternion.Euler(0, 45f, 0));
				k2.Box(p + new Vector3(a * 0.3f, 0, a * 0.2f), new Vector3(a * 1.7f, h, w), Quaternion.Euler(0, -50f, 0));
			}
			else if (kind == 2)
			{
				for (int i = 0; i < 8; i++)
				{
					float t = i * Mathf.PI / 4f;
					k2.Box(p + new Vector3(Mathf.Cos(t), 0, Mathf.Sin(t)) * a * 0.8f, new Vector3(a * 0.7f, h, w), Quaternion.Euler(0, -t * Mathf.Rad2Deg + 90f, 0));
				}
			}
			else
			{
				k2.Box(p, new Vector3(a * 2.2f, h, w), Quaternion.Euler(0, 45f, 0));
				k2.Box(p, new Vector3(a * 2.2f, h, w), Quaternion.Euler(0, -45f, 0));
			}
			chalked[sq] = k2.Make("Chalk " + AlchemyData.SquareName(sq), built, living, false);
		}

		/// Chalk the next mark on a square: none, tick, query, cross, none. Returns what is there now.
		public string CycleChalk(Vector2Int sq)
		{
			string key = Game.Sq(sq) + ":";
			string have = Game.S.chalk.Find(k => k.StartsWith(key));
			int kind = have != null && int.TryParse(have.Substring(key.Length), out int n) ? (n + 1) % 4 : 1;
			SetChalk(sq, kind);
			return ChalkName[kind];
		}

		/// Burn a cone of incense on a square: the smoke gathers over a potion lying in that
		/// square or the eight around it. Returns the potion's square, or null.
		public Vector2Int? Incense(Vector2Int sq)
		{
			for (int dx = -1; dx <= 1; dx++)
				for (int dy = -1; dy <= 1; dy++)
				{
					var q = sq + new Vector2Int(dx, dy);
					if (AlchemyData.PotionAt(q) != null)
					{
						Night.Hint(q);
						StartCoroutine(Smoke(sq, q));
						return q;
					}
				}
			string key = Game.Sq(sq);
			if (!Game.S.misses.Contains(key))
				Game.S.misses.Add(key);
			MarkMiss(sq);
			StartCoroutine(Smoke(sq, null));
			return null;
		}
	}

	/// Marks what a click on the Table landed on.
	public class TablePart : MonoBehaviour
	{
		public enum Kind { Token, Nail, Compass, Thread, Clear }
		public Kind kind;
		AlchemyTable.Token tok;
		AlchemyTable.Nail nl;
		public AlchemyTable.Token token { get => tok; set { tok = value; kind = Kind.Token; } }
		public AlchemyTable.Nail nail { get => nl; set { nl = value; kind = Kind.Nail; } }
	}
}
