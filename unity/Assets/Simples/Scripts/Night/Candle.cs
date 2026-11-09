using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// The night candle on its bracket by the door: the game's clock. It is marked
	/// in notches and burns one for every try at a station and every brew
	/// (Game.Burn). Use it to watch a notch burn away, or to snuff it and sleep:
	/// that ends the night, and dawn brings the notes.
	/// It stands at its marker with +z pointing into the room.
	public class Candle : Workplace
	{
		public Material ink, flame;
		const float Notch = 0.018f, Stub = 0.03f;
		GameObject wax, fire;
		Light glow;
		int shown = -1;
		bool asking;

		protected override Vector3 ViewEye => transform.TransformPoint(new Vector3(0.25f, 0.28f, 0.8f));
		protected override Vector3 ViewAt => transform.TransformPoint(new Vector3(0f, 0.14f, 0f));
		protected override float ViewFov => 46f;
		protected override string Verb => "look at";

		void Start()
		{
			title = "the night candle";
			reach = 2.4f;
			var w = transform.localToWorldMatrix;
			var k = new MeshKit(w).Paint(MeshKit.Ink(0.25f, MeshKit.Wood), MeshKit.Uv.Lines, Vector3.right);
			k.Box(new Vector3(0, -0.015f, 0), new Vector3(0.22f, 0.03f, 0.16f));
			k.Box(new Vector3(0, -0.1f, -0.06f), new Vector3(0.05f, 0.16f, 0.03f));
			k.Paint(MeshKit.Ink(0.1f, MeshKit.Iron), MeshKit.Uv.Lines, Vector3.up);
			k.Cylinder(Vector3.zero, 0.05f, 0.012f, 14);
			k.Make("Bracket", transform, ink);
			var c = gameObject.AddComponent<BoxCollider>();
			c.center = new Vector3(0, 0.12f, 0);
			c.size = new Vector3(0.24f, 0.44f, 0.2f);
			var lg = new GameObject("Candle light");
			lg.transform.SetParent(transform, false);
			glow = lg.AddComponent<Light>();
			glow.type = LightType.Point;
			glow.color = new Color(1f, 0.72f, 0.42f);
			glow.intensity = 1.1f;
			glow.range = 2.6f;
			glow.shadows = LightShadows.None;
			lg.AddComponent<Flicker>().amount = 0.15f;
			Show();
		}

		/// The wax as tall as the notches left, a dark ring at each notch, the flame on top.
		void Show()
		{
			shown = Game.candle;
			if (wax != null) Destroy(wax);
			if (fire != null) Destroy(fire);
			float h = Stub + shown * Notch;
			var w = transform.localToWorldMatrix;
			var k = new MeshKit(w).Paint(MeshKit.Ink(0.93f, 0), MeshKit.Uv.Lines, Vector3.up);
			k.Cylinder(new Vector3(0, 0.012f, 0), 0.02f, h, 12);
			k.Paint(MeshKit.Ink(0.15f, 0), MeshKit.Uv.Lines, Vector3.up);
			for (int i = 1; i <= shown; i++)
				k.Cylinder(new Vector3(0, 0.012f + Stub + (i - 1) * Notch, 0), 0.0208f, 0.0025f, 12);
			k.Cylinder(new Vector3(0, 0.012f + h, 0), 0.002f, 0.012f, 4);
			wax = k.Make("Wax", transform, ink);
			bool lit = shown > 0;
			if (lit)
			{
				var f = new MeshKit(Matrix4x4.identity).Paint(Color.white, MeshKit.Uv.None);
				f.Sphere(Vector3.zero, 0.014f, 5, 8, new Vector3(0.8f, 2.2f, 0.8f));
				fire = f.Make("Flame", transform, flame, false);
				fire.transform.localPosition = new Vector3(0, 0.012f + h + 0.035f, 0);
			}
			glow.enabled = lit;
			glow.transform.localPosition = new Vector3(0, 0.012f + h + 0.06f, 0.03f);
		}

		protected override void Update()
		{
			base.Update();
			if (shown != Game.candle)
				Show();
		}

		protected override void OnEnter() { asking = false; }

		/// For the tests: what the "snuff it" button does.
		public void Snuff()
		{
			if (Active)
				Exit();
			Sfx.Play("hiss", 0.5f);
			Night.Instance.Sleep();
		}

		protected override void ActiveGUI()
		{
			float u = Ui.U;
			var r = new Rect(u, Screen.height - u * 11.5f, u * 21f, u * 9f);
			Panel(r);
			var night = Night.Instance;
			int waiting = night != null ? night.AtDoor().Count : 0;
			int coming = night != null ? night.tonight.FindAll(v => v.state == Night.State.Coming).Count : 0;
			string s = Game.candle > 0
				? "The night candle. " + Game.candle + (Game.candle == 1 ? " notch" : " notches") + " left: each try at a station burns one, and each brew."
				: "The candle is out. The night is over: nothing more can be made.";
			if (waiting > 0)
				s += "\n\n<i>Somebody is still waiting at the door. If you sleep now, they go home with nothing.</i>";
			else if (coming > 0 && Game.candle > 0)
				s += "\n\n<i>The night is young. Others may knock yet, as the candle burns down.</i>";
			GUI.Label(new Rect(r.x + u * 0.8f, r.y + u * 0.6f, r.width - u * 1.6f, r.height - u * 3.4f), s, Ui.label);
			float by = r.yMax - u * 2.3f;
			if (asking)
			{
				if (Button(new Rect(r.x + u * 0.8f, by, u * 9f, u * 1.7f), "Yes: snuff it, and sleep"))
					Snuff();
				if (Button(new Rect(r.x + u * 10.2f, by, u * 5f, u * 1.7f), "Not yet"))
					asking = false;
				return;
			}
			GUI.enabled = Game.candle > 0;
			if (Button(new Rect(r.x + u * 0.8f, by, u * 9f, u * 1.7f), "Watch a notch burn away"))
			{
				Game.Burn(1);
				Sfx.Play("crackle2", 0.4f);
			}
			GUI.enabled = true;
			if (Button(new Rect(r.x + u * 10.2f, by, u * 9.6f, u * 1.7f), "Snuff it, and sleep till dawn"))
				asking = true;
		}
	}
}
