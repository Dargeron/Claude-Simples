using UnityEditor;

namespace Simples.EditorTools
{
	/// Import settings for meshes exported by tools/blender/unity: keep the
	/// vertex colours and line UVs, use the file's normals, no materials.
	public class ModelImport : AssetPostprocessor
	{
		void OnPreprocessModel()
		{
			if (!assetPath.StartsWith("Assets/Simples/Models/"))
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
			mi.isReadable = false;
			mi.generateSecondaryUV = false;
			mi.indexFormat = ModelImporterIndexFormat.Auto;
		}
	}
}
