using System.Collections.Generic;
using UnityEngine;

namespace Simples.Alchemy
{
	/// The bench under the west window, as a garden: the rules of growing (docs/DIRECTION.md, "The garden").
	/// Each pot keeps its plant, how far it has grown, its vigour (the cuttings it bears a night) and how
	/// wet its soil is, in Game.S.pots, so it is saved at every dusk. The Pot components only show it.
	///
	/// At dawn (Night.Sleep) every plant grows by how it was kept that night:
	///   watered to its liking: +1 vigour; very dry or sodden: -1; cut bare: -1. Vigour 1 to Rules.VigourMax.
	///   at full vigour, kept well, it sets one seed.
	///   a sown pot comes up as a sprout at the next dawn, and bears at the one after, if its soil was not dry.
	/// Then the soil dries a little, and the plant bears as many cuttings as its vigour.
	public static class Garden
	{
		/// What stands in each pot on the first night: E.W.'s six plants, and four empty pots between them.
		public static readonly string[] Start = { "Mandrake", "", "Belladonna", "", "Wolfsbane", "", "Vervain", "", "Yarrow", "Fern" };
		public const int Sown = 0, Sprout = 1, Bearing = 2;

		/// How wet each plant wants its soil, from 0 (dust) to 1 (standing water). E.W.'s book says it in words.
		public static float Liking(string plant)
		{
			switch (plant)
			{
				case "Mandrake": case "Yarrow": case "Henbane": case "Rue": return Rules.LikesDry;
				case "Fern": case "Wolfsbane": return Rules.LikesWet;
				default: return Rules.LikesMoist;
			}
		}

		public static string LikingWord(string plant)
		{
			float l = Liking(plant);
			return l <= Rules.LikesDry ? "dry" : l >= Rules.LikesWet ? "wet" : "moist";
		}

		public enum Mood { Content, Thirsty, Parched, Wet, Sodden }

		public static Mood MoodOf(PotSave p)
		{
			float d = p.wet - Liking(p.plant);
			if (Mathf.Abs(d) <= Rules.WetTolerance) return Mood.Content;
			if (d < 0) return d < -Rules.WetFar ? Mood.Parched : Mood.Thirsty;
			return d > Rules.WetFar ? Mood.Sodden : Mood.Wet;
		}

		public static string MoodWords(PotSave p)
		{
			switch (MoodOf(p))
			{
				case Mood.Content: return "It looks well.";
				case Mood.Thirsty: return "Its leaves hang: the soil is drier than it likes.";
				case Mood.Parched: return "It droops, and the soil is cracked: it is parched.";
				case Mood.Wet: return "Its lower leaves are yellowing: the soil is wetter than it likes.";
				default: return "Its leaves are yellow and the saucer is full: it is drowning.";
			}
		}

		static PotSave Fresh(int i)
		{
			string plant = i < Start.Length ? Start[i] : "";
			var p = new PotSave { plant = plant, stage = plant == "" ? Sown : Bearing, vigour = Rules.VigourStart };
			p.wet = plant == "" ? 0.35f : Liking(plant);
			p.parts = plant == "" ? 0 : p.vigour;
			return p;
		}

		/// Make sure the save has every pot (a new game, or a save from before the garden).
		public static void Ensure()
		{
			var pots = Game.S.pots;
			while (pots.Count < Start.Length)
				pots.Add(Fresh(pots.Count));
		}

		public static PotSave Pot(int i)
		{
			Ensure();
			return Game.S.pots[i];
		}

		public static bool Empty(PotSave p) => string.IsNullOrEmpty(p.plant);

		/// A die for pot i: the dawn's dice spread over the pots so they don't all fall alike.
		static float Roll(float dice, int i) => Mathf.Repeat(dice + i * 0.6180339f, 1f) * (dice <= 0f ? 0f : 1f);

		/// The day between two nights. Returns what a gardener would notice, for the dawn page.
		public static string Grow() => Grow(TestDice ?? Random.value);

		/// For the bots: the dawn's dice (0: whatever can happen, does).
		public static float? TestDice;

		/// The same, with the dice given (the bots pass 0 so that what can happen does).
		public static string Grow(float dice)
		{
			Ensure();
			var news = new List<string>();
			var pots = Game.S.pots;
			// greenfly first: they cross to neighbours from last night's colonies
			var spread = new bool[pots.Count];
			for (int i = 0; i < pots.Count; i++)
				if (pots[i].aphids > 0)
					foreach (int j in new[] { i - 1, i + 1 })
						if (j >= 0 && j < pots.Count && !Empty(pots[j]) && pots[j].stage == Bearing && pots[j].aphids == 0 && Roll(dice, i * 7 + j) < Rules.AphidSpread)
							spread[j] = true;
			for (int i = 0; i < pots.Count; i++)
			{
				var p = pots[i];
				if (Empty(p))
					continue;
				if (p.stage < Bearing)
				{
					if (p.wet >= Rules.SproutWet)
					{
						p.stage++;
						if (p.stage == Bearing)
						{
							p.vigour = Rules.VigourNew;
							news.Add("the " + p.plant + " you sowed is grown, and will bear tonight");
						}
						else
							news.Add("the " + p.plant + " seed has come up");
					}
					else
						news.Add(p.stage == Sown ? "the " + p.plant + " seed lay in dry soil and did not stir" : "the " + p.plant + " sprout stood in dry soil and did not grow");
				}
				else
				{
					var mood = MoodOf(p);
					bool stripped = p.parts <= 0;
					int delta = (mood == Mood.Content ? 1 + (p.fed ? Rules.FedBonus : 0) : mood == Mood.Parched || mood == Mood.Sodden ? -1 : 0) + (stripped ? -1 : 0);
					// greenfly: any stop it growing; two colonies or more weaken it; they multiply
					if (p.aphids > 0)
					{
						delta = Mathf.Min(delta, 0) - (p.aphids >= 2 ? 1 : 0);
						news.Add("greenfly feed on the " + p.plant);
						p.aphids = Mathf.Min(Rules.AphidMax, p.aphids + 1);
					}
					else if (spread[i] || ((mood == Mood.Parched || mood == Mood.Sodden || stripped) && Roll(dice, i) < Rules.AphidCatch))
					{
						p.aphids = 1;
						news.Add("greenfly have found the " + p.plant + (spread[i] ? ", from its neighbour" : ", weak as it was"));
					}
					int was = p.vigour;
					p.vigour = Mathf.Clamp(p.vigour + delta, 1, Rules.VigourMax);
					if (p.vigour > was)
						news.Add("the " + p.plant + (p.vigour >= was + 2 ? " throve on the ash" : " grew stronger"));
					else if (p.vigour < was)
						news.Add("the " + p.plant + " weakened" + (mood == Mood.Parched ? " (it was parched)" : mood == Mood.Sodden ? " (it was drowning)" : stripped ? " (it was cut bare)" : ""));
					if (p.vigour >= Rules.VigourMax && mood == Mood.Content && !stripped && p.aphids == 0 && !p.seed)
					{
						p.seed = true;
						news.Add("the " + p.plant + " set seed; it lies in the saucer");
					}
				}
				p.wet = Mathf.Max(0f, Mathf.Min(1f, p.wet) - Rules.DryPerDay);
				p.fed = false;
				p.parts = p.stage == Bearing ? p.vigour : 0;
			}
			if (news.Count == 0)
				return "";
			string s = string.Join("; ", news) + ".";
			return char.ToUpper(s[0]) + s.Substring(1);
		}
	}
}
