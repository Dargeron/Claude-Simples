// Glassware: almost clear, so the coloured contents show through; only its
// rim, where the glass turns away from you, prints as a thin ink line, with a
// paper glint now and then.
Shader "Simples/Print Glass"
{
	Properties
	{
		_Glow ("Unused", Float) = 0
	}
	SubShader
	{
		Tags { "RenderType" = "Transparent" "RenderPipeline" = "UniversalPipeline" "Queue" = "Transparent" }

		Pass
		{
			Name "ForwardLit"
			Tags { "LightMode" = "UniversalForward" }
			Blend SrcAlpha OneMinusSrcAlpha
			ZWrite Off
			Cull Back
			HLSLPROGRAM
			#pragma vertex Vert
			#pragma fragment Frag
			#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
			#include "PrintCommon.hlsl"

			CBUFFER_START(UnityPerMaterial)
				float _Glow;
			CBUFFER_END

			struct Attributes { float4 positionOS : POSITION; float3 normalOS : NORMAL; };
			struct Varyings { float4 positionCS : SV_POSITION; float3 positionWS : TEXCOORD0; float3 normalWS : TEXCOORD1; };

			Varyings Vert(Attributes v)
			{
				Varyings o;
				o.positionWS = TransformObjectToWorld(v.positionOS.xyz);
				o.positionCS = TransformWorldToHClip(o.positionWS);
				o.normalWS = TransformObjectToWorldNormal(v.normalOS);
				return o;
			}

			half4 Frag(Varyings i) : SV_Target
			{
				float3 v = normalize(GetWorldSpaceViewDir(i.positionWS));
				float3 n = normalize(i.normalWS);
				float facing = abs(dot(n, v));
				float rim = smoothstep(0.32, 0.18, facing);
				// a narrow paper glint down one side of the glass
				float glint = step(0.93, PrintNoise(float2(dot(n, float3(0.7, 0, 0.7)) * 6.0, i.positionWS.y * 2.0))) * step(0.5, facing);
				float3 c = lerp(_PrintPaper.rgb, _PrintInkIn.rgb, rim);
				float a = max(rim * 0.95, max(glint * 0.85, 0.06));
				return half4(lerp(c, _PrintPaper.rgb, glint), a);
			}
			ENDHLSL
		}
	}
}
