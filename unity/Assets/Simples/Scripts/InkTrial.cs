using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.EnhancedTouch;
using Finger = UnityEngine.InputSystem.EnhancedTouch.Touch;

namespace Simples
{
	/// For choosing the house's ink by walking round with it: press I, or tap
	/// with three fingers, to print the house in the next ink. The outdoors
	/// stays indigo. The ink's name shows for a moment. `-ink <n>` on the
	/// command line starts with ink n (counting from 0).
	[RequireComponent(typeof(PrintGlobals))]
	public class InkTrial : MonoBehaviour
	{
		[System.Serializable]
		public struct Ink
		{
			public string name;
			public Color colour;
		}

		public Ink[] inks =
		{
			new Ink { name = "Navy (as before)", colour = new Color32(0x1E, 0x24, 0x48, 255) },
			new Ink { name = "Bistre", colour = new Color32(0x36, 0x27, 0x1D, 255) },
			new Ink { name = "Walnut", colour = new Color32(0x47, 0x26, 0x1A, 255) },
			new Ink { name = "Rust", colour = new Color32(0x6A, 0x2E, 0x16, 255) },
			new Ink { name = "Oxblood", colour = new Color32(0x4A, 0x1C, 0x22, 255) },
			new Ink { name = "Plum", colour = new Color32(0x3A, 0x1F, 0x38, 255) },
		};
		public float showFor = 3f;

		PrintGlobals globals;
		int index;
		float shownAt;
		bool threeDown;
		GUIStyle style;

		void OnEnable() => EnhancedTouchSupport.Enable();
		void OnDisable() => EnhancedTouchSupport.Disable();

		void Start()
		{
			globals = GetComponent<PrintGlobals>();
			int first = 0;
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-ink" && int.TryParse(a[i + 1], out int n))
					first = Mathf.Clamp(n, 0, inks.Length - 1);
			Use(first);
		}

		void Update()
		{
			bool next = Keyboard.current != null && Keyboard.current.iKey.wasPressedThisFrame;
			bool three = Finger.activeTouches.Count >= 3;
			if (three && !threeDown)
				next = true;
			threeDown = three;
			if (next)
				Use((index + 1) % inks.Length);
		}

		void Use(int i)
		{
			index = i;
			globals.inkInside = inks[i].colour;
			globals.Apply();
			shownAt = Time.time;
		}

		void OnGUI()
		{
			float age = Time.time - shownAt;
			if (age > showFor)
				return;
			if (style == null)
				style = new GUIStyle(GUI.skin.label) { alignment = TextAnchor.MiddleCenter, fontSize = Mathf.Max(16, Screen.height / 36) };
			float a = Mathf.Clamp01((showFor - age) / 0.8f);
			string text = "The house's ink:  " + inks[index].name + "   (" + (index + 1) + " of " + inks.Length + ")";
			var r = new Rect(0, Screen.height * 0.05f, Screen.width, Screen.height * 0.07f);
			var old = GUI.color;
			GUI.color = new Color(0.95f, 0.92f, 0.85f, 0.85f * a);
			GUI.DrawTexture(new Rect(Screen.width * 0.25f, r.y, Screen.width * 0.5f, r.height), Texture2D.whiteTexture);
			GUI.color = old;
			style.normal.textColor = new Color(0.12f, 0.1f, 0.1f, a);
			GUI.Label(r, text, style);
		}
	}
}
