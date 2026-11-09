using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// Builds a caller's figure out in the snow: a cloaked shape with a head, a
	/// head-covering and something carried, from the "look" in the callers' files.
	/// It is all ink (the night's navy), except a lantern's flame.
	public static class CallerFigure
	{
		public static GameObject Build(Look look, Vector3 at, Material ink, Material flame)
		{
			look = look ?? new Look();
			var root = new GameObject("Caller");
			root.transform.position = at;
			var body = new GameObject("Body").transform;
			body.SetParent(root.transform, false);
			float stoop = Mathf.Clamp01(look.stoop * 2f);
			body.localRotation = Quaternion.Euler(-stoop * 16f, 0f, 0f);
			float k = Mathf.Clamp(look.height, 0.6f, 1.2f) * (1f - 0.1f * stoop);
			float g = Mathf.Clamp(look.girth, 0.7f, 1.5f);
			float sh = 1.36f * k;                    // the shoulders
			var w = root.transform.localToWorldMatrix;

			// the cloak, dark, falling in long folds
			var cloak = new MeshKit(w).Outside().Paint(MeshKit.Ink(0.2f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.up);
			cloak.Cylinder(new Vector3(0, -0.05f, 0), 0.31f * g, sh + 0.03f, 14, 0.16f * g);
			cloak.Sphere(new Vector3(0, sh, 0), 0.2f * g, 6, 12, new Vector3(1.2f, 0.55f, 0.85f));
			// arms, folded forward
			foreach (int sx in new[] { -1, 1 })
				cloak.Rod(new Vector3(sx * 0.2f * g, sh - 0.04f, 0), new Vector3(sx * 0.15f, sh * 0.66f, -0.17f), 0.085f, 6);
			cloak.Make("Cloak", body, ink);

			// the face and hands: the only pale things
			var skin = new MeshKit(w).Outside().Paint(MeshKit.Ink(0.86f, 0), MeshKit.Uv.Lines, Vector3.up);
			Vector3 head = new Vector3(0, sh + 0.17f * Mathf.Lerp(1f, k, 0.5f), -0.025f);
			skin.Sphere(head, 0.1f, 7, 12, new Vector3(0.92f, 1.08f, 0.95f));
			foreach (int sx in new[] { -1, 1 })
				skin.Sphere(new Vector3(sx * 0.15f, sh * 0.66f, -0.19f), 0.04f, 5, 8);
			skin.Make("Face", body, ink);

			var cover = new MeshKit(w).Outside().Paint(MeshKit.Ink(0.14f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.up);
			switch (look.head)
			{
				case "cap":
					cover.Cylinder(head + new Vector3(0, 0.055f, 0.005f), 0.1f, 0.05f, 12, 0.085f);
					break;
				case "hat":
					cover.Cylinder(head + new Vector3(0, 0.06f, 0f), 0.2f, 0.014f, 16);
					cover.Cylinder(head + new Vector3(0, 0.07f, 0f), 0.1f, 0.1f, 12, 0.08f);
					break;
				case "veil":
					cover.Paint(MeshKit.Ink(0.7f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.up);
					cover.Sphere(head + new Vector3(0, 0.02f, 0.035f), 0.125f, 7, 12);
					cover.Cylinder(new Vector3(0, sh - 0.16f, 0.05f), 0.22f * g, 0.3f, 12, 0.1f);
					break;
				case "bare":
					cover.Paint(MeshKit.Ink(0.3f, 0), MeshKit.Uv.Lines, Vector3.up);
					cover.Sphere(head + new Vector3(0, 0.03f, 0.03f), 0.102f, 7, 12);
					break;
				case "cowl":
					cover.Sphere(head + new Vector3(0, 0.025f, 0.045f), 0.135f, 7, 12, new Vector3(1f, 1.05f, 1f));
					cover.Cylinder(new Vector3(0, sh - 0.03f, 0f), 0.2f * g, 0.08f, 14, 0.15f * g);
					break;
				default:    // hood
					cover.Sphere(head + new Vector3(0, 0.03f, 0.045f), 0.135f, 7, 12, new Vector3(1f, 1.08f, 1f));
					cover.Cylinder(head + new Vector3(0, 0.1f, 0.07f), 0.06f, 0.07f, 8, 0.01f);
					break;
			}
			cover.Make("Head", body, ink);

			var thing = new MeshKit(w).Outside().Paint(MeshKit.Ink(0.12f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			Vector3 hand = new Vector3(0.15f, sh * 0.66f, -0.19f);
			switch (look.carries)
			{
				case "lantern":
				{
					Vector3 c = hand + new Vector3(0.05f, -0.2f, -0.03f);
					thing.Rod(hand, c + Vector3.up * 0.08f, 0.01f, 4);
					thing.Cylinder(c + Vector3.up * 0.06f, 0.05f, 0.02f, 8, 0.02f);
					thing.Cylinder(c - Vector3.up * 0.07f, 0.05f, 0.012f, 8);
					for (int i = 0; i < 4; i++)
					{
						float a = i * Mathf.PI * 0.5f + 0.78f;
						Vector3 o = new Vector3(Mathf.Cos(a), 0, Mathf.Sin(a)) * 0.045f;
						thing.Rod(c + o - Vector3.up * 0.06f, c + o + Vector3.up * 0.06f, 0.008f, 4);
					}
					var f = new MeshKit(Matrix4x4.identity);
					f.Paint(Color.white, MeshKit.Uv.None).Sphere(Vector3.zero, 0.03f, 5, 8, new Vector3(0.8f, 1.5f, 0.8f));
					var fl = f.Make("Lantern flame", body, flame, false);
					fl.transform.localPosition = c - Vector3.up * 0.02f;
					var lightGo = new GameObject("Lantern light");
					lightGo.transform.SetParent(body, false);
					lightGo.transform.localPosition = c + new Vector3(0.05f, 0.05f, -0.1f);
					var l = lightGo.AddComponent<Light>();
					l.type = LightType.Point;
					l.color = new Color(1f, 0.72f, 0.42f);
					l.intensity = 1.5f;
					l.range = 3.2f;
					l.shadows = LightShadows.None;
					lightGo.AddComponent<Flicker>().amount = 0.12f;
					break;
				}
				case "staff":
					thing.Paint(MeshKit.Ink(0.25f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.up);
					thing.Rod(new Vector3(0.22f, -0.05f, -0.2f), new Vector3(0.17f, sh + 0.3f, -0.2f), 0.035f, 6);
					break;
				case "basket":
					thing.Paint(MeshKit.Ink(0.5f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.right);
					thing.Cylinder(new Vector3(0f, sh * 0.5f, -0.25f), 0.12f, 0.11f, 12, 0.15f);
					thing.Rod(new Vector3(-0.14f, sh * 0.61f, -0.25f), new Vector3(0, sh * 0.72f, -0.25f), 0.014f, 4);
					thing.Rod(new Vector3(0.14f, sh * 0.61f, -0.25f), new Vector3(0, sh * 0.72f, -0.25f), 0.014f, 4);
					break;
				case "bundle":
					thing.Paint(MeshKit.Ink(0.62f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.right);
					thing.Sphere(new Vector3(0f, sh * 0.66f, -0.23f), 0.13f, 6, 10, new Vector3(1.25f, 0.8f, 0.8f));
					break;
			}
			thing.Make("Carried", body, ink);
			return root;
		}
	}
}
