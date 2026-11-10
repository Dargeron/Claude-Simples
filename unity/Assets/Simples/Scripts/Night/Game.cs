using System;
using System.Collections.Generic;
using System.IO;
using UnityEngine;

namespace Simples
{
	/// The numbers the game is tuned by, in one place (docs/DIRECTION.md says why).
	public static class Rules
	{
		public const int LastNight = 5;            // the chapter's last night; the epilogue follows its dawn
		// the garden (Alchemy/Garden.cs): a plant bears as many cuttings a night as its vigour
		public const int VigourStart = 3;          // E.W.'s six plants, on the first night
		public const int VigourNew = 2;            // a plant grown from seed, when it first bears
		public const int VigourMax = 5;            // ...and at most; at full vigour, kept well, it sets seed
		public const float LikesDry = 0.3f, LikesMoist = 0.55f, LikesWet = 0.8f;   // how wet each plant wants its soil (0 dust, 1 standing water)
		public const float WetTolerance = 0.15f;   // this near its liking, a plant is content: +1 vigour at dawn
		public const float WetFar = 0.45f;         // this far off, it suffers: -1 vigour (one forgotten night only makes a plant thirsty)
		public const float DryPerDay = 0.35f;      // the soil dries this much between nights
		public const float SproutWet = 0.12f;      // a sown seed comes up at dawn only if its soil is at least this wet
		public const float PourPerSecond = 0.3f;   // the can wets a pot this fast...
		public const float CanPerSecond = 0.2f;    // ...and empties this fast (a full can is five seconds of pouring)
		public const int FedBonus = 1;
		public const float AphidCatch = 0.5f;      // a plant that suffered (parched, drowned, cut bare) catches greenfly at dawn this often
		public const float AphidSpread = 0.35f;    // greenfly cross to a neighbouring pot this often each dawn
		public const int AphidMax = 3;             // colonies on one plant; two or more cost it a vigour each dawn
		public const float AphidPick = 1.2f;       // seconds of holding E to pick one colony off             // a plant watered with ash-water, and kept to its liking, gains this much more at dawn
		public const int CandleNotches = 14;       // the night's length: the candle burns one notch per...
		public const int StationCost = 1;          // ...attempt at a path's station,
		public const int BrewCost = 1;             // ...and brew at the cauldron
		public const int KnockEvery = 3;           // the second caller knocks when 3 notches are burnt, the third at 6
		public const int StartSilver = 4;
		public const int StartGoodwill = 5;        // at 0 the torches come
		public const int MaxGoodwill = 8;
		public const int Tithe = 5;                // silver the bailiff's man collects...
		public static readonly int[] TitheDawns = { 3 };   // ...at the dawn after these nights
		public const int IncensePrice = 2;
		public const int StartIncense = 1;
		public const int ShelfBottles = 12;        // what the dresser holds
	}

	[Serializable] public class BottleSave { public string potion; public bool unknown; }
	[Serializable] public class TokenSave { public string plant, path; public bool doubled, onPlate; }
	[Serializable] public class PouchSave { public string plant; public int count; }
	[Serializable] public class AnswerSave { public string caller, given; }     // given: a potion's name, or "none"
	/// A pot on the bench (Alchemy/Garden.cs). plant "" is an empty pot; stage 0 sown, 1 sprout, 2 bearing.
	[Serializable] public class PotSave { public string plant = ""; public int stage, vigour, parts, aphids; public float wet; public bool seed, fed; }

