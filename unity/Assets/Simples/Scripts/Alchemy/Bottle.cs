using UnityEngine;

namespace Simples.Alchemy
{
	/// A finished potion on the dresser: a glass bottle of its branch's colour, a
	/// cork and a paper label. Look at it to read the label. An unknown potion's
	/// label says "?": what it really is shows only when somebody drinks it.
	public class Bottle : MonoBehaviour
	{
		public string label;
		public Color tint;
		public Material ink, living;
		bool looking;

		void Start()
		{
			useGUILayout = false;
			if (Modelled())
				return;
			var g = new MeshKit(Matrix4x4.identity).Paint(new Color(tint.r, tint.g, tint.b, 0.5f), MeshKit.Uv.None);
			g.Sphere(new Vector3(0, 0.055f, 0), 0.045f, 8, 14, new Vector3(1f, 1.15f, 1f));
			g.Cylinder(new Vector3(0, 0.1f, 0), 0.016f, 0.045f, 12);
			g.Make("Glass", transform, living);
			var w = transform.localToWorldMatrix;
			var cork = new MeshKit(w).Paint(MeshKit.Ink(0.55f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
			cork.Cylinder(new Vector3(0, 0.14f, 0), 0.018f, 0.025f, 10, 0.021f);
			cork.Make("Cork", transform, ink);
			var paper = new MeshKit(w).Paint(MeshKit.Ink(0.95f, 14), MeshKit.Uv.Lines, Vector3.right);
			paper.Box(new Vector3(0, 0.06f, 0.044f), new Vector3(0.05f, 0.035f, 0.004f));
			paper.Make("Label", transform, ink);
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.08f, 0);
			c.size = new Vector3(0.1f, 0.17f, 0.1f);
		}

		/// One of the eight modelled bottles (tools/blender/unity/bottles.py): each potion always in the same
		/// shape, chosen from its name; an unknown one in the stoneware jar, which hides its colour.
		bool Modelled()
		{
			int shape = 6;
			if (label != "?")
			{
				int h = 0;
				foreach (char ch in label)
					h = (h * 31 + ch) & 0x7fffffff;
				int[] glass = { 0, 1, 2, 3, 4, 5, 7 };
				shape = glass[h % glass.Length];
			}
			var root = ApparatusKit.Attach("Bottle" + shape, transform, null, true, "Bottles");
			if (root == null)
				return false;
			foreach (var mf in root.GetComponentsInChildren<MeshFilter>())
				if (mf.name.EndsWith("__Contents"))
					PlantShapes.Paint(mf, new Color(tint.r, tint.g, tint.b, 0.78f));
			// the collider fits the bottle, whatever its shape
			var b = new Bounds(Vector3.zero, Vector3.zero);
			foreach (var r in root.GetComponentsInChildren<Renderer>())
			{
				var wb = r.bounds;
				b.Encapsulate(transform.InverseTransformPoint(wb.min));
				b.Encapsulate(transform.InverseTransformPoint(wb.max));
			}
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = b.center;
			c.size = b.size + Vector3.one * 0.01f;
			return true;
		}

		void Update()
		{
			looking = false;
			var cam = Workplace.Cam;
			if (cam == null || Workplace.Busy)
				return;
			looking = Look.At(this, 2.4f);
		}

		void OnGUI()
		{
			if (looking)
				Ui.Prompt(label == "?" ? "A bottle. Its label says only \"?\"" : "A bottle of " + label);
		}
	}
}
