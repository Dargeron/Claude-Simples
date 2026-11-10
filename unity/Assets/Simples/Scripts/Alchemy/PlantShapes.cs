using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The plants' shapes. If Resources/Models/Plants (the Blender plants, tools/blender/unity/plants.py)
	/// holds the plant, its meshes are used: <Plant>__<Stage>__Leaves, __Flowers, __Root, __Part_0..4
	/// (stage 1 seed leaves, 2 young, 3 grown and bearing). Otherwise a simple shape is built here.
	/// look: 1 a sprout (the young plant), 3 grown.
	public static class PlantShapes
	{
		public struct Made { public MeshFilter leaves; public List<GameObject> parts; }

		static GameObject library;
		static bool libraryTried;

		static readonly Dictionary<string, Color> PartColour = new Dictionary<string, Color>
		{
			{ "Mandrake", new Color(0.78f, 0.66f, 0.48f, 0.5f) }, { "Wolfsbane", new Color(0.42f, 0.32f, 0.5f, 0.5f) },
			{ "Belladonna", new Color(0.24f, 0.1f, 0.28f, 0.5f) }, { "Vervain", new Color(0.72f, 0.6f, 0.86f, 0.5f) },
			{ "Yarrow", new Color(0.94f, 0.92f, 0.84f, 0.5f) }, { "Fern", new Color(0.86f, 0.7f, 0.28f, 0.5f) },
			{ "Henbane", new Color(0.62f, 0.56f, 0.34f, 0.5f) }, { "Mugwort", new Color(0.66f, 0.7f, 0.62f, 0.5f) },
			{ "Rue", new Color(0.42f, 0.56f, 0.5f, 0.5f) }, { "Hellebore", new Color(0.22f, 0.18f, 0.16f, 0.5f) },
		};

		/// Tint a mesh by its mood, keeping its own colours (a leaf's upper side, its underside, the stem).
		public static void Tint(MeshFilter mf, Color factor)
		{
			if (mf == null)
				return;
			var m = mf.mesh;
			if (!original.TryGetValue(m, out var orig))
			{
				orig = m.colors;
				original[m] = orig;
			}
			buffer.Clear();
			for (int i = 0; i < orig.Length; i++)
			{
				var c = orig[i];
				buffer.Add(new Color(Mathf.Clamp01(c.r * factor.r), Mathf.Clamp01(c.g * factor.g), Mathf.Clamp01(c.b * factor.b), c.a));
			}
			if (buffer.Count == m.vertexCount)
				m.SetColors(buffer);
		}
		static readonly Dictionary<Mesh, Color[]> original = new Dictionary<Mesh, Color[]>();

		/// Paint every vertex of a mesh one colour (no new array each time).
		public static void Paint(MeshFilter mf, Color c)
		{
			if (mf == null)
				return;
			var m = mf.mesh;
			buffer.Clear();
			for (int i = 0, n = m.vertexCount; i < n; i++)
				buffer.Add(c);
			m.SetColors(buffer);
		}
		static readonly List<Color> buffer = new List<Color>();

		public static Made Make(string plant, int look, Transform parent, Material living)
		{
			var made = new Made { parts = new List<GameObject>() };
			if (FromLibrary(plant, look, parent, living, ref made))
				return made;
			var r = new System.Random(plant.GetHashCode() + look);
			float F() => (float)r.NextDouble();
			float size = look == 1 ? 0.25f : look == 2 ? 0.62f : 1f;
			var green = new MeshKit(Matrix4x4.identity).Paint(Pot.LeafGreen, MeshKit.Uv.None);
			int stems = look == 1 ? 2 : plant == "Fern" ? 7 : 5;
			var tips = new List<Vector3>();
			for (int s = 0; s < stems; s++)
			{
				float a = s * Mathf.PI * 2 / stems + F() * 0.6f;
				float h = (0.2f + F() * 0.14f) * size;
				Vector3 b = Vector3.zero;
				Vector3 t = b + new Vector3(Mathf.Cos(a) * 0.08f * size, h, Mathf.Sin(a) * 0.08f * size);
				tips.Add(t);
				green.Rod(b, t, 0.006f, 4);
				for (int k = 1; k <= 3; k++)
				{
					Vector3 p = Vector3.Lerp(b, t, k / 4f);
					Vector3 d = new Vector3(Mathf.Cos(a + k), 0.3f, Mathf.Sin(a + k)).normalized;
					float len = (plant == "Fern" ? 0.09f : 0.06f) * Mathf.Max(0.5f, size);
					green.Box(p + d * len * 0.5f, new Vector3(len, 0.004f, len * 0.35f), Quaternion.LookRotation(Vector3.Cross(d, Vector3.up), Vector3.up) * Quaternion.Euler(0, 90, 15));
				}
			}
			var lg = green.Make("Leaves", parent, living);
			made.leaves = lg.GetComponent<MeshFilter>();
			if (look < 2)
				return made;
			// the parts, one object each, so the plant shows how many cuttings it will give
			Color pc = PartColour.TryGetValue(plant, out var c) ? c : new Color(0.7f, 0.5f, 0.5f, 0.5f);
			bool root = plant == "Mandrake" || plant == "Wolfsbane" || plant == "Hellebore";
			for (int i = 0; i < Rules.VigourMax; i++)
			{
				var k = new MeshKit(Matrix4x4.identity).Paint(pc, MeshKit.Uv.None);
				float a = i * 2.39f + 0.3f;
				if (root)
				{
					// roots heave out of the soil round the stem
					Vector3 at = new Vector3(Mathf.Cos(a) * 0.055f, 0.012f, Mathf.Sin(a) * 0.055f);
					k.Sphere(at, 0.02f * size + 0.006f, 5, 8, new Vector3(1.4f, 0.8f, 1f));
					k.Rod(at, at + new Vector3(Mathf.Cos(a) * 0.03f, -0.01f, Mathf.Sin(a) * 0.03f), 0.007f, 4);
				}
				else
				{
					Vector3 tip = tips[i % tips.Count];
					Vector3 at = tip + new Vector3(Mathf.Cos(a) * 0.02f, 0.012f, Mathf.Sin(a) * 0.02f);
					if (plant == "Yarrow")
						k.Cylinder(at, 0.032f * size, 0.01f, 12, 0.026f * size);
					else if (plant == "Vervain")
						for (int j = 0; j < 4; j++) k.Sphere(at + new Vector3(0, j * 0.016f, 0), 0.008f, 4, 6);
					else
						k.Sphere(at, 0.017f * size + 0.004f, 5, 8);
				}
				var g = k.Make("Part_" + i, parent, living);
				made.parts.Add(g);
			}
			return made;
		}

		static bool FromLibrary(string plant, int look, Transform parent, Material living, ref Made made)
		{
			if (!libraryTried)
			{
				libraryTried = true;
				library = Resources.Load<GameObject>("Models/Plants");
			}
			if (library == null)
				return false;
			string prefix = plant + "__" + (look <= 1 ? 2 : 3) + "__";
			bool any = false;
			var partList = new SortedDictionary<string, GameObject>();
			foreach (var mf in library.GetComponentsInChildren<MeshFilter>(true))
			{
				string n = mf.gameObject.name;
				if (!n.StartsWith(prefix))
					continue;
				any = true;
				var go = new GameObject(n.Substring(prefix.Length));
				go.transform.SetParent(parent, false);
				go.AddComponent<MeshFilter>().sharedMesh = mf.sharedMesh;
				var mr = go.AddComponent<MeshRenderer>();
				mr.sharedMaterial = living;
				mr.shadowCastingMode = UnityEngine.Rendering.ShadowCastingMode.On;
				string what = go.name;
				if (what.StartsWith("Part_"))
					partList[what] = go;
				else if (made.leaves == null && what.StartsWith("Leaves"))
					made.leaves = go.GetComponent<MeshFilter>();
			}
			made.parts.AddRange(partList.Values);
			return any;
		}
	}
}
