using UnityEngine;

namespace Simples
{
	/// A short note on how to move, printed at the start and fading away.
	public class Hint : MonoBehaviour
	{
		public float showFor = 9f;
		public string text = "WASD or arrows to walk  ·  mouse to look  ·  Shift to hurry  ·  Esc to free the mouse  ·  Alt+F4 to leave";
		public string touchText = "Drag on the left to walk  ·  drag on the right to look  ·  a keyboard and mouse work too";

		GUIStyle style;
		float start;

		void Start()
		{
			useGUILayout = false;
			start = Time.time;
			if (Application.isMobilePlatform)
				text = touchText;
		}

		void OnGUI()
		{
			// the clock starts when the first night does (the title and the letter come before)
			if (Night.Blocking)
			{
				start = Time.time;
				return;
			}
			float age = Time.time - start;
			if (age > showFor || Alchemy.Workplace.Busy)
				return;
			Ui.Begin();
			if (style == null || style.fontSize != Ui.label.fontSize)
				style = new GUIStyle(Ui.label) { alignment = TextAnchor.MiddleCenter };
			float a = Mathf.Clamp01((showFor - age) / 2f);
			style.normal.textColor = new Color(0.12f, 0.14f, 0.28f, a);
			bool two = text.Contains("\n");
			var r = new Rect(0, Screen.height * (two ? 0.84f : 0.88f), Screen.width, Screen.height * (two ? 0.12f : 0.08f));
			var bg = new Color(0.95f, 0.92f, 0.85f, 0.85f * a);
			var old = GUI.color;
			GUI.color = bg;
			GUI.DrawTexture(new Rect(Screen.width * 0.08f, r.y, Screen.width * 0.84f, r.height), Texture2D.whiteTexture);
			GUI.color = old;
			GUI.Label(new Rect(Screen.width * 0.1f, r.y, Screen.width * 0.8f, r.height), text, style);
		}
	}
}
