using UnityEngine;

namespace Simples
{
	/// The print's palette and settings, fed to every Simples shader. Colours are
	/// given in sRGB (as an artist picks them) and sent to the GPU in linear.
	[ExecuteAlways]
	public class PrintGlobals : MonoBehaviour
	{
		[Header("Inks")]
		public Color paper = new Color32(241, 234, 217, 255);
		[Tooltip("Outdoors: the snow, the pines, the sky")]
		public Color ink = new Color32(30, 36, 72, 255);
		[Tooltip("Indoors: everything in the house (bistre, chosen 25 Oct 2026)")]
		public Color inkInside = new Color32(54, 39, 29, 255);
		public Color amber = new Color32(236, 150, 52, 255);

		[Header("Tone")]
		[Tooltip("Lit tone below this prints as solid ink")]
		public float solidBelow = 0.06f;
		[Tooltip("Lit tone above this prints as bare paper")]
		public float paperAbove = 0.45f;
		[Tooltip("2.0 and paper above 0.45 (10 Nov 2026): in the big Lab, lit walls print as calm paper and shadow as solid ink, with hatching only between. At 1.3 / 0.55 the whole room was grey hatching.")]
		public float exposure = 2.0f;
		public float ambient = 0.035f;

		[Header("Lines")]
		[Tooltip("Pixels between carved lines on screen")]
		public float linePixels = 8.5f;
		public float wobble = 0.22f;
		[Range(0, 0.5f)] public float chatter = 0.22f;

		[Header("Sky")]
		public Transform moon;

		static readonly int Paper = Shader.PropertyToID("_PrintPaper");
		static readonly int Ink = Shader.PropertyToID("_PrintInk");
		static readonly int InkIn = Shader.PropertyToID("_PrintInkIn");
		static readonly int Amber = Shader.PropertyToID("_PrintAmber");
		static readonly int Tone = Shader.PropertyToID("_PrintTone");
		static readonly int Lines = Shader.PropertyToID("_PrintLines");
		static readonly int MoonDir = Shader.PropertyToID("_MoonDir");

		void OnEnable() => Apply();
		void OnValidate() => Apply();
		void Update() => Apply();

		public void Apply()
		{
			Shader.SetGlobalVector(Paper, Lin(paper));
			Shader.SetGlobalVector(Ink, Lin(ink));
			Shader.SetGlobalVector(InkIn, Lin(inkInside));
			Shader.SetGlobalVector(Amber, Lin(amber));
			Shader.SetGlobalVector(Tone, new Vector4(solidBelow, paperAbove, exposure, ambient));
			Shader.SetGlobalVector(Lines, new Vector4(linePixels, wobble, chatter, 0));
			Vector3 from = Camera.main != null ? Camera.main.transform.position : Vector3.zero;
			Vector3 dir = moon != null ? (moon.position - from).normalized : new Vector3(0, 0.3f, 1).normalized;
			Shader.SetGlobalVector(MoonDir, dir);
		}

		static Vector4 Lin(Color c) => new Vector4(Mathf.GammaToLinearSpace(c.r), Mathf.GammaToLinearSpace(c.g), Mathf.GammaToLinearSpace(c.b), 1);
	}
}
