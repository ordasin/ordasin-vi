// Fondo realista de ORDASIN VI: cielo, nubes, ciudad y mar. Se compila con compila-mar.py (ps_3_0) a mar.ps
sampler2D S0 : register(s0); sampler2D Olas : register(s1); sampler2D Ciudad : register(s2); sampler2D Luces : register(s3);
float4 Tie : register(c0);   // tiempo, aspecto, camara x, camara y
float4 Sol : register(c1);   // x, y en pantalla; tamano; brillo
float4 cSol : register(c2);  // color de la luz; a = halo
float4 cZen : register(c3);  // cielo arriba; a = estrellas
float4 cHor : register(c4);  // cielo en el horizonte; a = cantidad de nubes
float4 cLuz : register(c5);  // nube al sol; a = luces de la ciudad
float4 cSom : register(c6);  // nube en sombra; a = luna
float4 cAgua : register(c7); // agua; a = exposicion
float4 cCiu : register(c8);  // tinte de la ciudad; a = bruma
#ifdef TORMENTA
float4 Tor : register(c9);   // resplandor, x del rayo, semilla, trazo del rayo
#endif
#define FO 1.05
#define HZ 0.639
float3 tx(float2 p) { return tex2Dlod(Olas, float4((frac(p) * 512 + 1) / 514, 0, 0)).rgb; }
float ruido(float2 p) { return frac(sin(dot(p, float2(12.9898, 78.233))) * 43758.5453); }
float3 dirSol() { return normalize(float3(Sol.x, Sol.y, FO)); }
float3 cieloBase(float3 d, float3 s) {
    float y = saturate(d.y); float3 c = lerp(cHor.rgb, cZen.rgb, 1 - pow(1 - y, 3.2));
    float a = saturate(dot(d, s)); c += cSol.rgb * cSol.a * (pow(a, 6) * .10 + pow(a, 48) * .22 + pow(a, 420) * .55); return c; }
float dens(float2 p) { float a = tx(p * .31).b, b = tx(p * 1.13 + .37).b, c = tx(p * 3.7 + .11).b; return a * .58 + b * .29 + c * .13; }
float4 nubes(float3 d, float3 s, float gr) {
    float2 q = d.xz / (d.y + .20) * 1.25, v = float2(Tie.x * .0035, Tie.x * .0016), ds = normalize(s.xz) * .05; float4 r = 0; float umb = 1 - cHor.a;
    for (int i = 0; i < 9; i++) { float h = (i + gr) / 9; float2 p = q * (.30 + .016 * h) + v; float k = dens(p) - umb - h * h * .13 - (1 - h) * .015;
        float a = saturate(k * 7.5); float som = saturate((dens(p + ds * (1 - h * .5)) - umb - h * .08) * 4.2);
        float3 c = lerp(cLuz.rgb, cSom.rgb, saturate(som * .85 + (1 - h) * .28)); c += cSol.rgb * pow(saturate(dot(d, s)), 14) * (1 - a) * .9; a *= .40; r.rgb += c * a * (1 - r.a); r.a += a * (1 - r.a); }
    float lej = smoothstep(.015, .20, d.y); r.a = saturate(r.a * 1.25); return float4(r.rgb * 1.25, r.a) * lej; }
float4 ciudad(float2 p) { float2 c = float2(.5 + (p.x + Tie.z * .25) / 1.96, 1 - p.y / .245); float4 r = 0; if (c.y > 0 && c.y < 1 && c.x > 0 && c.x < 1) { float4 t = tex2Dlod(Ciudad, float4(c, 0, 0)); float3 l = tex2Dlod(Luces, float4(c, 0, 0)).rgb; t.rgb = t.rgb * t.rgb * cCiu.rgb; t.rgb = lerp(t.rgb, cHor.rgb * t.a, cCiu.a * (.55 + .45 * c.y)); r = float4(t.rgb + l * l * cLuz.a, t.a); } return r; }
float3 luna(float2 p, float3 c) { float2 k = (p - Sol.xy) / Sol.z; float r2 = dot(k, k); float m = smoothstep(1.02, .97, r2); float t = tx(k * .16 + .4).b * .7 + tx(k * .45 + .1).b * .3; return lerp(c, float3(1, .97, .90) * (.55 + .9 * smoothstep(.25, .7, t)) * 1.5 * (.75 + .25 * sqrt(saturate(1 - r2))), m); }
float3 tono(float3 c) { c *= cAgua.a; c = c * (2.51 * c + .03) / (c * (2.43 * c + .59) + .14); return pow(saturate(c), 1 / 2.2); }
#ifdef TORMENTA
// Una capa de lluvia: columnas finas que caen, cada una a su aire
float lluvia(float2 p, float e, float v, float s) { p.x += p.y * .13; p *= float2(e, e * .050); float k = floor(p.x); p.y += Tie.x * v + ruido(float2(k, s)) * 19; float h = ruido(float2(k, floor(p.y) + s)); float2 f = frac(p); float a = saturate(1 - abs(f.x - .5) * 3.2); return step(.55, h) * a * a * smoothstep(0, .15, f.y) * smoothstep(1, .35, f.y); }
float rayo(float2 p) { float x = Tor.y + (tx(float2(p.y * .13 + Tor.z, Tor.z)).b - .5) * .40 + (tx(float2(p.y * .55, Tor.z + .3)).b - .5) * .085 + (tx(float2(p.y * 1.9, Tor.z + .8)).b - .5) * .018; float d = abs(p.x - x); float x2 = x + (.30 - p.y) * .55 * step(p.y, .30) + (tx(float2(p.y * .6, Tor.z + .6)).b - .5) * .07 * step(p.y, .30); float d2 = abs(p.x - x2);
    return (.0016 / (d + .0009) + .00006 / (d * d + .0004)) + step(p.y, .30) * smoothstep(.10, .22, p.y) * .0006 / (d2 + .0009); }
