using UnityEngine;

namespace Simples.Alchemy
{
	/// While walking: what is in the pouch, and the latest news (a harvest, a potion).
	public class PouchHud : MonoBehaviour
	{
		void OnGUI()
		{
			if (Workplace.Busy)
				return;
			Workplace.Styles();
			float u = Screen.height / 30f;
			var st = new GUIStyle(GUI.skin.label) { fontSize = Mathf.Max(12, Screen.height / 58), wordWrap = true, normal = { textColor = new Color(0.21f, 0.15f, 0.11f) } };
			var line = new System.Text.StringBuilder();
			foreach (var kv in Pouch.parts)
				if (kv.Value > 0)
				{
					var p = System.Array.Find(AlchemyData.Plants, x => x.name == kv.Key);
					line.Append(line.Length == 0 ? "Pouch: " : ",  ").Append(kv.Key).Append(p != null ? " " + p.part : "").Append(" ×").Append(kv.Value);
				}
			int tray = AlchemyTable.Instance != null ? AlchemyTable.Instance.tokens.Count : 0;
			if (tray > 0)
				line.Append(line.Length == 0 ? "" : "     ").Append("Ingredients on the Table: ").Append(tray);
			bool fresh = Time.time - Pouch.newsTime < 7f && !string.IsNullOrEmpty(Pouch.news);
			if (line.Length == 0 && !fresh)
				return;
			var r = new Rect(u * 0.5f, u * 0.5f, Screen.width * 0.62f, u * (fresh ? 3f : 1.3f));
			GUI.color = new Color(0.95f, 0.92f, 0.85f, 0.88f);
			GUI.DrawTexture(r, Texture2D.whiteTexture);
			GUI.color = Color.white;
			GUI.Label(new Rect(r.x + 8, r.y + 4, r.width - 16, r.height - 8), (fresh ? Pouch.news + "\n" : "") + line, st);
		}
	}
}
