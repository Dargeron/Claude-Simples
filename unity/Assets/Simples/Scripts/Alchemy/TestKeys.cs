using UnityEngine;
using UnityEngine.InputSystem;

namespace Simples.Alchemy
{
	/// For testing with fake input from outside the game (an X server's test
	/// extension): run with -testkeys and the Input System listens without window
	/// focus, and F1 to F6 put the player in front of the plants, the furnace, the
	/// cauldron, the Table, the dresser and the west worktable.
	public class TestKeys : MonoBehaviour
	{
		bool on;
		FirstPersonWalker walker;

		// where to stand and what to look at, in Blender metres (as in lab_room.py)
		static readonly float[][] Spots =
		{
			new[] { -3.75f, 2.45f, -3.75f, 3.5f, 0.95f },    // F1: Mandrake, the first pot
			new[] { -2.05f, -0.55f, -1.75f, 0.5f, 0.62f },   // F2: the calcining furnace
			new[] { 0f, -0.95f, 0f, 0.6f, 0.75f },           // F3: the cauldron
			new[] { 1.05f, -2.35f, 2.35f, -2.35f, 0.9f },    // F4: the Alchemy Table
			new[] { 0.5f, -2.7f, 0.4f, -3.6f, 1.25f },       // F5: the dresser
			new[] { -3.2f, 0.2f, -4.3f, 0.2f, 0.95f },       // F6: the mortar on the west worktable
			new[] { -1.9f, -1.7f, -2.9f, -4.0f, 1.35f },     // F7: the door and the night candle
			new[] { 3.3f, -2.3f, 4.35f, -3.0f, 1.0f },       // F8: the lectern
		};

		static Vector3 B(float x, float y, float z) => new Vector3(-x, z, -y);

		/// Under a bare X server the window never gets focus, so the Input System
		/// switches its devices off at the start; let it listen anyway.
		public static void ListenWithoutFocus()
		{
			InputSystem.settings.backgroundBehavior = InputSettings.BackgroundBehavior.IgnoreFocus;
			foreach (var d in InputSystem.devices)
			{
				Debug.Log("TestKeys: device " + d.name + (d.enabled ? "" : " (was off)"));
				if (!d.enabled)
					InputSystem.EnableDevice(d);
			}
		}

		/// Put the player at spot i (0 = the plants ... 5 = the west worktable).
		public static void GoTo(FirstPersonWalker walker, int i)
		{
			var s = Spots[i];
			walker.Face(B(s[0], s[1], 0f), B(s[2], s[3], s[4]));
		}

		void Awake()
		{
			on = System.Array.IndexOf(System.Environment.GetCommandLineArgs(), "-testkeys") >= 0;
			if (on)
				ListenWithoutFocus();
			walker = GetComponent<FirstPersonWalker>();
		}

		void Update()
		{
			var kb = Keyboard.current;
			if (!on || kb == null || Workplace.Busy || walker == null)
				return;
			Key[] keys = { Key.F1, Key.F2, Key.F3, Key.F4, Key.F5, Key.F6, Key.F7, Key.F9 };
			for (int i = 0; i < keys.Length; i++)
				if (kb[keys[i]].wasPressedThisFrame)
				{
					GoTo(walker, i);
					Debug.Log("TestKeys: at spot F" + (i + 1));
				}
		}
	}
}
