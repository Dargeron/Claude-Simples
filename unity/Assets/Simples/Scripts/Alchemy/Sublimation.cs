using UnityEngine;

namespace Simples.Alchemy
{
	/// Hot below, cold above: the bellows heat the aludel's foot, a wet cloth cools
	/// its lid. Both drift; keep both in their bands.
	public class Sublimation : HearthStation
	{
		MeshFilter foot, lid;
		Transform cloth, bellows, leather;
		readonly System.Collections.Generic.List<Transform> flowers = new System.Collections.Generic.List<Transform>();
		bool pumping;
		float hot = 0.4f, cold = 0.5f, work;
		protected override bool WantsRightButton => phase == Phase.Playing;

		protected override string HowTo => "Two hands: hold the left button (A, or the left half of the screen) to pump the bellows, the right (L, or the right half) to lay the wet cloth on the lid. Keep the foot glowing orange and the lid white with cold: white flowers grow on the lid.";
		protected override Vector3 Mouth => new Vector3(0f, 0.42f, 0f);

		// for the input probe, which plays by reading the gauges as a player would
		public float Hot => hot;
		public float Cold => cold;
		public float HotMid => (HotLo + HotHi) * 0.5f;
		public float ColdMid => (ColdLo + ColdHi) * 0.5f;

		float HotLo => Mathf.Lerp(0.5f, 0.58f, Hardness);
		float HotHi => Mathf.Lerp(0.85f, 0.76f, Hardness);
		float ColdLo => Mathf.Lerp(0.1f, 0.16f, Hardness);
		float ColdHi => Mathf.Lerp(0.45f, 0.36f, Hardness);

