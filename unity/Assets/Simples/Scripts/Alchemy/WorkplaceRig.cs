using UnityEngine;
using UnityEngine.InputSystem.EnhancedTouch;

namespace Simples.Alchemy
{
	/// On the player: tells the workplaces and plants which camera and walker are
	/// the player's (statics don't survive in a saved scene), and keeps touches
	/// readable while the walker is switched off at a workplace.
	public class WorkplaceRig : MonoBehaviour
	{
		public Camera cam;
		public FirstPersonWalker walker;
		void Awake()
		{
			Workplace.Cam = cam;
			Workplace.Walker = walker;
			EnhancedTouchSupport.Enable();
		}
	}
}
