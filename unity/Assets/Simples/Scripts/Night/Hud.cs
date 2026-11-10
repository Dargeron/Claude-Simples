using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// While walking: the night, the candle, the purse, what is in the pouch and on
	/// the shelf, who waits at the door, and the latest news (a harvest, a knock).
	public class Hud : MonoBehaviour
	{
		void Awake() { useGUILayout = false; }

		void OnGUI()
		{
			if (Workplace.Busy)
				return;
			Ui.Begin();
			float u = Ui.U;
			var night = Night.Instance;
			// the text is gathered a few times a second, not on every one of IMGUI's calls
			if (Time.unscaledTime - builtAt > 0.2f || body == null)
			{
				builtAt = Time.unscaledTime;
				body = Gather(night);
			}
			Draw(u, night);
		}

		string body;
		float builtAt = -9f;

		string Gather(Night night)
		{
			var sb = new System.Text.StringBuilder();
			foreach (var kv in Pouch.parts)
				if (kv.Value > 0)
				{
					var p = System.Array.Find(AlchemyData.Plants, x => x.name == kv.Key);
					sb.Append(sb.Length == 0 ? "Pouch: " : ",  ").Append(kv.Key).Append(p != null ? " " + p.part : "").Append(" ×").Append(kv.Value);
				}
			if (Game.S.ash > 0)
				sb.Append(sb.Length == 0 ? "Pouch: " : ",  ").Append(Game.S.ash == 1 ? "a pinch of ash" : Game.S.ash + " pinches of ash");
			if (Game.S.seedsHeld.Count > 0)
				sb.Append(sb.Length == 0 ? "Pouch: " : ",  ").Append(Game.S.seedsHeld.Count == 1 ? "a " + Game.S.seedsHeld[0] + " seed" : Game.S.seedsHeld.Count + " seeds");
			if (WateringCan.InHand)
				sb.Append(sb.Length == 0 ? "" : "\n").Append("In hand: the watering can (").Append(Game.S.can <= 0.01f ? "empty" : Game.S.can < 0.35f ? "nearly empty" : Game.S.can < 0.7f ? "half full" : "full").Append(Game.S.canFed ? ", with ash" : "").Append(")");
			int tray = AlchemyTable.Instance != null ? AlchemyTable.Instance.tokens.FindAll(t => !t.proof).Count : 0;
			if (tray > 0)
				sb.Append(sb.Length == 0 ? "" : "     ").Append("Ingredients on the Table: ").Append(tray);
			if (Bottles.List.Count > 0)
			{
				sb.Append(sb.Length == 0 ? "" : "\n").Append("On the dresser: ");
				for (int i = 0; i < Bottles.List.Count; i++)
					sb.Append(i > 0 ? ", " : "").Append(Bottles.Label(Bottles.List[i]));
			}
			string door = "";
			if (night != null)
				foreach (var v in night.AtDoor())
					door += (door.Length > 0 ? "\n" : "") + (v.heard ? "Waiting at the door: " + v.caller.name.Split(',')[0] + ". " + v.caller.asks : "Somebody is knocking at the door.");
			if (door.Length > 0)
				sb.Append(sb.Length == 0 ? "" : "\n").Append(door);
			bool fresh = Time.time - Pouch.newsTime < 7f && !string.IsNullOrEmpty(Pouch.news);
			return (fresh ? Pouch.news + (sb.Length > 0 ? "\n" : "") : "") + sb;
		}

		void Draw(float u, Night night)
		{

			// the top strip: night, candle, purse
			float w = Screen.width * 0.5f;
			float bodyH = body.Length > 0 ? Ui.small.CalcHeight(new GUIContent(body), w - u) + u * 0.3f : 0f;
			var r = new Rect(u * 0.5f, u * 0.5f, w, u * 1.6f + bodyH);
			var old = GUI.color;
			GUI.color = new Color(1, 1, 1, 0.9f);
			GUI.Box(r, GUIContent.none, Ui.box);
			GUI.color = old;
			string head = "Night " + Game.S.night;
			var hs = Ui.capsLeft;
			GUI.Label(new Rect(r.x + u * 0.5f, r.y, u * 5, u * 1.6f), head, hs);
			// the candle as pips: what is left of the night
			float px = r.x + u * 5.2f, pw = u * 0.42f;
			for (int i = 0; i < Rules.CandleNotches; i++)
			{
				GUI.color = i < Game.candle ? Ui.Amber : new Color(Ui.Ink.r, Ui.Ink.g, Ui.Ink.b, 0.22f);
				GUI.DrawTexture(new Rect(px + i * (pw + 2), r.y + u * 0.45f, pw, u * 0.7f), Texture2D.whiteTexture);
			}
			GUI.color = old;
			GUI.Label(new Rect(px + Rules.CandleNotches * (pw + 2) + u * 0.6f, r.y, u * 9, u * 1.6f), "Purse: " + Game.S.silver + " silver", Ui.labelLeft);
			if (body.Length > 0)
				GUI.Label(new Rect(r.x + u * 0.5f, r.y + u * 1.5f, w - u, bodyH), body, Ui.small);
			// a touch screen has no Esc
			if (Application.isMobilePlatform && night != null && Ui.Button(new Rect(Screen.width - u * 5f, u * 0.5f, u * 4.5f, u * 1.6f), "Pause"))
				night.Pause();
		}
	}
}