#endif
float4 main(float2 uv : TEXCOORD) : COLOR {
    float T = Tie.x; float2 p = float2((uv.x - .5) * Tie.y, HZ + Tie.w - uv.y); float gr = ruido(uv * 917.3); float3 d = normalize(float3(p.x + Tie.z * .1, p.y, FO)), s = dirSol(), c;
    if (p.y > 0) {
        c = cieloBase(d, s);
        float2 e = floor(p * 330), f = frac(p * 330) - .5; float h = ruido(e); c += cZen.a * step(.9965, h) * smoothstep(.45, .05, length(f)) * (.35 + .65 * abs(sin(T * (1 + h * 7000 % 2) + h * 9000))) * saturate(p.y * 4) * (.3 + frac(h * 7919));
        float2 k = p - Sol.xy; if (cSom.a > .5) c = luna(p, c); else c += cSol.rgb * Sol.w * smoothstep(Sol.z, Sol.z * .82, length(k));
        float4 n = nubes(d, s, gr); 
#ifdef TORMENTA
        float cer = 1 / (1 + 5 * dot(p - float2(Tor.y, .42), p - float2(Tor.y, .42))); n.rgb += float3(.50, .60, .85) * n.a * Tor.x * cer * (.25 + 1.2 * saturate(n.g * 6)); c = c * (1 - n.a) + n.rgb; c += float3(.62, .74, 1) * rayo(p) * Tor.w * smoothstep(.56, .40, p.y);
#else
        c = c * (1 - n.a) + n.rgb;
#endif
       
        float4 z = ciudad(p); c = c * (1 - z.a) + z.rgb; }
    else {
        float t = .62 / max(-d.y, .0016); float2 g = float2(d.x, d.z) * t; g.x += Tie.z * .6; float lj = 1 / (1 + t * .045), m2 = 1 / (1 + t * .16);
        float2 w = (tx(g * .021 + T * float2(.0021, -.0052)).rg - .5) * 1.0;
        w += (tx(g * .063 + float2(.3, .7) + T * float2(-.0060, -.0125)).rg - .5) * 1.05 * (.35 + .65 * lj);
        w += (tx(g.yx * .19 + T * float2(-.026, .011)).gr - .5) * .85 * lj; w += (tx(g * .57 + T * float2(.031, -.060)).rg - .5) * .60 * m2;
        
#ifdef TORMENTA
        w *= 1.35; w += (tx(g * 1.9 + T * float2(.31, -.23)).rg - .5) * 1.1 * m2;
#endif
        w *= .34; float3 N = normalize(float3(-w.x, 1, -w.y)); float co = saturate(dot(-d, N)); float F = .02 + .98 * pow(1 - co, 5); F *= .62 + .38 * m2;
        float3 r = reflect(d, N); r.y = abs(r.y) + .004; r = normalize(r);
        float3 q = cieloBase(r, s) - cSol.rgb * cSol.a * pow(saturate(dot(r, s)), 420) * .5; float2 u = r.xz / (r.y + .20) * 1.25; float nb = saturate((dens(u * .32 + T * float2(.0035, .0016)) - 1 + cHor.a) * 5) * smoothstep(.02, .25, r.y); q = lerp(q, lerp(cLuz.rgb, cSom.rgb, .45), nb * .75);
        float2 rp = r.xy / max(r.z, .05) * FO; float3 lc = 0; float ta = 0; for (int i = 0; i < 4; i++) { float4 z = ciudad(float2(rp.x, rp.y * (.35 + .45 * i))); lc += z.rgb; ta += z.a; } q = q * (1 - ta * .25) + lc * .25;
        
#ifdef TORMENTA
        q += float3(.50, .62, .90) * Tor.x * (.10 + .55 * exp(-abs(rp.x - Tor.y) * 5) + 1.5 * exp(-abs(rp.x - Tor.y) * 34));
#endif
        float bri = saturate(dot(r, s)); float3 esp = cSol.rgb * Sol.w * (pow(bri, 900) * 1.3 + pow(bri, 130) * .12);
        float alt = saturate(.5 + w.y * 3.2 + w.x); float3 agua = cAgua.rgb * (.55 + .9 * alt * m2 + .25 * lj); c = lerp(agua, q, F) + esp * (.25 + .75 * F);
        c = lerp(c, cHor.rgb * .92, cCiu.a * .55 * saturate(1 - 26 * -p.y)); }
    
#ifdef TORMENTA
    float ll = lluvia(p, 95, 2.6, 3) * .42 + lluvia(p + .37, 190, 2.0, 7) * .34; c += ll * (cHor.rgb * .75 + .009 + Tor.x * float3(.16, .19, .26)); c = lerp(c, cHor.rgb * .8, .16 * exp(-abs(p.y) * 9));
#endif
    float2 vg = uv - .5; c *= 1 - dot(vg, vg) * .55; c = tono(c); c += (gr - .5) / 200; return float4(c, 1); }
