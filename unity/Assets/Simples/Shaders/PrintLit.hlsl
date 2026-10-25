// Vertex data and lighting shared by the printed surfaces (ink and living).
#ifndef SIMPLES_PRINT_LIT
#define SIMPLES_PRINT_LIT

#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"
#include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"
#include "PrintCommon.hlsl"

CBUFFER_START(UnityPerMaterial)
	float _Glow;
CBUFFER_END

struct Attributes
{
	float4 positionOS : POSITION;
	float3 normalOS : NORMAL;
	float4 color : COLOR;          // rgb albedo (sRGB) or living colour; a = class / 16
	float2 uv : TEXCOORD0;         // lines: metres across, along the grain
	float2 place : TEXCOORD1;      // x: 1 outside the house, 0 in it
};

struct Varyings
{
	float4 positionCS : SV_POSITION;
	float3 positionWS : TEXCOORD0;
	float3 normalWS : TEXCOORD1;
	float4 color : TEXCOORD2;
	float2 uv : TEXCOORD3;
	float outside : TEXCOORD4;
};

Varyings PrintVert(Attributes v)
{
	Varyings o;
	VertexPositionInputs p = GetVertexPositionInputs(v.positionOS.xyz);
	o.positionCS = p.positionCS;
	o.positionWS = p.positionWS;
	o.normalWS = TransformObjectToWorldNormal(v.normalOS);
	o.color = v.color;
	o.uv = v.uv;
	o.outside = v.place.x;
	return o;
}

// How brightly a point is lit, as a single value: the moon through the window,
// the fire, the lantern, the candles, and a little ambient. Colour is ignored:
// the print only knows light and dark.
float PrintLight(float3 positionWS, float3 normalWS)
{
	float3 n = normalize(normalWS);
	float lit = _PrintTone.w;
	float4 shadowCoord = TransformWorldToShadowCoord(positionWS);
	Light mainLight = GetMainLight(shadowCoord);
	lit += PrintLum(mainLight.color) * saturate(dot(n, mainLight.direction)) * mainLight.shadowAttenuation * mainLight.distanceAttenuation;
#if defined(_ADDITIONAL_LIGHTS)
	uint count = GetAdditionalLightsCount();
	for (uint i = 0u; i < count; ++i)
	{
		Light l = GetAdditionalLight(i, positionWS, half4(1, 1, 1, 1));
		// soft wrap, so firelight reaches round the edges of things
		float ndl = saturate(dot(n, l.direction) * 0.8 + 0.2);
		lit += PrintLum(l.color) * ndl * l.distanceAttenuation * l.shadowAttenuation;
	}
#endif
	return lit * _PrintTone.z;
}

#endif
