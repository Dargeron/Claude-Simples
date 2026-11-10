using UnityEngine;

namespace Simples
{
	/// The one look of every panel: cream paper, bistre ink, IM Fell English (an
	/// old-style face cut in the 1670s; SIL Open Font Licence, in Resources/Fonts).
	/// Every OnGUI calls Ui.Begin() first and then uses these styles, so nothing in
	/// the game is drawn in Unity's default skin.
	public static class Ui
	{
		public static readonly Color Ink = new Color(0.21f, 0.15f, 0.11f);
		public static readonly Color Paper = new Color(0.95f, 0.92f, 0.85f);
		public static readonly Color Amber = new Color(0.78f, 0.42f, 0.1f);

		public static GUIStyle box, label, small, italic, big, title, button, centre, note;
		public static Font roman, italicFont, caps;
		static int builtFor;
		static Texture2D paper, face, hover, down, dark;

		/// The unit every panel is laid out in: a thirtieth of the screen's height.
		public static float U => Screen.height / 30f;

		static Texture2D Flat(Color c)
		{
			var t = new Texture2D(1, 1) { hideFlags = HideFlags.HideAndDontSave };
			t.SetPixel(0, 0, c);
			t.Apply();
			return t;
		}

		public static void Begin()
		{
			if (box != null && builtFor == Screen.height)
				return;
			builtFor = Screen.height;
			if (roman == null)
			{
				roman = Resources.Load<Font>("Fonts/IMFeENrm28P");
				italicFont = Resources.Load<Font>("Fonts/IMFeENit28P");
				caps = Resources.Load<Font>("Fonts/IMFeENsc28P");
				paper = Flat(new Color(Paper.r, Paper.g, Paper.b, 0.95f));
				face = Flat(new Color(0.86f, 0.8f, 0.68f, 0.97f));
				hover = Flat(new Color(0.8f, 0.72f, 0.58f, 0.97f));
				down = Flat(new Color(Ink.r, Ink.g, Ink.b, 0.97f));
				dark = Flat(new Color(0.08f, 0.06f, 0.05f, 1f));
			}
			// scroll bars: a paper groove and an ink thumb, in place of Unity's grey
			var bar = GUI.skin.verticalScrollbar;
			bar.normal.background = face;
			bar.fixedWidth = Mathf.Max(8f, Screen.height / 90f);
			bar.border = new RectOffset(0, 0, 0, 0);
			var thumb = GUI.skin.verticalScrollbarThumb;
			thumb.normal.background = down;
			thumb.hover.background = down;
			thumb.active.background = down;
			thumb.fixedWidth = bar.fixedWidth;
			thumb.border = new RectOffset(0, 0, 0, 0);
			GUI.skin.verticalScrollbarUpButton.fixedHeight = 0;
			GUI.skin.verticalScrollbarDownButton.fixedHeight = 0;
			int fs = Mathf.Max(14, Screen.height / 44);
			box = new GUIStyle(GUI.skin.box) { normal = { background = paper }, border = new RectOffset(0, 0, 0, 0) };
			label = new GUIStyle(GUI.skin.label) { font = roman, fontSize = fs, wordWrap = true, richText = true, normal = { textColor = Ink } };
			small = new GUIStyle(label) { fontSize = Mathf.Max(12, fs * 5 / 6) };
			italic = new GUIStyle(label) { font = italicFont != null ? italicFont : roman };
			centre = new GUIStyle(label) { alignment = TextAnchor.MiddleCenter };
			note = new GUIStyle(label) { fontSize = fs * 11 / 10, padding = new RectOffset(0, 0, 0, 0) };
			big = new GUIStyle(label) { font = caps != null ? caps : roman, fontSize = fs * 3 / 2, alignment = TextAnchor.MiddleCenter };
			title = new GUIStyle(big) { fontSize = fs * 3 };
			button = new GUIStyle(GUI.skin.button)
			{
				font = roman, fontSize = fs, wordWrap = false, richText = true,
				normal = { background = face, textColor = Ink },
				hover = { background = hover, textColor = Ink },
				active = { background = down, textColor = Paper },
				focused = { background = face, textColor = Ink },
				onNormal = { background = down, textColor = Paper },
				onHover = { background = down, textColor = Paper },
				border = new RectOffset(2, 2, 2, 2),
				padding = new RectOffset(fs / 2, fs / 2, fs / 5, fs / 4),
			};
		}

		public static void Panel(Rect r)
		{
			GUI.Box(r, GUIContent.none, box);
			// a thin ink rule just inside the edge, as on a printed card
			var old = GUI.color;
			GUI.color = new Color(Ink.r, Ink.g, Ink.b, 0.55f);
			float t = Mathf.Max(1f, Screen.height / 700f), m = Mathf.Round(U * 0.18f);
			GUI.DrawTexture(new Rect(r.x + m, r.y + m, r.width - 2 * m, t), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.x + m, r.yMax - m - t, r.width - 2 * m, t), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.x + m, r.y + m, t, r.height - 2 * m), Texture2D.whiteTexture);
			GUI.DrawTexture(new Rect(r.xMax - m - t, r.y + m, t, r.height - 2 * m), Texture2D.whiteTexture);
			GUI.color = old;
		}

		/// A whole-screen sheet of dark (the night between scenes) or of paper.
		public static void Sheet(float alpha, bool ofPaper = false)
		{
			var old = GUI.color;
			GUI.color = new Color(1, 1, 1, alpha);
			GUI.DrawTexture(new Rect(0, 0, Screen.width, Screen.height), ofPaper ? paper : dark);
			GUI.color = old;
		}

		/// The prompt under the crosshair while walking: "E or click: use the cauldron".
		public static void Prompt(string text)
		{
			Begin();
			var size = centre.CalcSize(new GUIContent(text));
			var r = new Rect(Screen.width * 0.5f - size.x * 0.5f - U, Screen.height * 0.62f, size.x + 2 * U, U * 1.7f);
			GUI.Box(r, GUIContent.none, box);
			GUI.Label(r, text, centre);
		}

		public static string Use => Application.isMobilePlatform ? "Tap: " : "E or click: ";
	}
}
