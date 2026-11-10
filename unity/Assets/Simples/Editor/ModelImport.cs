using UnityEditor;

namespace Simples.EditorTools
{
	/// Import settings for meshes exported by tools/blender/unity: keep the
	/// vertex colours and line UVs, use the file's normals, no materials.
	/// Models under Resources/Models (the apparatus and the plants, placed by code) stay readable,
	/// because the game repaints their vertex colours (a drooping leaf, a glowing crucible).
	public class ModelImport : AssetPostprocessor
	{
		void OnPreprocessModel()
		{
			bool placedByCode = assetPath.StartsWith("Assets/Simples/Resources/Models/");
			if (!assetPath.StartsWith("Assets/Simples/Models/") && !placedByCode)
				return;
			var mi = (ModelImporter)assetImporter;
			mi.globalScale = 1f;
			mi.useFileScale = true;
			mi.importNormals = ModelImporterNormals.Import;
			mi.importTangents = ModelImporterTangents.None;
			mi.importBlendShapes = false;
			mi.importCameras = false;
			mi.importLights = false;
			mi.importAnimation = false;
			mi.animationType = ModelImporterAnimationType.None;
			mi.materialImportMode = ModelImporterMaterialImportMode.None;
			mi.meshCompression = ModelImporterMeshCompression.Off;
			mi.isReadable = placedByCode;
			mi.generateSecondaryUV = false;
			mi.indexFormat = ModelImporterIndexFormat.Auto;
		}
	}
}
