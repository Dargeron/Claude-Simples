using System;
using System.Collections.Generic;
using UnityEngine;
using Simples.Alchemy;

namespace Simples
{
	// The people at the door, as written in Data/Callers/callers_*.json (docs/WRITING_CALLERS.md).

	/// How a caller looks at the hatch. body is optional (cloak, robe, dress, coat, small); without it the figure's
	/// clothes follow from the head and height (CallerFigure.BodyFor).
	[Serializable] public class Look { public float height = 1f, girth = 1f, stoop; public string head = "hood", carries = "none", body; }

	[Serializable]
	public class Ending
	{
		public string[] when;
		public string text;
		public int silver, goodwill, reputation;
		public string[] sets;
		public string lore;      // a square, like "R6": its hidden potion is marked on the Table
		public bool over;        // the game ends at this dawn (use sparingly)
	}

	[Serializable] public class Ware { public string item; public int price, stock; public string text; }

	[Serializable]
	public class Caller
	{
		public string id, name, kind, asks;
		public int night, order;
		public string[] requires, forbids, says;
		public Look look;
		public Ending[] endings;
		public Ware[] wares;     // a pedlar's
		public string[] truth;   // what they say after a cup of Truth (Data/Callers/callers_truths.json)
		public bool IsPedlar => kind == "pedlar";
	}

	[Serializable] public class News { public int night; public string[] requires, forbids; public string text; }
	[Serializable] class Truth { public string id; public string[] says; }
	[Serializable] class CallerFile { public Caller[] callers; public News[] news; public News[] epilogue; public Truth[] truths; }

	public static class Callers
	{
		public static readonly List<Caller> All = new List<Caller>();
		public static readonly List<News> AllNews = new List<News>();
		public static readonly List<News> Epilogue = new List<News>();

		public static void Load(TextAsset[] files)
		{
			All.Clear();
			AllNews.Clear();
			Epilogue.Clear();
			if (files == null)
				return;
			var truths = new List<Truth>();
			foreach (var f in files)
			{
				if (f == null)
					continue;
				try
				{
					var d = JsonUtility.FromJson<CallerFile>(f.text);
					if (d.callers != null) All.AddRange(d.callers);
					if (d.news != null) AllNews.AddRange(d.news);
					if (d.epilogue != null) Epilogue.AddRange(d.epilogue);
					if (d.truths != null) truths.AddRange(d.truths);
				}
				catch (Exception e) { Debug.LogError("Callers: " + f.name + " is not valid: " + e.Message); }
			}
			// what each says under Truth is kept apart from the stories, by id
			foreach (var t in truths)
			{
				var c = All.Find(x => x.id == t.id);
				if (c != null)
					c.truth = t.says;
			}
		}

		/// Who knocks on a night, in order, as the flags stand.
		public static List<Caller> For(int night)
		{
			var list = All.FindAll(c => c.night == night && Game.Meets(c.requires, c.forbids));
			list.Sort((a, b) => a.order != b.order ? a.order.CompareTo(b.order) : string.CompareOrdinal(a.id, b.id));
			// one caller to a slot: if the writers left two open, the first id wins
			var seen = new HashSet<int>();
			list.RemoveAll(c => !c.IsPedlar && !seen.Add(c.order));
			return list;
		}

		/// The ending for a bottle (null: the door was shut, or dawn came with no answer).
		public static Ending Match(Caller c, AlchemyData.Potion p)
		{
			if (c.endings == null)
				return null;
			foreach (var e in c.endings)
			{
				if (e.when == null)
					continue;
				foreach (var w in e.when)
				{
					if (p == null)
					{
						if (w == "none") return e;
						continue;
					}
					if (w == p.name || w == "any" || (w == "great" && p.ring == 2) || (w.StartsWith("branch:") && w.Substring(7) == p.branch))
						return e;
				}
			}
			return null;
		}
	}
}
