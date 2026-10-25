using UnityEngine;

namespace Simples
{
	/// On a phone or tablet, draw about 1080 lines and let the screen scale them
	/// up. The carved lines are spaced in pixels, so on a sharp tablet screen they
	/// would print hair-thin; this keeps them the size they are on a PC monitor,
	/// and spares the GPU a few million pixels.
	static class MobileResolution
	{
		const int Lines = 1080;

		[RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
		static void Apply()
		{
			if (!Application.isMobilePlatform)
				return;
			int w = Screen.width, h = Screen.height;
			int shortSide = Mathf.Min(w, h);
			if (shortSide <= Lines)
				return;
			float s = (float)Lines / shortSide;
			Screen.SetResolution(Mathf.RoundToInt(w * s), Mathf.RoundToInt(h * s), FullScreenMode.FullScreenWindow);
		}
	}
}
