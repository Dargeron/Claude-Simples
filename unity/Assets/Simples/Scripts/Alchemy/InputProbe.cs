using System.Collections;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.InputSystem.LowLevel;

namespace Simples.Alchemy
{
	/// For testing the game's own input handling with nobody at the keyboard: run
	/// with -inputprobe <prefix> and it feeds keyboard and mouse events into the
	/// Input System (as the devices would), playing a short round the way a player
	/// does: E to harvest and to use things, Space and the mouse in the minigames,
	/// a token dragged on the Table, the cauldron by its keys, then taps and a finger
	/// on a touch screen. The on-screen buttons are clicked and tapped where they were
	/// drawn (Ui.Drawn), as a player would. It logs "InputProbe: ok" or
	/// "InputProbe: FAILED" for each check, takes screenshots, and quits.
	public class InputProbe : MonoBehaviour
	{
		Keyboard kb;
		Mouse mouse;
		Touchscreen touch;
		int touchId;
		FirstPersonWalker walker;
		Camera cam;
		string prefix;
		int failures;
		Vector2 mousePos;

		IEnumerator Start()
		{
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-inputprobe")
					prefix = a[i + 1];
			if (prefix == null)
				yield break;
			TestKeys.ListenWithoutFocus();
			// fresh devices of its own, which become the current keyboard and mouse
			kb = InputSystem.AddDevice<Keyboard>("ProbeKeyboard");
			mouse = InputSystem.AddDevice<Mouse>("ProbeMouse");
			walker = GetComponent<FirstPersonWalker>();
			cam = GetComponentInChildren<Camera>();
			yield return new WaitForSeconds(2f);

			// 1. harvest with E
			TestKeys.GoTo(walker, 0);
			yield return Frames(3);
			yield return Press(Key.E);
			Check("E harvests the Mandrake", Pouch.Count("Mandrake") == 1);

			// 1b. the watering can: E takes it, E at the butt fills it, holding E on a pot waters it, Q sets it down
			var can = FindAnyObjectByType<WateringCan>();
			Vector3 cp = can.transform.position;
			walker.Face(Floor(cp + new Vector3(0f, 0f, 1.0f)), cp + Vector3.up * 0.1f);
			yield return Frames(3);
			// the body may be nudged by what it stands against: look again from where it stands
			walker.Face(Floor(walker.transform.position), cp + Vector3.up * 0.1f);
			yield return Frames(3);
			var canCol = can.GetComponent<Collider>();
			var eye = Workplace.Cam.transform;
			bool direct = Physics.Raycast(eye.position, eye.forward, out var dh, 5f);
			Debug.Log("InputProbe: at the can, the eye rests on " + (Look.Hit != null ? Look.Hit.name + " at " + Look.Distance.ToString("0.00") : "nothing") + "; the can is at " + cp
				+ "; its collider " + (canCol == null ? "missing" : canCol.enabled + " " + canCol.bounds) + "; eye " + eye.position + " looking " + eye.forward + "; a fresh ray hits " + (direct ? dh.collider.name + " at " + dh.distance.ToString("0.00") : "nothing"));
			yield return Press(Key.E);
			Check("E takes the watering can", WateringCan.InHand);
			Game.S.can = 0.1f;
			Vector3 bp = can.butt.position;
			walker.Face(Floor(bp + new Vector3(0.3f, 0f, 0.95f)), bp + Vector3.up * 0.4f);
			yield return Frames(3);
			walker.Face(Floor(walker.transform.position), bp + Vector3.up * 0.4f);
			yield return Frames(3);
			yield return Press(Key.E);
			Check("E at the water butt fills it", Game.S.can > 0.99f);
			var pot2 = System.Array.Find(FindObjectsByType<Pot>(FindObjectsSortMode.None), p => p.index == 2);
			Vector3 pp = pot2.transform.position;
			walker.Face(Floor(pp + new Vector3(0f, 0f, 0.95f)), pp + Vector3.up * 0.12f);
			yield return Frames(3);
			walker.Face(Floor(walker.transform.position), pp + Vector3.up * 0.12f);
			yield return Frames(3);
			float wetBefore = Garden.Pot(2).wet;
			int partsBefore = Garden.Pot(2).parts;
			Keys(Key.E);
			float h0 = Time.time;
			bool pourShot = false;
			while (Time.time - h0 < 1.6f)
			{
				if (!pourShot && Time.time - h0 > 0.8f)
				{
					pourShot = true;
					yield return Shot("1b_watering");
				}
				yield return null;
			}
			Keys();
			yield return Frames(2);
			Check("holding E waters the pot (and cuts nothing)", Garden.Pot(2).wet > wetBefore + 0.15f && Garden.Pot(2).parts == partsBefore && Game.S.can < 0.99f);
			yield return Press(Key.Q);
			Check("Q sets the can down", !WateringCan.InHand);

			// 1c. greenfly on the Belladonna: holding E picks them off, and cuts nothing
			Garden.Pot(2).aphids = 1;
			pot2.Refresh();
			walker.Face(Floor(walker.transform.position), pp + Vector3.up * 0.12f);
			yield return Frames(3);
			int partsB = Garden.Pot(2).parts;
			Keys(Key.E);
			float a0 = Time.time;
			while (Time.time - a0 < Rules.AphidPick + 0.6f)
				yield return null;
			Keys();
			yield return Frames(2);
			Check("holding E picks the greenfly off (and cuts nothing)", Garden.Pot(2).aphids == 0 && Garden.Pot(2).parts == partsB);

			// 2. the furnace: E to use it, Space too early, Esc to leave
			var calc = FindAnyObjectByType<Calcination>();
			TestKeys.GoTo(walker, 1);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E uses the furnace", Workplace.Current == calc);
			yield return Click("Mandrake:Medium");
			Check("a click on the Medium button begins the firing", calc.Playing);
			yield return new WaitForSeconds(1.5f);
			yield return Press(Key.Space);
			yield return Frames(3);
			Check("Space pulls the crucible (too early)", calc.Finished && calc.Outcome.StartsWith("Too early"));
			yield return Shot("1_furnace");
			yield return Press(Key.Escape);
			yield return Settle();
			Check("Esc steps back", Workplace.Current == null);

			// 3. the mortar: hold the button and circle round it
			var trit = FindAnyObjectByType<Trituration>();
			Pouch.Add("Mandrake");
			TestKeys.GoTo(walker, 5);
			yield return Frames(3);
			walker.Face(Floor(walker.transform.position), trit.transform.position + Vector3.up * 0.12f);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E uses the mortar", Workplace.Current == trit);
			trit.Choose("Mandrake", Station.Level.Medium);
			yield return Frames(2);
			Vector2 c = cam.WorldToScreenPoint(trit.transform.TransformPoint(new Vector3(0, 0.12f, 0)));
			float t0 = Time.time;
			bool shot = false;
			while (!trit.Finished && Time.time - t0 < 20f)
			{
				float ang = (Time.time - t0) * Mathf.PI * 2f * 1.1f;
				Point(c + new Vector2(Mathf.Cos(ang), Mathf.Sin(ang)) * Screen.height * 0.12f, true, false);
				if (!shot && Time.time - t0 > 3f)
				{
					shot = true;
					yield return Shot("2_mortar");
				}
				yield return null;
			}
			Point(c, false, false);
			Check("circling the mouse grinds a paste", trit.Finished && trit.Outcome.StartsWith("A smooth"));
			yield return Click("Step back");
			yield return Settle();
			Check("a click on Step back steps back", Workplace.Current == null);

			// 3b. the pause page: its buttons, and nothing under it
			Night.Instance.Pause();
			yield return Frames(3);
			Check("the night waits (the pause page)", Night.Blocking);
			bool music = Ambience.musicOn;
			yield return Click("Music: " + (music ? "on" : "off"));
			Check("a click turns the music " + (music ? "off" : "on"), Ambience.musicOn != music);
			yield return Click("Music: " + (music ? "off" : "on"));
			yield return Shot("2b_pause");
			yield return Click("Go on");
			yield return Frames(3);
			Check("a click on Go on goes on", !Night.Blocking);

			// 4. the aludel: A and L, and the right button doesn't step back
			var sub = FindAnyObjectByType<Sublimation>();
			Pouch.Add("Fern");
			walker.Face(sub.transform.position + new Vector3(1.0f, -0.92f, 0f), sub.transform.position + Vector3.up * 0.15f);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E uses the aludel", Workplace.Current == sub);
			sub.Choose("Fern", Station.Level.Medium);
			yield return Frames(2);
			Point(mousePos, false, true);
			yield return Frames(3);
			Point(mousePos, false, false);
			Check("the right button works the cloth, not stepping back", Workplace.Current == sub);
			t0 = Time.time;
			while (!sub.Finished && Time.time - t0 < 20f)
			{
				var keys = new System.Collections.Generic.List<Key>();
				if (sub.Hot < sub.HotMid) keys.Add(Key.A);
				if (sub.Cold > sub.ColdMid) keys.Add(Key.L);
				Keys(keys.ToArray());
				yield return null;
			}
			Keys();
			Check("A and L sublime it", sub.Finished && sub.Outcome.StartsWith("White flowers"));
			yield return Press(Key.Escape);
			yield return Settle();

			// 5. the Table: three tokens dragged onto their squares
			var table = AlchemyTable.Instance;
			var view = FindAnyObjectByType<TableView>();
			AlchemyTable.Token T(string plant, AlchemyData.Path path) => table.AddToken(new Ingredient(System.Array.Find(AlchemyData.Plants, x => x.name == plant), path));
			var trio = new[] { T("Wolfsbane", AlchemyData.Path.Calcination), T("Yarrow", AlchemyData.Path.Fermentation), T("Fern", AlchemyData.Path.Fermentation) };
			TestKeys.GoTo(walker, 3);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E uses the Table", TableView.InUse);
			foreach (var tok in trio)
			{
				Vector2 from = cam.WorldToScreenPoint(tok.go.transform.position);
				Vector2 to = cam.WorldToScreenPoint(table.MapToWorld(tok.ing.Point));
				Point(from, false, false);
				yield return Frames(2);
				Point(from, true, false);
				yield return Frames(2);
				for (int i = 1; i <= 8; i++)
				{
					Point(Vector2.Lerp(from, to, i / 8f), true, false);
					yield return Frames(1);
				}
				Point(to, false, false);
				yield return Frames(4);
				Check("a token dragged to " + tok.ing.Stamp + " sits on the map", tok.onPlate);
			}
			yield return Shot("3_table");
			yield return Press(Key.Escape);
			yield return Settle();
			Check("Esc leaves the Table", !TableView.InUse);
			yield return Press(Key.E);
			yield return Settle();
			yield return Click("Chalk");
			yield return Frames(3);
			Check("a click takes up the chalk", Shown("[Chalk]"));
			yield return Click("[Chalk]");
			yield return Frames(3);
			Check("a click puts it down", Shown("Chalk"));
			yield return Click("Brew");
			yield return Settle();
			Check("the Brew button sends one from the Table to the cauldron", !TableView.InUse);

			// 6. the cauldron: the bellows on Space, Enter to add, the arrows to set
			var pot = FindAnyObjectByType<CauldronGame>();
			TestKeys.GoTo(walker, 2);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E uses the cauldron", Workplace.Current == pot);
			yield return Click("Light the fire and begin");
			Check("a click lights the fire", pot.Phase != "Ready");
			t0 = Time.time;
			bool setShot = false;
			float lastAdd = -9f;
			while (!pot.Finished && Time.time - t0 < 60f)
			{
				var keys = new System.Collections.Generic.List<Key>();
				if (pot.Phase == "Setting")
				{
					Vector2 off = pot.Off;
					if (off.y < -0.15f) keys.Add(Key.UpArrow);
					if (off.y > 0.15f) keys.Add(Key.DownArrow);
					if (off.x < -0.15f) keys.Add(Key.RightArrow);
					if (off.x > 0.15f) keys.Add(Key.LeftArrow);
					if (!setShot && Time.time - t0 > 1f)
					{
						setShot = true;
						Keys(keys.ToArray());
						yield return Shot("4_cauldron");
					}
				}
				else
				{
					if (pot.Heat < pot.Want) keys.Add(Key.Space);
					if (pot.Phase == "Adding" && Mathf.Abs(pot.Heat - pot.Want) < pot.Band * 0.5f && Time.time - lastAdd > 1f)
					{
						keys.Add(Key.Enter);
						lastAdd = Time.time;
					}
				}
				Keys(keys.ToArray());
				yield return null;
				if (keys.Contains(Key.Enter))
				{
					keys.Remove(Key.Enter);
					Keys(keys.ToArray());
					yield return null;
				}
			}
			Keys();
			Check("the keys brew at the cauldron", pot.Finished);
			Debug.Log("InputProbe: the cauldron says: " + (pot.Result ?? "").Replace("\n", " / "));
			yield return Shot("5_brewed");
			yield return Press(Key.Escape);
			yield return Settle();

			// 6b. the door, the candle and the book, by keys
			var door = FindAnyObjectByType<Door>();
			walker.Face(Floor(door.transform.position - door.transform.forward * 1.3f), door.transform.position + Vector3.up * 1.2f);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E opens the door's hatch", Workplace.Current == door);
			yield return Shot("6_door");
			yield return Press(Key.Escape);
			yield return Settle();
			Check("Esc shuts it", Workplace.Current == null);
			var candle = FindAnyObjectByType<Candle>();
			walker.Face(Floor(candle.transform.position + candle.transform.forward * 1.1f), candle.transform.position + Vector3.up * 0.1f);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E looks at the night candle", Workplace.Current == candle);
			yield return Press(Key.Escape);
			yield return Settle();
			var book = FindAnyObjectByType<Grimoire>();
			walker.Face(Floor(book.transform.position + book.transform.forward * 1.1f), book.transform.position + Vector3.up * 1.0f);
			yield return Frames(3);
			yield return Press(Key.E);
			yield return Settle();
			Check("E opens E.W.'s book", Workplace.Current == book);
			yield return Press(Key.RightArrow);
			Check("the right arrow turns the page", book.Spread == 1);
			yield return Shot("7_book");
			yield return Press(Key.Escape);
			yield return Settle();
			Check("Esc closes the book", Workplace.Current == null);

			// 7. a touch screen, as on the tablet: tap to harvest, tap to use, a finger to play
			touch = InputSystem.AddDevice<Touchscreen>("ProbeTouch");
			Vector2 mid = new Vector2(Screen.width * 0.5f, Screen.height * 0.5f);
			TestKeys.GoTo(walker, 0);
			yield return Frames(3);
			yield return Tap(mid);
			Check("a tap harvests the Mandrake (" + Pouch.Count("Mandrake") + " in the pouch, " + Garden.Pot(0).parts + " left on it)", Pouch.Count("Mandrake") == 1);
			TestKeys.GoTo(walker, 1);
			yield return Frames(3);
			yield return Tap(mid);
			yield return Settle();
			Check("a tap uses the furnace", Workplace.Current == calc);
			yield return Click("Mandrake:Medium", true);
			Check("a tap on the Medium button begins the firing", calc.Playing);
			yield return new WaitForSeconds(1.5f);
			yield return Tap(new Vector2(Screen.width * 0.6f, Screen.height * 0.4f));
			yield return Frames(3);
			Check("a finger pulls the crucible (too early)", calc.Finished && calc.Outcome.StartsWith("Too early"));
			yield return Click("Step back", true);
			yield return Settle();
			Check("a tap on Step back steps back", Workplace.Current == null);

			// 8. a long list: the wheel scrolls it, a dragged finger scrolls it and presses nothing
			foreach (var pl in AlchemyData.Plants)
				Pouch.Add(pl.name);
			int mandrakes = Pouch.Count("Mandrake");
			TestKeys.GoTo(walker, 1);
			yield return Frames(3);
			yield return Tap(mid);
			yield return Settle();
			yield return Frames(3);
			float u = Ui.U;
			Vector2 inList = new Vector2(u * 8f, u * 7f);   // near the foot of the list (the Input System's y is up)
			float y0 = ButtonY("Mandrake:Medium");
			Point(inList, false, false);
			yield return Frames(2);
			InputSystem.QueueStateEvent(mouse, new MouseState { position = inList, scroll = new Vector2(0f, -120f) });
			yield return Frames(2);
			InputSystem.QueueStateEvent(mouse, new MouseState { position = inList });
			yield return Frames(2);
			float y1 = ButtonY("Mandrake:Medium");
			Check("the wheel scrolls a long list", y1 < y0 - 1f);
			yield return Shot("8_list");
			touchId++;
			InputSystem.QueueStateEvent(touch, new TouchState { touchId = touchId, phase = UnityEngine.InputSystem.TouchPhase.Began, position = inList });
			yield return Frames(2);
			Vector2 to2 = inList;
			for (int i = 1; i <= 6; i++)
			{
				to2 = inList + new Vector2(0f, u * 0.7f * i);
				InputSystem.QueueStateEvent(touch, new TouchState { touchId = touchId, phase = UnityEngine.InputSystem.TouchPhase.Moved, position = to2 });
				yield return Frames(1);
			}
			InputSystem.QueueStateEvent(touch, new TouchState { touchId = touchId, phase = UnityEngine.InputSystem.TouchPhase.Ended, position = to2 });
			yield return Frames(3);
			float y2 = ButtonY("Mandrake:Medium");
			Check("a dragged finger scrolls it", y2 < y1 - 1f);
			Check("and the drag presses nothing", !calc.Playing && Pouch.Count("Mandrake") == mandrakes);
			Debug.Log("InputProbe: " + (failures == 0 ? "all checks passed" : failures + " checks FAILED"));
			Application.Quit();
		}