		protected override void Build()
		{
			var w = transform.localToWorldMatrix;
			bool modelled = Model("Sublimation") != null;
			if (!modelled)
			{
				var br = new MeshKit(w).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
				br.Cylinder(Vector3.zero, 0.12f, 0.06f, 18, 0.15f);
				br.Make("Brazier", transform, ink);
			}
			var f = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.5f, 0.15f, 0.08f)), MeshKit.Uv.None);
			f.Cylinder(new Vector3(0, 0.06f, 0), 0.08f, 0.08f, 16, 0.07f);
			foot = f.Make("Foot", transform, living).GetComponent<MeshFilter>();
			if (!modelled)
			{
				var g = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.82f, 0.88f, 0.86f)), MeshKit.Uv.None);
				g.Cylinder(new Vector3(0, 0.14f, 0), 0.07f, 0.12f, 16, 0.06f);
				g.Cylinder(new Vector3(0, 0.26f, 0), 0.06f, 0.1f, 16, 0.05f);
				g.Make("Aludel", transform, living);
			}
			var l = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.6f, 0.65f, 0.7f)), MeshKit.Uv.None);
			l.Cylinder(new Vector3(0, 0.36f, 0), 0.07f, 0.025f, 16);
			lid = l.Make("Lid", transform, living).GetComponent<MeshFilter>();
			var c = new MeshKit(w).Paint(MeshKit.Ink(0.85f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.right);
			c.Box(Vector3.zero, new Vector3(0.14f, 0.02f, 0.1f));
			cloth = c.Make("Wet cloth", transform, ink).transform;
			if (ApparatusKit.Has("SubBellows"))
			{
				// the modelled hand bellows: the top board turns on its hinge, the leather follows
				Model("SubBellows");
				bellows = ApparatusKit.Hinged("SubBellowsTop", transform, "Hinge");
				leather = ApparatusKit.Hinged("SubBellowsLeather", transform, "Hinge");
			}
			else
			{
				var b = new MeshKit(w).Paint(MeshKit.Ink(0.35f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.forward);
				b.Box(Vector3.zero, new Vector3(0.12f, 0.05f, 0.24f));
				bellows = b.Make("Bellows", transform, ink).transform;
				bellows.localPosition = new Vector3(-0.22f, 0.05f, 0);
			}
			// the white flowers that bloom on the cold lid, one by one as the work goes on
			for (int i = 0; i < 14; i++)
			{
				var fk = new MeshKit(Matrix4x4.identity).Paint(new Color(0.97f, 0.97f, 0.94f, 1f), MeshKit.Uv.None);
				float a = i * 2.4f, d = 0.025f + (i % 3) * 0.018f;
				Vector3 at = new Vector3(Mathf.Cos(a) * d, 0.385f, Mathf.Sin(a) * d);
				for (int p = 0; p < 4; p++)
					fk.Box(at + Quaternion.Euler(0, p * 45f, 0) * new Vector3(0.006f, 0.004f, 0f), new Vector3(0.014f, 0.004f, 0.004f), Quaternion.Euler(0, p * 45f, 25f));
				var ft = fk.Make("Flower", transform, living, false).transform;
				ft.gameObject.SetActive(false);
				flowers.Add(ft);
			}
		}

		protected override void Begin()
		{
			hot = 0.35f;
			cold = 0.5f;
			work = 0f;
			foreach (var f in flowers)
				f.gameObject.SetActive(false);
		}

		protected override (bool, string)? Tick(MiniInput input)
		{
			float gust = 0.06f * Mathf.Sin(playTime * 1.7f) + 0.04f * Mathf.Sin(playTime * 4.1f);
			hot += (input.left ? 0.38f : -0.2f + gust) * Time.deltaTime;
			cold += ((input.right ? -0.45f : 0.1f) + 0.18f * hot) * Time.deltaTime;
			hot = Mathf.Clamp01(hot);
			cold = Mathf.Clamp01(cold);
			if (leather != null)
			{
				// open 3 to 14 degrees while pumped (the rest is 10)
				float deg = input.left ? -7f + 11f * Mathf.Abs(Mathf.Sin(Time.time * 9f)) : 0f;
				bellows.localRotation = Quaternion.AngleAxis(deg, new Vector3(0.5026f, 0f, -0.8645f));
				leather.localScale = new Vector3(1f, Mathf.Tan((10f + deg) * Mathf.Deg2Rad) / Mathf.Tan(10f * Mathf.Deg2Rad), 1f);
			}
			else
				bellows.localScale = new Vector3(1f, input.left ? 0.5f + 0.5f * Mathf.Abs(Mathf.Sin(Time.time * 9f)) : 1f, 1f);
			cloth.localPosition = input.right ? new Vector3(0, 0.39f, 0) : new Vector3(0.18f, 0.02f, -0.12f);
			Recolour(foot, Glow(Color.Lerp(new Color(0.35f, 0.08f, 0.05f), new Color(1f, 0.62f, 0.2f), hot)));
			Recolour(lid, cold < ColdHi ? Glow(Color.Lerp(new Color(0.95f, 0.97f, 1f), new Color(0.7f, 0.75f, 0.8f), cold / ColdHi)) : Tint(new Color(0.6f, 0.6f, 0.62f)));
			bool both = hot >= HotLo && hot <= HotHi && cold >= ColdLo && cold <= ColdHi;
			if (both) work += Time.deltaTime / 7f;
			int bloom = Mathf.FloorToInt(Mathf.Clamp01(work) * flowers.Count);
			for (int i = 0; i < flowers.Count; i++)
				flowers[i].gameObject.SetActive(i < bloom);
			if (input.left != pumping)
			{
				pumping = input.left;
				Sfx.At(pumping ? "bellows_out" : "bellows_in", bellows.position, 0.6f);
			}
			if (hot > HotHi && Random.value < Time.deltaTime * 6f)
				Fx.Sparks(transform.TransformPoint(new Vector3(0, 0.07f, 0)), 2, 0.5f);
			if (work >= 1f)
				return (true, "White flowers bloom on the cold lid: well sublimed.");
			if (playTime > 15f)
				return (false, hot < HotLo ? "Too cold below: nothing rose." : cold > ColdHi ? "The lid ran warm: the flowers fell back." : "Never both at once.");
			return null;
		}

		protected override MiniInput BotInput()
		{
			bool l = hot < (HotLo + HotHi) * 0.5f;
			bool r = cold > (ColdLo + ColdHi) * 0.5f;
			return new MiniInput { left = l, right = r, held = l };
		}
	}
}
