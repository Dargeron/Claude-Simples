using UnityEngine;

namespace Simples.Alchemy
{
	/// The simmer: drag the trammel to lift the pot from the fire or lower it, and
	/// keep the bubbles at fish-eyes while the fire flares and fades.
	public class Decoction : HearthStation
	{
		Transform pot, hook;
		Brew water;
		float lift = 0.5f, heat, work, over;
		float grabY, grabLift;

		protected override string HowTo => "Drag up to lift the pot, down to lower it (or W and S). Keep the bubbles at fish-eyes: not still, not rolling.";

		float BandLo => Mathf.Lerp(0.36f, 0.48f, Hardness);
		float BandHi => Mathf.Lerp(0.72f, 0.62f, Hardness);

		protected override void Build()
		{
			var w = transform.localToWorldMatrix;
			var bar = new MeshKit(w).Paint(MeshKit.Ink(0.08f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			bar.Rod(new Vector3(-0.42f, -0.55f, 0.1f), new Vector3(-0.42f, 0.95f, 0.1f), 0.03f);
			bar.Rod(new Vector3(-0.42f, 0.95f, 0.1f), new Vector3(0.02f, 0.95f, 0f), 0.025f);
			for (int i = 0; i < 9; i++)
				bar.Box(new Vector3(-0.42f, 0.35f + i * 0.06f, 0.115f), new Vector3(0.05f, 0.012f, 0.012f));
			bar.Make("Trammel", transform, ink);
			pot = new GameObject("Pot").transform;
			pot.SetParent(transform, false);
			var k = new MeshKit(transform.localToWorldMatrix).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			k.Cylinder(new Vector3(0, -0.14f, 0), 0.12f, 0.14f, 20, 0.13f, false);
			k.Cylinder(new Vector3(0, -0.14f, 0), 0.12f, 0.004f, 20);
			k.Make("Pot body", pot, ink);
			// the pot-hook from the trammel's arm, as long as the pot hangs low
			var h = new MeshKit(Matrix4x4.identity).Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.None);
			h.Rod(Vector3.zero, Vector3.up, 0.008f, 4);
			hook = h.Make("Pot-hook", transform, ink).transform;
			var wgo = new GameObject("Water");
			wgo.transform.SetParent(pot, false);
			wgo.transform.localPosition = new Vector3(0, -0.02f, 0);
			water = wgo.AddComponent<Brew>();
			water.living = living;
			water.radius = 0.115f;
			water.colour = new Color(0.55f, 0.62f, 0.35f);
			Place();
		}

		/// Lowered all the way, the pot sits in the coals; lifted, it hangs a hand above them.
		void Place()
		{
			float y = -0.05f + lift * 0.3f;
			pot.localPosition = new Vector3(0, y, 0);
			hook.localPosition = new Vector3(0, y + 0.01f, 0);
			hook.localScale = new Vector3(1f, 0.95f - y - 0.01f, 1f);
		}

		protected override void Begin()
		{
			lift = 0.5f;
			heat = 0.4f;
			work = over = 0f;
			grabY = -1f;
			Place();
		}

		float Fire(float t) => 0.95f + 0.28f * Mathf.Sin(t * 0.9f) + 0.15f * Mathf.Sin(t * 2.3f + 1.3f) + 0.08f * Mathf.Sin(t * 5.7f);

		protected override (bool, string)? Tick(MiniInput input)
		{
			if (input.press) { grabY = input.pos.y; grabLift = lift; }
			if (input.held && grabY >= 0f && !bot)
				lift = Mathf.Clamp01(grabLift + (input.pos.y - grabY) / (Screen.height * 0.5f));
			if (bot) lift = input.pos.x;
			var kb = UnityEngine.InputSystem.Keyboard.current;
			if (kb != null)
			{
				if (kb.wKey.isPressed) lift = Mathf.Clamp01(lift + Time.deltaTime * 0.8f);
				if (kb.sKey.isPressed) lift = Mathf.Clamp01(lift - Time.deltaTime * 0.8f);
			}
			Place();
			float target = Fire(playTime) * (1f - 0.8f * lift);
			heat = Mathf.MoveTowards(heat, target, Time.deltaTime * 0.45f);
			water.heat = Mathf.Clamp01(heat);
			bool inBand = heat >= BandLo && heat <= BandHi;
			if (inBand) work += Time.deltaTime / 7f;
			if (heat > 0.85f)
			{
				over += Time.deltaTime;
				if (over > 1f && level == Level.Hard)
					return (false, "It boiled over.");
				if (over > 1f) work = Mathf.Max(0f, work - Time.deltaTime * 0.2f);
			}
			else
				over = 0f;
			if (work >= 1f)
				return (true, "A good long simmer: the decoction is strong and clear.");
			if (playTime > 15f)
				return (false, "It never settled to a simmer.");
			return null;
		}

		protected override void PlayGUI()
		{
			float u = Screen.height / 30f;
			Progress(new Rect(Screen.width * 0.5f - u * 6, u * 3, u * 12, u * 0.9f), work, "the simmer");
			Gauge(new Rect(Screen.width - u * 3.2f, u * 4f, u * 1.3f, Screen.height * 0.5f), heat, BandLo, BandHi, heat > 0.85f ? "rolling!" : heat < BandLo ? "still" : "fish-eyes", new Color(0.21f, 0.15f, 0.11f));
		}

		protected override MiniInput BotInput()
		{
			float mid = (BandLo + BandHi) * 0.5f;
			float f = Fire(playTime + 0.6f);
			float want = Mathf.Clamp01((1f - mid / Mathf.Max(f, 0.01f)) / 0.8f);
			return new MiniInput { pos = new Vector2(want, 0) };
		}
	}
}
