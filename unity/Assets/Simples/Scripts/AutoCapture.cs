using System.Collections;
using UnityEngine;

namespace Simples
{
	/// For testing builds without a person at the keyboard: run the game with
	/// -autocapture <file.png> and it takes one screenshot after a few seconds
	/// and quits.
	public class AutoCapture : MonoBehaviour
	{
		IEnumerator Start()
		{
			string path = null;
			string[] a = System.Environment.GetCommandLineArgs();
			for (int i = 0; i < a.Length - 1; i++)
				if (a[i] == "-autocapture")
					path = a[i + 1];
			if (path == null)
				yield break;
			yield return new WaitForSeconds(4f);
			ScreenCapture.CaptureScreenshot(path);
			yield return new WaitForSeconds(1f);
			Application.Quit();
		}
	}
}