		static Vector3 Floor(Vector3 v) => new Vector3(v.x, 0f, v.z);

		void Check(string what, bool ok)
		{
			if (!ok) failures++;
			Debug.Log("InputProbe: " + (ok ? "ok    " : "FAILED ") + what);
		}

		void Keys(params Key[] keys) => InputSystem.QueueStateEvent(kb, new KeyboardState(keys));

		void Point(Vector2 pos, bool l, bool r)
		{
			var st = new MouseState { position = pos, delta = pos - mousePos }.WithButton(MouseButton.Left, l).WithButton(MouseButton.Right, r);
			InputSystem.QueueStateEvent(mouse, st);
			mousePos = pos;
		}

		/// How far down the screen the button with this text was last drawn.
		static float ButtonY(string text) => Ui.Drawn.TryGetValue(text, out var d) ? d.rect.y : float.NaN;

		/// Is a button with this text on the screen now?
		static bool Shown(string text) => Ui.Drawn.TryGetValue(text, out var d) && Time.frameCount - d.frame <= 1;

		/// Click (or tap) a button where it is drawn: nothing is called on its behalf.
		IEnumerator Click(string text, bool byFinger = false)
		{
			for (int i = 0; i < 90 && !Shown(text); i++)
				yield return null;
			if (!Shown(text))
			{
				Check("the button \"" + text + "\" is on the screen", false);
				yield break;
			}
			// a panel may be laying itself out anew: wait until the button stands still
			Rect r = Ui.Drawn[text].rect;
			for (int i = 0; i < 30; i++)
			{
				yield return Frames(2);
				var now = Ui.Drawn[text];
				if (now.rect == r && Time.frameCount - now.frame <= 1)
					break;
				r = now.rect;
			}
			// GUI space has y down, the Input System's has y up
			Vector2 at = new Vector2(r.center.x, Screen.height - r.center.y);
			if (byFinger)
			{
				yield return Tap(at);
				yield break;
			}
			Point(at, false, false);
			yield return Frames(2);
			Point(at, true, false);
			yield return Frames(2);
			Point(at, false, false);
			yield return Frames(2);
		}

		/// A finger down and up again at one place.
		IEnumerator Tap(Vector2 at)
		{
			touchId++;
			InputSystem.QueueStateEvent(touch, new TouchState { touchId = touchId, phase = UnityEngine.InputSystem.TouchPhase.Began, position = at });
			yield return Frames(2);
			InputSystem.QueueStateEvent(touch, new TouchState { touchId = touchId, phase = UnityEngine.InputSystem.TouchPhase.Ended, position = at });
			yield return Frames(2);
		}

		IEnumerator Press(Key k)
		{
			Keys(k);
			yield return Frames(2);
			Keys();
			yield return Frames(2);
		}

		static IEnumerator Frames(int n)
		{
			for (int i = 0; i < n; i++)
				yield return null;
		}

		/// Long enough for the view to settle on a workplace or come back.
		static IEnumerator Settle()
		{
			yield return new WaitForSeconds(0.9f);
		}

		IEnumerator Shot(string name)
		{
			yield return new WaitForEndOfFrame();
			ScreenCapture.CaptureScreenshot(prefix + "_" + name + ".png");
			yield return new WaitForSeconds(0.3f);
		}
	}
}