	/// Everything a saved game holds. It is written at every dusk (and after the title), so
	/// "wake at the last dusk" and Continue both start a night afresh.
	[Serializable]
	public class SaveData
	{
		public int version = 1;
		public int night = 1;
		public int silver = Rules.StartSilver, goodwill = Rules.StartGoodwill, reputation;
		public int incense = Rules.StartIncense;
		public bool trigon;                                   // the instrument that finds a brew's point in one move
		public List<string> flags = new List<string>();
		public List<string> found = new List<string>();       // squares brewed, like "O19": enamelled on the Table
		public List<string> hints = new List<string>();       // squares where lore or incense says a potion lies
		public List<string> misses = new List<string>();      // squares where incense found nothing in its nine
		public List<string> chalk = new List<string>();       // the player's own marks, "Q9:1" (1 tick, 2 query, 3 cross)
		public List<string> proofs = new List<string>();      // Ingredients made at least once, "Wolfsbane|Calcination"
		public List<TokenSave> tokens = new List<TokenSave>();
		public List<PouchSave> pouch = new List<PouchSave>();
		public List<BottleSave> bottles = new List<BottleSave>();
		public List<AnswerSave> answers = new List<AnswerSave>();   // every caller so far and what they were given
		public List<string> seeds = new List<string>();       // seed bought from the pedlar (each kind once)
		public List<string> seedsHeld = new List<string>();   // seed in the pouch, not yet sown
		public List<PotSave> pots = new List<PotSave>();      // the bench's ten pots
		public float can = 1f;                                // water in the watering can, 0 to 1
		public bool canFed;                                   // ash stirred into the can's water: it feeds what it waters
		public int ash;                                       // pinches of ash from the furnace, in the pouch
		public int deaths;                                    // how many times the torches came (kept across "begin again")
	}

	/// The game's state, and saving it. Static, so every script reads the same night.
	public static class Game
	{
		public static SaveData S = new SaveData();
		public static int candle = Rules.CandleNotches;      // notches left tonight
		public static event Action Changed;                   // silver, bottles, candle...: anything the HUD shows

		public static string SavePath
		{
			get
			{
				string env = Environment.GetEnvironmentVariable("SIMPLES_SAVE");
				return string.IsNullOrEmpty(env) ? Path.Combine(Application.persistentDataPath, "save.json") : env;
			}
		}

		public static bool HasSave => File.Exists(SavePath);
		public static bool Has(string flag) => S.flags.Contains(flag);
		public static void Set(string flag) { if (!string.IsNullOrEmpty(flag) && !S.flags.Contains(flag)) S.flags.Add(flag); }
		public static bool Meets(string[] requires, string[] forbids)
		{
			if (requires != null)
				foreach (var f in requires)
					if (!Has(f)) return false;
			if (forbids != null)
				foreach (var f in forbids)
					if (Has(f)) return false;
			return true;
		}

		/// Cuttings each plant bears tonight.

		public static void Touch() => Changed?.Invoke();

		public static void NewGame()
		{
			int deaths = S != null ? S.deaths : 0;
			S = new SaveData { deaths = deaths };
			candle = Rules.CandleNotches;
			Touch();
		}

		public static void Save()
		{
			try
			{
				string tmp = SavePath + ".tmp";
				File.WriteAllText(tmp, JsonUtility.ToJson(S, true));
				if (File.Exists(SavePath))
					File.Delete(SavePath);
				File.Move(tmp, SavePath);
			}
			catch (Exception e) { Debug.LogWarning("Game: could not save: " + e.Message); }
		}

		public static bool Load()
		{
			try
			{
				if (!File.Exists(SavePath))
					return false;
				var d = JsonUtility.FromJson<SaveData>(File.ReadAllText(SavePath));
				if (d == null)
					return false;
				S = d;
				candle = Rules.CandleNotches;
				Touch();
				return true;
			}
			catch (Exception e)
			{
				Debug.LogWarning("Game: could not load: " + e.Message);
				return false;
			}
		}

		public static void DeleteSave()
		{
			try { if (File.Exists(SavePath)) File.Delete(SavePath); } catch (Exception) { }
		}

		/// Burn the night candle. False if there isn't enough of it left.
		public static bool Burn(int notches)
		{
			if (candle < notches)
				return false;
			candle -= notches;
			if (candle == 0)
				Alchemy.Pouch.News("The candle has burnt out. Nothing more can be made tonight: snuff it by the door, and sleep.");
			Touch();
			return true;
		}

		// ---------------------------------------------------------------- squares as text ("O19")

		public static string Sq(Vector2Int sq) => Alchemy.AlchemyData.Columns[sq.x].ToString() + (sq.y + 1);
		public static bool TrySq(string s, out Vector2Int sq)
		{
			sq = default;
			if (string.IsNullOrEmpty(s) || s.Length < 2)
				return false;
			int col = Alchemy.AlchemyData.Columns.IndexOf(char.ToUpperInvariant(s[0]));
			if (col < 0 || !int.TryParse(s.Substring(1).Trim('·', ' '), out int row))
				return false;
			sq = new Vector2Int(col, row - 1);
			return Alchemy.AlchemyData.OnGrid(sq);
		}
	}
}
