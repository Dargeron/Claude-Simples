using System.Collections;
using System.Linq;
using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	/// For testing builds with nobody at the keyboard: run with -nightdemo <prefix>
	/// and a bot plays the game's whole shape: the title and the letter, a knock, the
	/// hatch, three Ingredients made and brewed for the first caller, the second
	/// sent away, the candle snuffed, the dawn notes, the second night with the
	/// pedlar, the book, proofs and incense on the Table, a save and a load, and the
	/// torches. It logs "NightDemo: ok ..." or "NightDemo: FAILED ..." for each
	/// check, takes screenshots (<prefix>_NN_*.png), and quits.
	public class NightDemo : MonoBehaviour
	{
		string prefix;
		int failures;
		static int shots, pass;      // static: the bot goes on after the scene is loaded again

		IEnumerator Start()
		{
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-nightdemo")
					prefix = a[i + 1];
			if (prefix == null)
				yield break;
			if (pass == 1)
			{
				yield return AfterWaking();
				yield break;
			}
			if (pass == 2)
			{
				yield return AfterBeginningAgain();
				yield break;
			}
			var night = Night.Instance;
			var table = AlchemyTable.Instance;
			var door = FindAnyObjectByType<Door>();
			var candle = FindAnyObjectByType<Candle>();
			var pot = FindAnyObjectByType<CauldronGame>();
			var book = FindAnyObjectByType<Grimoire>();
			var view = FindAnyObjectByType<TableView>();
			var walker = GetComponent<FirstPersonWalker>();
			yield return new WaitForSeconds(1.5f);

			// the title, then the first dusk and E.W.'s letter
			night.phase = Night.Phase.Title;
			yield return Shot("title");
			night.StartForTest();
			yield return new WaitForSeconds(0.5f);
			Check("the first night begins at dusk", night.phase == Night.Phase.Dusk && Game.S.night == 1 && Game.candle == Rules.CandleNotches);
			Check("callers are waiting to come", night.tonight.Count >= 1);
			Debug.Log("NightDemo: tonight: " + string.Join(", ", night.tonight.Select(v => v.caller.id)));
			yield return new WaitForSeconds(1.5f);
			yield return Shot("letter");
			night.TurnPage();

			// the first knock
			yield return new WaitForSeconds(1.5f);
			Check("somebody knocks", night.AtDoor().Count == 1);
			TestKeys.GoTo(walker, 6);
			yield return new WaitForSeconds(0.6f);
			yield return Shot("room");
			door.Enter();
			yield return new WaitForSeconds(1.6f);
			Check("the hatch opens on the first caller", door.Talking != null && door.Talking.heard);
			yield return Shot("hatch");
			string first = door.Talking != null ? door.Talking.caller.id : "?";
			door.Exit();
			yield return new WaitForSeconds(0.9f);

			// three ferments make the first rhyme's potion
			var ferment = FindObjectsByType<Station>(FindObjectsSortMode.None).First(s => s.path == AlchemyData.Path.Fermentation);
			foreach (var plant in new[] { "Wolfsbane", "Vervain", "Yarrow" })
			{
				ferment.Enter();
				yield return new WaitForSeconds(0.8f);
				ferment.PlayAsBot(plant, Station.Level.Medium);
				float t0 = Time.time;
				while (!ferment.Finished && Time.time - t0 < 25f)
					yield return null;
				ferment.Exit();
				yield return new WaitForSeconds(0.8f);
			}
			Check("three tries burnt three notches", Game.candle == Rules.CandleNotches - 3);
			Check("three tokens on the tray", table.tokens.Count == 3);
			Check("three proofs in the drawer", Game.S.proofs.Count == 3);
			foreach (var t in table.tokens)
				table.SetOnPlate(t, true);
			CauldronGame.SureHand = true;
			pot.Enter();
			yield return new WaitForSeconds(0.9f);
			pot.BrewAsBot();
			float c0 = Time.time;
			while (!pot.Finished && Time.time - c0 < 50f)
				yield return null;
			yield return new WaitForSeconds(0.3f);
			yield return Shot("brewed");
			pot.Exit();
			yield return new WaitForSeconds(0.9f);
			Check("a bottle of Invisibility stands on the dresser", Bottles.List.Count == 1 && Bottles.List[0].potion == "Invisibility");
			Check("its square is found", Game.S.found.Contains("Q20"));

			// hand it over; then the second caller, sent away
			door.Enter();
			yield return new WaitForSeconds(1.2f);
			door.TalkTo(night.tonight[0]);
			door.Give(0);
			yield return new WaitForSeconds(1.0f);
			yield return Shot("given");
			Check("the bottle is gone from the dresser", Bottles.List.Count == 0);
			yield return new WaitForSeconds(2.2f);
			int callers = night.tonight.FindAll(v => !v.caller.IsPedlar).Count;
			if (callers > 1)
				Check("the second caller has knocked (three notches burnt)", night.AtDoor().Count == 1);
			yield return new WaitForSeconds(1.5f);
			// a cup of Truth first: they say what they were keeping back
			Bottles.Add("Truth", false);
			door.OfferTruth();
			yield return new WaitForSeconds(0.4f);
			Check("a cup of Truth is poured, and spent", door.Talking != null && door.Talking.toldTruth && Bottles.List.Count == 0);
			yield return Shot("second");
			if (door.Talking != null)
				door.Give(-1);
			door.Exit();
			yield return new WaitForSeconds(0.9f);

			// the candle, and dawn
			candle.Enter();
			yield return new WaitForSeconds(1.0f);
			yield return Shot("candle");
			int silver = Game.S.silver;
			candle.Snuff();
			yield return new WaitForSeconds(1.6f);
			Check("dawn brings a note for each caller, and the lane's mood", night.phase == Night.Phase.Dawn && night.NoteCount >= callers + 1);
			Debug.Log("NightDemo: dawn: " + night.NotesText());
			if (first == "tobin")
				Check("Tobin paid, and the cowherd hanged", Game.S.silver == silver + 2 && Game.Has("cowherd_hanged"));
			yield return Shot("dawn");
			night.TurnPage();
			yield return new WaitForSeconds(0.5f);

			// the second night: regrown, relit, saved; the pedlar
			Check("the second night begins", night.phase == Night.Phase.Dusk && Game.S.night == 2 && Game.candle == Rules.CandleNotches);
			Check("the game was saved at dusk", Game.HasSave);
			yield return Shot("dusk2");
			night.TurnPage();
			Game.Burn(2);
			yield return new WaitForSeconds(4.5f);
			var pedlar = night.tonight.Find(v => v.caller.IsPedlar);
			Check("a pedlar comes on the second night", pedlar != null && pedlar.state == Night.State.AtDoor);
			if (pedlar != null)
			{
				door.Enter();
				yield return new WaitForSeconds(1.5f);
				while (door.Talking != null && door.Talking != pedlar)
					door.Give(-1);
				yield return new WaitForSeconds(0.5f);
				yield return Shot("pedlar");
				int cones = Game.S.incense;
				Game.S.silver = 10;
				var cone = pedlar.caller.wares.First(w => w.item == "incense");
				Check("incense can be bought", night.Buy(cone) && Game.S.incense == cones + 1 && Game.S.silver == 10 - cone.price);
				door.Give(-1);
				door.Exit();
				yield return new WaitForSeconds(0.9f);
			}

			// the book
			book.Enter();
			yield return new WaitForSeconds(1.0f);
			yield return Shot("book");
			book.Exit();
			yield return new WaitForSeconds(0.9f);

			// the Table: proofs and incense
			view.Enter();
			yield return new WaitForSeconds(1.0f);
			var wolf = System.Array.Find(AlchemyData.Plants, p => p.name == "Wolfsbane");
			var proof = table.AddProof(new Ingredient(wolf, AlchemyData.Path.Fermentation));
			Check("a proof lies on the map and is no brass token", proof.proof && proof.onPlate && table.TrayFree == AlchemyTable.TraySlots);
			var hit = table.Incense(new Vector2Int(16, 8));         // Q9's neighbour: Sleep is at Q9
			Check("incense finds Sleep's square", hit.HasValue && Game.Sq(hit.Value) == "Q9" && Game.S.hints.Contains("Q9"));
			var miss = table.Incense(new Vector2Int(12, 12));        // the empty centre
			Check("incense finds nothing in the centre", !miss.HasValue && Game.S.misses.Contains("M13"));
			yield return new WaitForSeconds(0.4f);
			yield return Shot("table");
			table.ClearProofs();
			view.Exit();
			yield return new WaitForSeconds(0.9f);

			// saving and loading
			Game.S.silver = 77;
			Game.Save();
			Game.S.silver = 1;
			Check("a save loads back", Game.Load() && Game.S.silver == 77 && Game.S.night == 2 && Game.S.found.Contains("Q20"));

			// the torches
			Game.S.goodwill = 0;
			candle.Snuff();
			yield return new WaitForSeconds(1.5f);
			night.TurnPage();
			yield return new WaitForSeconds(1.8f);
			Check("with no goodwill left, the torches come", night.phase == Night.Phase.Over);
			yield return Shot("torches");

			Debug.Log("NightDemo: first part: " + (failures == 0 ? "all checks passed" : failures + " checks FAILED"));
			// "wake at the last dusk": the scene loads again and the bot goes on in AfterWaking
			pass = 1;
			firstFailures = failures;
			night.WakeAtLastDusk();
		}
		static int firstFailures;

		/// The second part, in the scene loaded again from the save: what was kept, then the rest of
		/// the chapter played with whatever bottles come to hand, to its last page.
		IEnumerator AfterWaking()
		{
			failures = firstFailures;
			yield return new WaitForSeconds(1.5f);
			var night = Night.Instance;
			var table = AlchemyTable.Instance;
			var candle = FindAnyObjectByType<Candle>();
			Check("waking at the last dusk brings back the second night", night.phase == Night.Phase.Dusk && Game.S.night == 2 && Game.S.silver == 77 && Game.S.goodwill > 0);
			Check("the Table kept its marks", table.found.Contains(new Vector2Int(16, 19)) && Game.S.hints.Contains("Q9") && Game.S.proofs.Count == 3);
			night.TurnPage();
			yield return new WaitForSeconds(0.6f);
			Check("the night goes on, the walker free", night.phase == Night.Phase.Night && GetComponent<FirstPersonWalker>().enabled);

			string[] hand = { "Sleep", "Healing", "Cleansing", "Night Vision", "Truth", "Luck", "Boldness", "Forgetting", "Protection", "Growth", "Strength" };
			int k = 0, guard = 0;
			while (night.phase == Night.Phase.Night && guard++ < 6)
			{
				int n = Game.S.night;
				foreach (var v in night.tonight)
				{
					if (v.caller.IsPedlar)
						continue;
					v.state = Night.State.AtDoor;      // they have all knocked
					if (k % 4 == 3)
						night.Answer(v, -1);
					else
					{
						Bottles.Add(hand[k % hand.Length], false, false);
						night.Answer(v, Bottles.List.Count - 1);
					}
					k++;
				}
				candle.Snuff();
				yield return new WaitForSeconds(1.4f);
				Debug.Log("NightDemo: dawn " + n + ": " + night.NotesText());
				Check("dawn " + n + " has a note for every caller", night.NoteCount >= night.tonight.FindAll(v => !v.caller.IsPedlar).Count + 1);
				yield return Shot("dawn" + n);
				night.TurnPage();
				yield return new WaitForSeconds(0.6f);
				if (night.phase == Night.Phase.Dusk)
				{
					Check("night " + Game.S.night + " has two or three callers", night.tonight.FindAll(v => !v.caller.IsPedlar).Count >= 2);
					night.TurnPage();
					yield return new WaitForSeconds(0.4f);
				}
			}
			yield return new WaitForSeconds(1.8f);
			Check("the chapter ends on its last page (the thaw, or the torches)", night.phase == Night.Phase.Epilogue || night.phase == Night.Phase.Over);
			Debug.Log("NightDemo: ended at " + night.phase + " after night " + Game.S.night + ", goodwill " + Game.S.goodwill + ", silver " + Game.S.silver + ", flags " + string.Join(",", Game.S.flags));
			yield return Shot("lastpage");
			// "begin again": a new life in the same house
			Bottles.Add("Sleep", false, false);
			pass = 2;
			firstFailures = failures;
			night.BeginAgain();
		}

		/// The third part: a new game after the last page keeps nothing of the old one.
		IEnumerator AfterBeginningAgain()
		{
			failures = firstFailures;
			yield return new WaitForSeconds(1.5f);
			var night = Night.Instance;
			var table = AlchemyTable.Instance;
			Check("beginning again starts the first night", night.phase == Night.Phase.Dusk && Game.S.night == 1 && Game.S.silver == Rules.StartSilver && Game.S.goodwill == Rules.StartGoodwill);
			Check("nothing is kept: no bottles, tokens, proofs, marks or flags",
				Bottles.List.Count == 0 && table.tokens.Count == 0 && Game.S.proofs.Count == 0 && table.found.Count == 0 && Game.S.flags.Count == 0 && Pouch.parts.Count == 0);
			night.TurnPage();
			yield return new WaitForSeconds(0.5f);
			// chalk: the player's own marks, kept by a save
			string mark = table.CycleChalk(new Vector2Int(16, 8));
			table.CycleChalk(new Vector2Int(3, 3));
			table.CycleChalk(new Vector2Int(3, 3));
			Check("chalk marks a square, and cycles", mark == "a tick" && Game.S.chalk.Contains("Q9:1") && Game.S.chalk.Contains("D4:2"));
			Debug.Log("NightDemo: " + (failures == 0 ? "all checks passed" : failures + " checks FAILED"));
			Debug.Log("NightDemo: finished");
			Application.Quit();
		}

		void Check(string what, bool ok)
		{
			if (!ok) failures++;
			Debug.Log("NightDemo: " + (ok ? "ok    " : "FAILED ") + what);
		}

		IEnumerator Shot(string name)
		{
			yield return new WaitForEndOfFrame();
			ScreenCapture.CaptureScreenshot(prefix + "_" + (++shots).ToString("00") + "_" + name + ".png");
			yield return new WaitForSeconds(0.35f);
		}
	}
}
