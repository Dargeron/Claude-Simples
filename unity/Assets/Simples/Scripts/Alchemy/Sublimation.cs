using UnityEngine;

namespace Simples.Alchemy
{
	/// Hot below, cold above: the bellows heat the aludel's foot, a wet cloth cools
	/// its lid. Both drift; keep both in their bands.
	public class Sublimation : HearthStation
	{
		MeshFilter foot, lid;
		Transform cloth, bellows;
		float hot = 0.4f, cold = 0.5f, work;
		protected override bool WantsRightButton => phase == Phase.Playing;

		protected override string HowTo => "Two hands: hold the left button (A, or the left half of the screen) to pump the bellows, the right (L, or the right half) to cool the lid.";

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
			var br = new MeshKit(w).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			br.Cylinder(Vector3.zero, 0.12f, 0.06f, 18, 0.15f);
			br.Make("Brazier", transform, ink);
			var f = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.5f, 0.15f, 0.08f)), MeshKit.Uv.None);
			f.Cylinder(new Vector3(0, 0.06f, 0), 0.08f, 0.08f, 16, 0.07f);
			foot = f.Make("Foot", transform, living).GetComponent<MeshFilter>();
			var g = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.82f, 0.88f, 0.86f)), MeshKit.Uv.None);
			g.Cylinder(new Vector3(0, 0.14f, 0), 0.07f, 0.12f, 16, 0.06f);
			g.Cylinder(new Vector3(0, 0.26f, 0), 0.06f, 0.1f, 16, 0.05f);
			g.Make("Aludel", transform, living);
			var l = new MeshKit(Matrix4x4.identity).Paint(Tint(new Color(0.6f, 0.65f, 0.7f)), MeshKit.Uv.None);
			l.Cylinder(new Vector3(0, 0.36f, 0), 0.07f, 0.025f, 16);
			lid = l.Make("Lid", transform, living).GetComponent<MeshFilter>();
			var c = new MeshKit(w).Paint(MeshKit.Ink(0.85f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.right);
			c.Box(Vector3.zero, new Vector3(0.14f, 0.02f, 0.1f));
			cloth = c.Make("Wet cloth", transform, ink).transform;
			var b = new MeshKit(w).Paint(MeshKit.Ink(0.35f, MeshKit.Cloth), MeshKit.Uv.Lines, Vector3.forward);
			b.Box(Vector3.zero, new Vector3(0.12f, 0.05f, 0.24f));
			bellows = b.Make("Bellows", transform, ink).transform;
			bellows.localPosition = new Vector3(-0.22f, 0.05f, 0);
		}

		protected override void Begin()
		{
			hot = 0.35f;
			cold = 0.5f;
			work = 0f;
		}

		protected override (bool, string)? Tick(MiniInput input)
		{
			float gust = 0.06f * Mathf.Sin(playTime * 1.7f) + 0.04f * Mathf.Sin(playTime * 4.1f);
			hot += (input.left ? 0.38f : -0.2f + gust) * Time.deltaTime;
			cold += ((input.right ? -0.45f : 0.1f) + 0.18f * hot) * Time.deltaTime;
			hot = Mathf.Clamp01(hot);
			cold = Mathf.Clamp01(cold);
			bellows.localScale = new Vector3(1f, input.left ? 0.5f + 0.5f * Mathf.Abs(Mathf.Sin(Time.time * 9f)) : 1f, 1f);
			cloth.localPosition = input.right ? new Vector3(0, 0.39f, 0) : new Vector3(0.18f, 0.02f, -0.12f);
			Recolour(foot, Glow(Color.Lerp(new Color(0.35f, 0.08f, 0.05f), new Color(1f, 0.62f, 0.2f), hot)));
			Recolour(lid, cold < ColdHi ? Glow(Color.Lerp(new Color(0.95f, 0.97f, 1f), new Color(0.7f, 0.75f, 0.8f), cold / ColdHi)) : Tint(new Color(0.6f, 0.6f, 0.62f)));
			bool both = hot >= HotLo && hot <= HotHi && cold >= ColdLo && cold <= ColdHi;
			if (both) work += Time.deltaTime / 7f;
			if (work >= 1f)
				return (true, "White flowers bloom on the cold lid: well sublimed.");
			if (playTime > 15f)
				return (false, hot < HotLo ? "Too cold below: nothing rose." : cold > ColdHi ? "The lid ran warm: the flowers fell back." : "Never both at once.");
			return null;
		}

		protected override void PlayGUI()
		{
			float u = Screen.height / 30f;
			Progress(new Rect(Screen.width * 0.5f - u * 6, u * 3, u * 12, u * 0.9f), work, "the flowers");
			Gauge(new Rect(u * 1.5f, u * 4f, u * 1.3f, Screen.height * 0.5f), hot, HotLo, HotHi, "heat below", new Color(0.7f, 0.25f, 0.1f));
			Gauge(new Rect(Screen.width - u * 3.2f, u * 4f, u * 1.3f, Screen.height * 0.5f), 1f - cold, 1f - ColdHi, 1f - ColdLo, "cold above", new Color(0.25f, 0.4f, 0.7f));
		}

		protected override MiniInput BotInput()
		{
			bool l = hot < (HotLo + HotHi) * 0.5f;
			bool r = cold > (ColdLo + ColdHi) * 0.5f;
			return new MiniInput { left = l, right = r, held = l };
		}
	}
}
