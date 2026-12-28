#!/usr/bin/env python3
"""Build zero-dependency single-file index.html by embedding ../02_input_assets/molecules_data.json."""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
DATA = (HERE.parent / "02_input_assets" / "molecules_data.json").read_text(encoding="utf-8")

HTML = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>HELIX-B — Molecular Atelier</title>
<style>
  :root {
    --ink: #1e1d1a;
    --ink-soft: rgba(30, 29, 26, 0.62);
    --ink-faint: rgba(30, 29, 26, 0.36);
    --accent: #a66a2e;
    --accent-teal: #1d6f72;
    --glass: rgba(248, 245, 239, 0.68);
    --glass-border: rgba(30, 29, 26, 0.12);
    --chip-active: #1e1d1a;
    --chip-active-ink: #f7f4ee;
  }
  body.stage-obsidian {
    --ink: #f2efe9;
    --ink-soft: rgba(242, 239, 233, 0.64);
    --ink-faint: rgba(242, 239, 233, 0.38);
    --accent: #e4a35a;
    --accent-teal: #58c2c7;
    --glass: rgba(26, 29, 34, 0.62);
    --glass-border: rgba(242, 239, 233, 0.14);
    --chip-active: #f2efe9;
    --chip-active-ink: #15171b;
  }
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 100%; height: 100%; overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Inter, Arial, sans-serif;
    background: #ded8cc;
    color: var(--ink);
    -webkit-font-smoothing: antialiased;
    user-select: none;
  }
  #gl { position: fixed; inset: 0; width: 100%; height: 100%; display: block; cursor: grab; touch-action: none; }
  #gl:active { cursor: grabbing; }
  #overlay { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; }

  .hud-tl {
    position: fixed; top: 34px; left: 40px; pointer-events: none; max-width: 460px;
    transition: color 0.35s ease;
  }
  .eyebrow {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11px; letter-spacing: 0.16em; text-transform: uppercase;
    color: var(--accent); margin-bottom: 8px; font-weight: 600;
  }
  .title {
    font-size: 40px; line-height: 1.04; font-weight: 500; letter-spacing: -0.025em;
    color: var(--ink);
  }
  .subtitle {
    margin-top: 8px; font-size: 14px; line-height: 1.4; color: var(--ink-soft); font-weight: 400;
  }

  .hud-tr {
    position: fixed; top: 36px; right: 40px; text-align: right; pointer-events: none;
    transition: color 0.35s ease;
  }
  .stat-row {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 11.5px; letter-spacing: 0.06em; color: var(--ink-soft); line-height: 1.75;
  }
  .stat-row strong { color: var(--ink); font-weight: 600; }

  .legend {
    position: fixed; left: 40px; bottom: 88px; display: flex; gap: 14px; align-items: center;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 10.5px;
    letter-spacing: 0.06em; color: var(--ink-soft); pointer-events: none;
  }
  .legend .dot { display: inline-block; width: 8px; height: 8px; border-radius: 50%; margin-right: 5px; vertical-align: -1px; }

  .inspector {
    position: fixed; right: 40px; top: 158px; width: 224px; pointer-events: none;
    border-top: 1px solid var(--glass-border); padding-top: 12px;
    opacity: 0; transform: translateY(6px); transition: opacity 0.25s ease, transform 0.25s ease;
  }
  .inspector.open { opacity: 1; transform: translateY(0); }
  .insp-eyebrow {
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
    font-size: 10px; letter-spacing: 0.14em; color: var(--accent); text-transform: uppercase;
  }
  .insp-name { font-size: 20px; font-weight: 600; letter-spacing: -0.02em; margin: 4px 0 8px; }
  .insp-grid {
    display: grid; grid-template-columns: auto 1fr; row-gap: 4px; column-gap: 12px;
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; color: var(--ink-soft);
  }
  .insp-grid span:nth-child(even) { text-align: right; color: var(--ink); font-weight: 500; }
  .caliper-readout {
    margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--glass-border);
    font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 11px; color: var(--accent-teal);
  }
  .caliper-readout strong { font-size: 18px; display: block; color: var(--ink); letter-spacing: -0.02em; margin-top: 2px; }

  .dock {
    position: fixed; left: 50%; bottom: 26px; transform: translateX(-50%);
    display: flex; align-items: center; gap: 6px; padding: 6px 8px;
    background: var(--glass); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    border: 1px solid var(--glass-border); border-radius: 999px;
    box-shadow: 0 12px 36px rgba(24, 21, 16, 0.08);
    max-width: calc(100vw - 32px); overflow-x: auto; scrollbar-width: none;
  }
  .dock::-webkit-scrollbar { display: none; }
  .sep { width: 1px; height: 18px; background: var(--glass-border); margin: 0 4px; flex: 0 0 auto; }
  .btn {
    border: 0; background: transparent; color: var(--ink-soft);
    font-family: -apple-system, BlinkMacSystemFont, "Helvetica Neue", Inter, Arial, sans-serif;
    font-size: 12px; font-weight: 500; letter-spacing: 0.01em;
    padding: 7px 12px; border-radius: 999px; cursor: pointer; white-space: nowrap;
    transition: background 0.2s ease, color 0.2s ease;
  }
  .btn:hover { color: var(--ink); background: rgba(128, 122, 112, 0.14); }
  .btn.active { background: var(--chip-active); color: var(--chip-active-ink); }
  .btn.icon-mode.active { background: var(--accent-teal); color: #fff; }
  .btn.spin-btn.active { background: rgba(166, 106, 46, 0.16); color: var(--accent); box-shadow: inset 0 0 0 1px var(--accent); }
  body.stage-obsidian .legend { color: rgba(242, 239, 233, 0.84); }
  body.stage-obsidian .stat-row { color: rgba(242, 239, 233, 0.80); }
  body.stage-obsidian .insp-grid { color: rgba(242, 239, 233, 0.74); }

  body.clean-mode .hud-tl, body.clean-mode .hud-tr, body.clean-mode .legend, body.clean-mode .dock, body.clean-mode .inspector { display: none !important; }
</style>
</head>
<body class="stage-gallery">
<canvas id="gl"></canvas>
<canvas id="overlay"></canvas>

<div class="hud-tl">
  <div class="eyebrow" id="eyebrow"></div>
  <div class="title" id="title"></div>
  <div class="subtitle" id="subtitle"></div>
</div>

<div class="hud-tr" id="statsBox"></div>

<div class="legend" id="legendBox">
  <span><i class="dot" style="background:#3a3e48"></i>C</span>
  <span><i class="dot" style="background:#2d5fb8"></i>N</span>
  <span><i class="dot" style="background:#c6372f"></i>O</span>
  <span><i class="dot" style="background:#d98b29"></i>P</span>
  <span><i class="dot" style="background:#e6e5de;border:1px solid rgba(0,0,0,0.2)"></i>H</span>
  <span id="hbLegend"><i class="dot" style="background:#1d8a8e"></i>G≡C (3) &nbsp;<i class="dot" style="background:#c9802d"></i>A=T (2)</span>
</div>

<div class="inspector" id="inspector">
  <div class="insp-eyebrow" id="inspEyebrow">ATOM INSPECTOR</div>
  <div class="insp-name" id="inspName">—</div>
  <div class="insp-grid" id="inspGrid"></div>
  <div class="caliper-readout" id="caliperReadout" style="display:none"></div>
</div>

<div class="dock" id="dock">
  <button class="btn active" data-spec="bdna">B-DNA 12 bp</button>
  <button class="btn" data-spec="caffeine">Caffeine</button>
  <button class="btn" data-spec="atp">ATP</button>
  <div class="sep"></div>
  <button class="btn active" data-mode="ribbon">Ribbon</button>
  <button class="btn" data-mode="ball">Ball &amp; Stick</button>
  <button class="btn" data-mode="cpk">CPK</button>
  <button class="btn" data-mode="hbonds">H-Bonds</button>
  <div class="sep"></div>
  <button class="btn" id="btnStage">Dark</button>
  <button class="btn icon-mode" id="btnMeasure">Measure</button>
  <button class="btn spin-btn active" id="btnSpin">Spin</button>
  <button class="btn" id="btnReset">Reset</button>
</div>

<script type="application/json" id="mol-data">__MOLECULES_JSON__</script>
<script>
(() => {
"use strict";

const DATA = JSON.parse(document.getElementById("mol-data").textContent);
const ELEMENTS = DATA.elements;
const MOL_MAP = Object.fromEntries(DATA.molecules.map(m => [m.id, m]));

const canvas = document.getElementById("gl");
const ovCanvas = document.getElementById("overlay");
const ovCtx = ovCanvas.getContext("2d");
const gl = canvas.getContext("webgl2", { antialias: true, alpha: false, preserveDrawingBuffer: true });
if (!gl) {
  document.body.innerHTML = "<div style='padding:40px;font-family:sans-serif'>WebGL 2 is required to render HELIX-B Molecular Atelier.</div>";
  return;
}

const cleanParam = new URLSearchParams(location.search).get("clean") === "1";
if (cleanParam) document.body.classList.add("clean-mode");

// ---- Minimal Linear Algebra ----
const v3 = {
  add: (a,b) => [a[0]+b[0], a[1]+b[1], a[2]+b[2]],
  sub: (a,b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]],
  mul: (a,s) => [a[0]*s, a[1]*s, a[2]*s],
  dot: (a,b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
  cross: (a,b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]],
  len: a => Math.hypot(a[0], a[1], a[2]),
  norm: a => { const l = Math.hypot(a[0], a[1], a[2]) || 1; return [a[0]/l, a[1]/l, a[2]/l]; },
};
function m4Perspective(fov, aspect, near, far) {
  const f = 1.0 / Math.tan(fov * 0.5), nf = 1 / (near - far);
  return new Float32Array([f/aspect,0,0,0, 0,f,0,0, 0,0,(far+near)*nf,-1, 0,0,2*far*near*nf,0]);
}
function m4LookAt(eye, tgt, up) {
  const z = v3.norm(v3.sub(eye, tgt));
  const x = v3.norm(v3.cross(up, z));
  const y = v3.cross(z, x);
  return new Float32Array([
    x[0],y[0],z[0],0, x[1],y[1],z[1],0, x[2],y[2],z[2],0,
    -v3.dot(x,eye), -v3.dot(y,eye), -v3.dot(z,eye), 1
  ]);
}
function m4Mul(a, b) {
  const out = new Float32Array(16);
  for (let c=0;c<4;c++) for (let r=0;r<4;r++) {
    out[c*4+r] = a[r]*b[c*4] + a[4+r]*b[c*4+1] + a[8+r]*b[c*4+2] + a[12+r]*b[c*4+3];
  }
  return out;
}
function projectPt(p, vp, w, h) {
  const x = vp[0]*p[0] + vp[4]*p[1] + vp[8]*p[2] + vp[12];
  const y = vp[1]*p[0] + vp[5]*p[1] + vp[9]*p[2] + vp[13];
  const z = vp[2]*p[0] + vp[6]*p[1] + vp[10]*p[2] + vp[14];
  const cw = vp[3]*p[0] + vp[7]*p[1] + vp[11]*p[2] + vp[15];
  if (cw <= 0.001) return null;
  return { x: (x/cw * 0.5 + 0.5) * w, y: (1.0 - (y/cw * 0.5 + 0.5)) * h, z: z/cw, cw };
}

// ---- Shader Compilation ----
function makeProg(vs, fs) {
  const s = (t, src) => {
    const sh = gl.createShader(t);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(sh));
    return sh;
  };
  const p = gl.createProgram();
  gl.attachShader(p, s(gl.VERTEX_SHADER, vs));
  gl.attachShader(p, s(gl.FRAGMENT_SHADER, fs));
  gl.linkProgram(p);
  if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getProgramInfoLog(p));
  return p;
}

// 1) Seamless Studio Cyclorama Backdrop + Analytic Contact Shadow + subtle film grain
const bgVS = `#version 300 es
layout(location=0) in vec2 aPos;
out vec2 vUv;
void main() { vUv = aPos * 0.5 + 0.5; gl_Position = vec4(aPos, 0.9999, 1.0); }`;

const bgFS = `#version 300 es
precision highp float;
in vec2 vUv;
out vec4 fragColor;
uniform float uDark;
uniform vec2 uShadowCenter;
uniform float uShadowRadius;
uniform vec2 uRes;

float hash(vec2 p) { return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123); }

void main() {
  vec2 uv = vUv;
  float asp = uRes.x / max(1.0, uRes.y);
  // Warm limestone architectural cyclorama (Gallery) vs velvet charcoal-slate (Obsidian)
  vec3 gTop = vec3(0.845, 0.822, 0.780);
  vec3 gMid = vec3(0.920, 0.902, 0.868);
  vec3 gBot = vec3(0.752, 0.724, 0.676);

  vec3 oTop = vec3(0.055, 0.062, 0.072);
  vec3 oMid = vec3(0.118, 0.130, 0.148);
  vec3 oBot = vec3(0.042, 0.046, 0.054);

  vec3 cTop = mix(gTop, oTop, uDark);
  vec3 cMid = mix(gMid, oMid, uDark);
  vec3 cBot = mix(gBot, oBot, uDark);

  vec3 col = mix(cBot, cMid, smoothstep(0.02, 0.54, uv.y));
  col = mix(col, cTop, smoothstep(0.56, 1.0, uv.y));

  // Soft overhead studio key wash
  vec2 sp = (uv - vec2(0.46, 0.62)) * vec2(asp, 1.0);
  float keyGlow = exp(-dot(sp, sp) * 2.1);
  col += mix(vec3(0.085, 0.078, 0.065), vec3(0.075, 0.085, 0.105), uDark) * keyGlow;

  // Subtle architectural studio horizon vignette
  vec2 vg = (uv - 0.5) * vec2(1.18, 1.05);
  col *= 1.0 - mix(0.14, 0.34, uDark) * smoothstep(0.28, 1.08, length(vg));

  // Soft floor contact shadow ellipse directly beneath specimen
  vec2 sd = (uv - uShadowCenter) * vec2(asp, 3.8);
  float sh = exp(-dot(sd, sd) / max(0.004, uShadowRadius));
  col *= 1.0 - sh * mix(0.26, 0.38, uDark);

  // Micro-dither to eliminate 8-bit banding
  col += (hash(gl_FragCoord.xy) - 0.5) * 0.006;
  fragColor = vec4(col, 1.0);
}`;

// 2) Cook-Torrance GGX PBR with Procedural HDR Studio Softboxes, Clearcoat, Depth Fog & ACES
const pbrVS = `#version 300 es
layout(location=0) in vec3 aPos;
layout(location=1) in vec3 aNorm;
uniform mat4 uVP;
uniform mat4 uModel;
uniform mat3 uNormMat;
out vec3 vWPos;
out vec3 vWNorm;
void main() {
  vec4 wp = uModel * vec4(aPos, 1.0);
  vWPos = wp.xyz;
  vWNorm = normalize(uNormMat * aNorm);
  gl_Position = uVP * wp;
}`;

const pbrFS = `#version 300 es
precision highp float;
in vec3 vWPos;
in vec3 vWNorm;
out vec4 fragColor;

uniform vec3 uCamPos;
uniform vec3 uBaseColor;
uniform float uRough;
uniform float uMetal;
uniform float uClearcoat;
uniform float uAlpha;
uniform float uEmissive;
uniform float uDark;
uniform float uCamDist;
uniform float uFloorY;
uniform float uSelected;

const float PI = 3.14159265359;

vec3 studioEnv(vec3 R, float rough) {
  // Analytical studio HDR softbox environment (overhead warm key + cool fill + rim strip + floor bounce)
  vec3 topCol = mix(vec3(0.95, 0.92, 0.87), vec3(0.22, 0.25, 0.30), uDark);
  vec3 botCol = mix(vec3(0.76, 0.72, 0.65), vec3(0.08, 0.09, 0.11), uDark);
  vec3 env = mix(botCol, topCol, smoothstep(-0.25, 0.75, R.y));

  float blur = mix(0.08, 0.55, rough);
  // Overhead warm softbox
  float sb1 = smoothstep(0.66 - blur, 0.94, dot(R, normalize(vec3(-0.38, 0.84, 0.39))));
  env += vec3(3.1, 2.95, 2.72) * sb1 * mix(1.0, 0.55, rough);
  // Left-front cool fill panel
  float sb2 = smoothstep(0.55 - blur, 0.88, dot(R, normalize(vec3(-0.82, 0.26, 0.51))));
  env += vec3(1.15, 1.32, 1.62) * sb2 * mix(0.85, 0.42, rough);
  // Crisp back-right grazing rim strip (carves metallic & ceramic silhouette!)
  float rimBox = smoothstep(0.74 - blur*0.7, 0.96, dot(R, normalize(vec3(0.76, 0.36, -0.54))));
  env += vec3(2.8, 2.38, 1.92) * rimBox * mix(0.95, 0.35, rough);
  return env;
}

float D_GGX(float ndh, float r) {
  float a = max(0.04, r*r);
  float a2 = a*a;
  float d = (ndh*ndh*(a2 - 1.0) + 1.0);
  return a2 / max(0.0001, PI * d * d);
}
float G_Schlick(float ndv, float r) {
  float k = (r + 1.0); k = (k*k) / 8.0;
  return ndv / max(0.0001, ndv*(1.0 - k) + k);
}
vec3 F_Schlick(float cosT, vec3 F0) {
  return F0 + (1.0 - F0) * pow(clamp(1.0 - cosT, 0.0, 1.0), 5.0);
}
vec3 evalLight(vec3 N, vec3 V, vec3 L, vec3 lCol, vec3 base, float rough, float metal) {
  vec3 H = normalize(V + L);
  float ndl = max(dot(N, L), 0.0);
  float ndv = max(dot(N, V), 0.001);
  float ndh = max(dot(N, H), 0.0);
  float hdv = max(dot(H, V), 0.0);
  vec3 F0 = mix(vec3(0.045), base, metal);
  vec3 F = F_Schlick(hdv, F0);
  float D = D_GGX(ndh, rough);
  float G = G_Schlick(ndv, rough) * G_Schlick(ndl, rough);
  vec3 spec = (D * G * F) / max(0.001, 4.0 * ndv * ndl);
  vec3 kd = (vec3(1.0) - F) * (1.0 - metal);
  return (kd * base / PI + spec) * lCol * ndl;
}
vec3 aces(vec3 x) {
  return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14), 0.0, 1.0);
}

void main() {
  vec3 N = normalize(vWNorm);
  vec3 V = normalize(uCamPos - vWPos);
  vec3 R = reflect(-V, N);
  float ndv = max(dot(N, V), 0.0);

  vec3 linBase = pow(uBaseColor, vec3(2.2));
  vec3 lo = vec3(0.0);
  lo += evalLight(N, V, normalize(vec3(-0.46, 0.72, 0.52)), vec3(3.05, 2.90, 2.66), linBase, uRough, uMetal);
  lo += evalLight(N, V, normalize(vec3(-0.78, 0.18, 0.60)), vec3(0.95, 1.12, 1.40), linBase, uRough, uMetal);
  lo += evalLight(N, V, normalize(vec3(0.75, 0.42, -0.51)), vec3(2.15, 1.85, 1.48), linBase, uRough, uMetal);

  // Image-based studio softbox reflections + subtle cavity hemisphere occlusion
  float hemi = 0.55 + 0.45 * N.y;
  float floorAO = 0.76 + 0.24 * smoothstep(uFloorY, uFloorY + 9.0, vWPos.y);
  vec3 F0 = mix(vec3(0.045), linBase, uMetal);
  vec3 envF = F_Schlick(ndv, F0);
  vec3 envCol = studioEnv(R, uRough);
  vec3 diffuseIBL = (1.0 - envF) * (1.0 - uMetal) * linBase * mix(0.36, 0.14, uDark) * hemi * floorAO;
  vec3 specIBL = envCol * envF * mix(0.68, 0.26, uRough) * floorAO;

  // Glazed porcelain / optical borosilicate clearcoat
  float ccD = D_GGX(max(dot(N, normalize(V + normalize(vec3(-0.42, 0.76, 0.48)))), 0.0), 0.09);
  vec3 ccSpec = envCol * pow(1.0 - ndv, 4.0) * 0.58 + vec3(1.0, 0.98, 0.95) * ccD * 0.12;
  vec3 col = lo * floorAO + diffuseIBL + specIBL + ccSpec * uClearcoat;

  // Delicate grazing Fresnel rim lift for sculptural edge separation
  float rim = pow(1.0 - ndv, 3.4);
  col += mix(vec3(0.95, 0.92, 0.86), vec3(0.42, 0.56, 0.72), uDark) * rim * mix(0.11, 0.24, uDark);

  // Emissive accent (H-bonds / ATP phosphate aura / selection glow)
  col += linBase * uEmissive;
  if (uSelected > 0.5) {
    col += mix(vec3(0.95, 0.62, 0.18), vec3(0.28, 0.90, 0.94), 0.35) * (0.25 + 0.85 * rim);
  }

  // Gentle depth aerial haze so far atoms soften naturally into the studio sweep
  float d = length(uCamPos - vWPos);
  float fog = smoothstep(uCamDist * 0.96, uCamDist * 1.95, d) * 0.34;
  vec3 fogCol = mix(vec3(0.84, 0.81, 0.75), vec3(0.05, 0.06, 0.075), uDark);
  col = mix(col, fogCol, fog);

  vec3 mapped = pow(aces(col), vec3(1.0 / 2.2));
  fragColor = vec4(mapped, uAlpha);
}`;

const progBG = makeProg(bgVS, bgFS);
const progPBR = makeProg(pbrVS, pbrFS);

// ---- Procedural Geometry Builders ----
function makeQuad() {
  const vao = gl.createVertexArray();
  gl.bindVertexArray(vao);
  const b = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, b);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 1,-1, -1,1, 1,1]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  return { vao, count: 4 };
}

function makeMesh(pos, norm, idx) {
  const vao = gl.createVertexArray();
  gl.bindVertexArray(vao);
  const pb = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, pb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(pos), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0);
  gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 0, 0);
  const nb = gl.createBuffer();
  gl.bindBuffer(gl.ARRAY_BUFFER, nb);
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(norm), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(1);
  gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 0, 0);
  const ib = gl.createBuffer();
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib);
  gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint32Array(idx), gl.STATIC_DRAW);
  return { vao, count: idx.length };
}

function makeSphere(lat=22, lon=32) {
  const pos=[], norm=[], idx=[];
  for (let y=0; y<=lat; y++) {
    const v = y / lat, phi = v * Math.PI;
    for (let x=0; x<=lon; x++) {
      const u = x / lon, th = u * Math.PI * 2;
      const nx = Math.sin(phi)*Math.cos(th), ny = Math.cos(phi), nz = Math.sin(phi)*Math.sin(th);
      pos.push(nx, ny, nz); norm.push(nx, ny, nz);
    }
  }
  const stride = lon + 1;
  for (let y=0; y<lat; y++) for (let x=0; x<lon; x++) {
    const a = y*stride + x, b = a + stride;
    idx.push(a, b, a+1, b, b+1, a+1);
  }
  return makeMesh(pos, norm, idx);
}

function makeCylinder(seg=18) {
  const pos=[], norm=[], idx=[];
  for (let i=0; i<=seg; i++) {
    const th = (i / seg) * Math.PI * 2;
    const cx = Math.cos(th), cz = Math.sin(th);
    pos.push(cx, 0, cz, cx, 1, cz);
    norm.push(cx, 0, cz, cx, 0, cz);
  }
  for (let i=0; i<seg; i++) {
    const a = i*2;
    idx.push(a, a+1, a+2, a+1, a+3, a+2);
  }
  return makeMesh(pos, norm, idx);
}

function catmullRom(pts, samplesPerSeg=14) {
  const out = [];
  const n = pts.length;
  for (let i=0; i<n-1; i++) {
    const p0 = pts[Math.max(0, i-1)];
    const p1 = pts[i];
    const p2 = pts[i+1];
    const p3 = pts[Math.min(n-1, i+2)];
    for (let s=0; s<samplesPerSeg; s++) {
      const t = s / samplesPerSeg, t2 = t*t, t3 = t2*t;
      out.push([
        0.5*((2*p1[0])+(-p0[0]+p2[0])*t+(2*p0[0]-5*p1[0]+4*p2[0]-p3[0])*t2+(-p0[0]+3*p1[0]-3*p2[0]+p3[0])*t3),
        0.5*((2*p1[1])+(-p0[1]+p2[1])*t+(2*p0[1]-5*p1[1]+4*p2[1]-p3[1])*t2+(-p0[1]+3*p1[1]-3*p2[1]+p3[1])*t3),
        0.5*((2*p1[2])+(-p0[2]+p2[2])*t+(2*p0[2]-5*p1[2]+4*p2[2]-p3[2])*t2+(-p0[2]+3*p1[2]-3*p2[2]+p3[2])*t3),
      ]);
    }
  }
  out.push(pts[n-1]);
  return out;
}

function makeRibbonTube(ctrlPts, rx=0.72, ry=0.38, radSeg=20) {
  const curve = catmullRom(ctrlPts, 14);
  const pos=[], norm=[], idx=[];
  let prevN = v3.norm([1, 0, 0]);
  const rings = [];
  for (let i=0; i<curve.length; i++) {
    const p = curve[i];
    const pPrev = curve[Math.max(0, i-1)], pNext = curve[Math.min(curve.length-1, i+1)];
    const T = v3.norm(v3.sub(pNext, pPrev));
    let out = v3.norm([p[0], 0, p[2]]);
    let N = v3.sub(out, v3.mul(T, v3.dot(out, T)));
    if (v3.len(N) < 0.05) N = v3.sub(prevN, v3.mul(T, v3.dot(prevN, T)));
    N = v3.norm(N); prevN = N;
    const B = v3.norm(v3.cross(T, N));
    // Smooth tapered rounded ends across first & last 4 curve samples (zero sharp flat cuts!)
    const endDist = Math.min(i, curve.length - 1 - i);
    const taper = endDist < 5 ? Math.sin((endDist + 0.35) / 5.35 * Math.PI * 0.5) : 1.0;
    const sx = rx * Math.max(0.16, taper), sy = ry * Math.max(0.22, taper);
    rings.push({ p, T, N, B });
    for (let j=0; j<=radSeg; j++) {
      const th = (j / radSeg) * Math.PI * 2;
      const c = Math.cos(th), s = Math.sin(th);
      const vx = p[0] + N[0]*c*sy + B[0]*s*sx;
      const vy = p[1] + N[1]*c*sy + B[1]*s*sx;
      const vz = p[2] + N[2]*c*sy + B[2]*s*sx;
      const nx = N[0]*c/sy + B[0]*s/sx;
      const ny = N[1]*c/sy + B[1]*s/sx;
      const nz = N[2]*c/sy + B[2]*s/sx;
      const nl = Math.hypot(nx, ny, nz) || 1;
      pos.push(vx, vy, vz);
      norm.push(nx/nl, ny/nl, nz/nl);
    }
  }
  const stride = radSeg + 1;
  for (let i=0; i<curve.length-1; i++) for (let j=0; j<radSeg; j++) {
    const a = i*stride + j, b = a + stride;
    idx.push(a, b, a+1, b, b+1, a+1);
  }
  // Close both tapered ends with smooth hemispherical caps pointing along ±T
  const c0 = pos.length / 3;
  pos.push(...rings[0].p); norm.push(...v3.mul(rings[0].T, -1));
  for (let j=0; j<radSeg; j++) idx.push(c0, j+1, j);
  const lastRing = rings.length - 1, baseL = lastRing * stride, c1 = pos.length / 3;
  pos.push(...rings[lastRing].p); norm.push(...rings[lastRing].T);
  for (let j=0; j<radSeg; j++) idx.push(c1, baseL+j, baseL+j+1);
  return makeMesh(pos, norm, idx);
}

const quadMesh = makeQuad();
const sphereMesh = makeSphere(22, 32);
const cylMesh = makeCylinder(18);
const ribbonMeshes = {};
for (const m of DATA.molecules) {
  if (m.has_ribbon) {
    ribbonMeshes[m.id] = m.ribbons.map(pts => makeRibbonTube(pts, 0.88, 0.36, 20));
  }
}

// Matrix builders for sphere & oriented segment
function matSphere(p, r) {
  return new Float32Array([r,0,0,0, 0,r,0,0, 0,0,r,0, p[0],p[1],p[2],1]);
}
function normMatSphere(r) {
  const ir = 1 / r;
  return new Float32Array([ir,0,0, 0,ir,0, 0,0,ir]);
}
function matSegment(a, b, r) {
  const d = v3.sub(b, a);
  const len = v3.len(d);
  if (len < 0.0001) return null;
  const up = v3.mul(d, 1/len);
  const ref = Math.abs(up[1]) < 0.9 ? [0,1,0] : [1,0,0];
  const right = v3.norm(v3.cross(ref, up));
  const fwd = v3.cross(up, right);
  return {
    m: new Float32Array([
      right[0]*r, right[1]*r, right[2]*r, 0,
      up[0]*len,  up[1]*len,  up[2]*len,  0,
      fwd[0]*r,   fwd[1]*r,   fwd[2]*r,   0,
      a[0], a[1], a[2], 1
    ]),
    nm: new Float32Array([
      right[0], right[1], right[2],
      up[0],    up[1],    up[2],
      fwd[0],   fwd[1],   fwd[2]
    ]),
    right, fwd
  };
}

// ---- App State ----
const state = {
  spec: "bdna",
  mode: "ribbon",
  stage: "gallery",
  yaw: 0.42,
  pitch: 0.14,
  dist: 88.0,
  spin: true,
  measureMode: false,
  selectedId: null,
  measureIds: [],
  lastVP: null,
  lastAtomScreen: [],
};

// Uniform locations
const bgU = {
  dark: gl.getUniformLocation(progBG, "uDark"),
  sc: gl.getUniformLocation(progBG, "uShadowCenter"),
  sr: gl.getUniformLocation(progBG, "uShadowRadius"),
  res: gl.getUniformLocation(progBG, "uRes"),
};
const U = {};
["uVP","uModel","uNormMat","uCamPos","uBaseColor","uRough","uMetal","uClearcoat","uAlpha","uEmissive","uDark","uCamDist","uFloorY","uSelected"].forEach(k => {
  U[k] = gl.getUniformLocation(progPBR, k);
});

function drawMesh(mesh, m, nm, color, rough, metal, cc, alpha=1.0, emissive=0.0, selected=0.0) {
  gl.bindVertexArray(mesh.vao);
  gl.uniformMatrix4fv(U.uModel, false, m);
  gl.uniformMatrix3fv(U.uNormMat, false, nm);
  gl.uniform3fv(U.uBaseColor, color);
  gl.uniform1f(U.uRough, rough);
  gl.uniform1f(U.uMetal, metal);
  gl.uniform1f(U.uClearcoat, cc);
  gl.uniform1f(U.uAlpha, alpha);
  gl.uniform1f(U.uEmissive, emissive);
  gl.uniform1f(U.uSelected, selected);
  gl.drawElements(gl.TRIANGLES, mesh.count, gl.UNSIGNED_INT, 0);
}

const IDENTITY_M4 = new Float32Array([1,0,0,0, 0,1,0,0, 0,0,1,0, 0,0,0,1]);
const IDENTITY_M3 = new Float32Array([1,0,0, 0,1,0, 0,0,1]);

function updateHUD() {
  const m = MOL_MAP[state.spec];
  document.getElementById("eyebrow").textContent = m.eyebrow;
  document.getElementById("title").textContent = m.title;
  document.getElementById("subtitle").textContent = m.subtitle;
  const s = m.stats;
  let html = `<div><strong>${s.atoms}</strong> atoms · <strong>${s.covalent_bonds}</strong> covalent</div>`;
  if (s.h_bonds > 0) {
    html += `<div><strong>${s.h_bonds}</strong> H-bonds · mean <strong>${s.mean_hbond_A.toFixed(2)} Å</strong></div>`;
    html += `<div>Grooves <strong>${s.major_groove_deg}°</strong> major / <strong>${s.minor_groove_deg}°</strong> minor</div>`;
  } else {
    html += `<div>Formula <strong>${m.formula}</strong></div>`;
    html += `<div>Mass <strong>${m.mass_label}</strong></div>`;
  }
  document.getElementById("statsBox").innerHTML = html;
  document.getElementById("hbLegend").style.display = s.h_bonds > 0 ? "inline" : "none";
  document.body.classList.toggle("stage-obsidian", state.stage === "obsidian");
  document.getElementById("btnStage").textContent = state.stage === "gallery" ? "Dark" : "Light";
  document.querySelectorAll("[data-spec]").forEach(b => b.classList.toggle("active", b.dataset.spec === state.spec));
  document.querySelectorAll("[data-mode]").forEach(b => b.classList.toggle("active", b.dataset.mode === state.mode));
  document.getElementById("btnMeasure").classList.toggle("active", state.measureMode);
  document.getElementById("btnSpin").classList.toggle("active", state.spin);

  const insp = document.getElementById("inspector");
  const cal = document.getElementById("caliperReadout");
  if (state.selectedId === null && state.measureIds.length === 0) {
    insp.classList.remove("open");
    return;
  }
  insp.classList.add("open");
  const aid = state.selectedId !== null ? state.selectedId : state.measureIds[state.measureIds.length - 1];
  const a = m.atoms[aid];
  const el = ELEMENTS[a.el];
  document.getElementById("inspEyebrow").textContent = m.id === "bdna" ? `${a.res} · STRAND ${a.strand}` : `HETATM · ${a.res}`;
  document.getElementById("inspName").textContent = `${el.name} (${a.el})`;
  document.getElementById("inspGrid").innerHTML =
    `<span>Atom ID</span><span>${a.label}</span>` +
    `<span>Atomic #</span><span>${el.num}</span>` +
    `<span>VdW Radius</span><span>${el.vdw.toFixed(2)} Å</span>` +
    `<span>Hybridization</span><span>${a.hyb}</span>` +
    `<span>Partial Charge</span><span>${a.q >= 0 ? "+" : ""}${a.q.toFixed(2)} e</span>`;
  if (state.measureIds.length === 2) {
    const a1 = m.atoms[state.measureIds[0]], a2 = m.atoms[state.measureIds[1]];
    const d = v3.len(v3.sub(a1.p, a2.p));
    cal.style.display = "block";
    cal.innerHTML = `DISTANCE · ${a1.label} ↔ ${a2.label}<strong>${d.toFixed(2)} Å</strong>`;
  } else if (state.measureMode && state.measureIds.length === 1) {
    cal.style.display = "block";
    cal.innerHTML = `MEASURE: select second atom…`;
  } else {
    cal.style.display = "none";
  }
}

function resize() {
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  const w = Math.floor(window.innerWidth * dpr), h = Math.floor(window.innerHeight * dpr);
  if (canvas.width !== w || canvas.height !== h) {
    canvas.width = w; canvas.height = h;
    ovCanvas.width = w; ovCanvas.height = h;
  }
  gl.viewport(0, 0, w, h);
}

function renderFrame() {
  resize();
  const w = canvas.width, h = canvas.height;
  const asp = w / Math.max(1, h);
  const m = MOL_MAP[state.spec];
  const dark = state.stage === "obsidian" ? 1.0 : 0.0;

  const cp = Math.cos(state.pitch), sp = Math.sin(state.pitch);
  const tgt = [0, m.id === "bdna" ? -2.8 : -0.45, 0];
  const cam = [
    tgt[0] + state.dist * Math.sin(state.yaw) * cp,
    tgt[1] + state.dist * sp + (m.id === "bdna" ? 1.4 : 0.0),
    tgt[2] + state.dist * Math.cos(state.yaw) * cp,
  ];
  const vp = m4Mul(m4Perspective(Math.PI / 4.8, asp, 0.5, 280), m4LookAt(cam, tgt, [0,1,0]));
  state.lastVP = vp;

  // 1. Studio Cyclorama Background (always clear depth & color cleanly!)
  gl.depthMask(true);
  gl.clearDepth(1.0);
  gl.clearColor(0, 0, 0, 1);
  gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
  gl.disable(gl.DEPTH_TEST);
  gl.disable(gl.BLEND);
  gl.depthMask(false);
  gl.useProgram(progBG);
  gl.bindVertexArray(quadMesh.vao);
  gl.uniform1f(bgU.dark, dark);
  gl.uniform2f(bgU.sc, 0.5, m.id === "bdna" ? 0.14 : 0.28);
  gl.uniform1f(bgU.sr, m.id === "bdna" ? 0.085 : 0.13);
  gl.uniform2f(bgU.res, w, h);
  gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

  // 2. Main PBR 3D Pass
  gl.depthMask(true);
  gl.enable(gl.DEPTH_TEST);
  gl.depthFunc(gl.LESS);
  gl.useProgram(progPBR);
  gl.uniformMatrix4fv(U.uVP, false, vp);
  gl.uniform3fv(U.uCamPos, cam);
  gl.uniform1f(U.uDark, dark);
  gl.uniform1f(U.uCamDist, state.dist);
  gl.uniform1f(U.uFloorY, m.floor_y);

  const isRibbon = state.mode === "ribbon" && m.has_ribbon;
  const isCPK = state.mode === "cpk";
  const isHB = state.mode === "hbonds";
  const ghostBlend = isHB;

  // Opaque solid pass first
  const ribbonColors = dark > 0.5
    ? [[0.78, 0.62, 0.36], [0.30, 0.52, 0.72]]   // brushed champagne-gold & slate-cobalt
    : [[0.69, 0.51, 0.25], [0.22, 0.38, 0.56]];  // warm museum bronze & deep cobalt ceramic

  if ((isRibbon || isHB) && ribbonMeshes[m.id]) {
    ribbonMeshes[m.id].forEach((rm, idx) => {
      const a = isHB ? 0.34 : 1.0;
      if (a < 1.0) return;
      drawMesh(rm, IDENTITY_M4, IDENTITY_M3, ribbonColors[idx], 0.24, 0.68, 0.55, 1.0, 0.0, 0.0);
    });
  }

  // Solid Atoms
  state.lastAtomScreen = [];
  for (const a of m.atoms) {
    const el = ELEMENTS[a.el];
    let r = isCPK ? el.vdw * 0.90 : el.cov * (isRibbon ? 0.88 : 1.0);
    if (isRibbon && a.el === "P") r = 0.58;
    const isHBondAtom = (a.el === "N" || a.el === "O") && a.label.indexOf("OP") === -1;
    const dim = isHB && !isHBondAtom;
    const sel = (state.selectedId === a.id || state.measureIds.includes(a.id)) ? 1.0 : 0.0;

    // Subtle element material differentiation (museum glazed ceramic vs anodized metal phosphorus)
    const col = dim ? [0.76, 0.74, 0.70] : el.color;
    if (!dim) {
      drawMesh(sphereMesh, matSphere(a.p, r), normMatSphere(r), col, el.rough, el.metal, isCPK ? 0.42 : 0.68, 1.0, sel * 0.25, sel);
    }
    const pr = projectPt(a.p, vp, window.innerWidth, window.innerHeight);
    if (pr) state.lastAtomScreen.push({ id: a.id, x: pr.x, y: pr.y, z: pr.z, r: Math.max(8, (r / pr.cw) * window.innerHeight * 1.45) });
  }

  // Solid Covalent Bonds (dual-tone half-cylinders + TRUE in-plane side-by-side double bonds!)
  const bondR = isRibbon ? 0.115 : 0.125;
  if (!isCPK && !isHB) {
    for (const [ia, ib, order] of m.bonds) {
      const a = m.atoms[ia], b = m.atoms[ib];
      const segLen = v3.len(v3.sub(a.p, b.p));
      const mid = [(a.p[0]+b.p[0])*0.5, (a.p[1]+b.p[1])*0.5, (a.p[2]+b.p[2])*0.5];
      const cA = ELEMENTS[a.el].color, cB = ELEMENTS[b.el].color;
      const mixA = [cA[0]*0.42 + 0.40, cA[1]*0.42 + 0.40, cA[2]*0.42 + 0.40];
      const mixB = [cB[0]*0.42 + 0.40, cB[1]*0.42 + 0.40, cB[2]*0.42 + 0.40];
      if (order === 2 && segLen < 2.2) {
        const up = v3.norm(v3.sub(b.p, a.p));
        // Choose perpendicular vector IN the XY molecular plane (so double bonds show unmistakably side-by-side!)
        let side = Math.abs(up[2]) < 0.85 ? v3.norm(v3.cross(up, [0, 0, 1])) : v3.norm(v3.cross(up, [0, 1, 0]));
        const off = v3.mul(side, 0.14);
        const dr = m.id === "bdna" ? bondR * 0.72 : bondR * 0.62;
        for (const sgn of [-1, 1]) {
          const oa = v3.add(a.p, v3.mul(off, sgn)), ob = v3.add(b.p, v3.mul(off, sgn)), om = v3.add(mid, v3.mul(off, sgn));
          const s1 = matSegment(oa, om, dr), s2 = matSegment(om, ob, dr);
          if (s1) drawMesh(cylMesh, s1.m, s1.nm, mixA, 0.28, 0.62, 0.35);
          if (s2) drawMesh(cylMesh, s2.m, s2.nm, mixB, 0.28, 0.62, 0.35);
        }
      } else {
        const rUse = (segLen > 3.2) ? bondR * 0.85 : bondR;
        const s1 = matSegment(a.p, mid, rUse), s2 = matSegment(mid, b.p, rUse);
        if (s1) drawMesh(cylMesh, s1.m, s1.nm, mixA, 0.30, 0.58, 0.35);
        if (s2) drawMesh(cylMesh, s2.m, s2.nm, mixB, 0.30, 0.58, 0.35);
      }
    }
  }

  // Glowing Watson-Crick Hydrogen Bond Beads (amber A=T ×2, teal-cyan G≡C ×3!)
  if (m.hbonds.length > 0 && !isCPK) {
    for (const [ia, ib, tag] of m.hbonds) {
      const a = m.atoms[ia].p, b = m.atoms[ib].p;
      const isGC = tag.indexOf("G-C") >= 0 || tag.indexOf("C-G") >= 0;
      const hCol = isGC
        ? (dark > 0.5 ? [0.22, 0.86, 0.90] : [0.06, 0.48, 0.50])
        : (dark > 0.5 ? [1.00, 0.68, 0.24] : [0.74, 0.36, 0.05]);
      const beads = 5;
      for (let k=1; k<=beads; k++) {
        const t = (k / (beads + 1));
        const bp = [a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t, a[2]+(b[2]-a[2])*t];
        const r = isHB ? 0.21 : 0.135;
        drawMesh(sphereMesh, matSphere(bp, r), normMatSphere(r), hCol, 0.16, 0.12, 0.5, 1.0, isHB ? 1.25 : 0.52);
      }
    }
  }

  // Transparent ghost pass for H-Bond Focus mode
  if (ghostBlend) {
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA);
    gl.depthMask(false);
    if (ribbonMeshes[m.id]) {
      ribbonMeshes[m.id].forEach((rm, idx) => {
        drawMesh(rm, IDENTITY_M4, IDENTITY_M3, ribbonColors[idx], 0.35, 0.3, 0.2, 0.18, 0.0, 0.0);
      });
    }
    for (const a of m.atoms) {
      const isHBondAtom = (a.el === "N" || a.el === "O") && a.label.indexOf("OP") === -1;
      if (!isHBondAtom) {
        const r = ELEMENTS[a.el].cov * 0.72;
        drawMesh(sphereMesh, matSphere(a.p, r), normMatSphere(r), [0.78, 0.76, 0.73], 0.5, 0.0, 0.1, 0.20, 0.0, 0.0);
      }
    }
    gl.depthMask(true);
    gl.disable(gl.BLEND);
  }

  // 3D Distance Caliper Line & 2D Crisp Label Overlay
  ovCtx.clearRect(0, 0, w, h);
  const dpr = w / Math.max(1, window.innerWidth);
  if (state.measureIds.length === 2) {
    const a1 = m.atoms[state.measureIds[0]], a2 = m.atoms[state.measureIds[1]];
    const p1 = projectPt(a1.p, vp, w, h), p2 = projectPt(a2.p, vp, w, h);
    if (p1 && p2) {
      const distA = v3.len(v3.sub(a1.p, a2.p));
      ovCtx.save();
      ovCtx.strokeStyle = dark > 0.5 ? "#58c2c7" : "#1d6f72";
      ovCtx.lineWidth = 2.0 * dpr;
      ovCtx.setLineDash([6*dpr, 4*dpr]);
      ovCtx.beginPath(); ovCtx.moveTo(p1.x, p1.y); ovCtx.lineTo(p2.x, p2.y); ovCtx.stroke();
      ovCtx.setLineDash([]);
      for (const p of [p1, p2]) {
        ovCtx.fillStyle = dark > 0.5 ? "#58c2c7" : "#1d6f72";
        ovCtx.beginPath(); ovCtx.arc(p.x, p.y, 4.5*dpr, 0, Math.PI*2); ovCtx.fill();
      }
      const mx = (p1.x + p2.x)*0.5, my = (p1.y + p2.y)*0.5 - 12*dpr;
      const txt = `${distA.toFixed(2)} Å`;
      ovCtx.font = `600 ${Math.round(13*dpr)}px ui-monospace, Menlo, monospace`;
      const tw = ovCtx.measureText(txt).width;
      ovCtx.fillStyle = dark > 0.5 ? "rgba(18,21,26,0.84)" : "rgba(248,245,239,0.88)";
      ovCtx.fillRect(mx - tw/2 - 8*dpr, my - 11*dpr, tw + 16*dpr, 20*dpr);
      ovCtx.fillStyle = dark > 0.5 ? "#f2efe9" : "#1e1d1a";
      ovCtx.textAlign = "center"; ovCtx.textBaseline = "middle";
      ovCtx.fillText(txt, mx, my - 1*dpr);
      ovCtx.restore();
    }
  }
}

// ---- Interaction ----
let dragging = false, moved = false, lx = 0, ly = 0;
canvas.addEventListener("pointerdown", e => {
  dragging = true; moved = false; lx = e.clientX; ly = e.clientY;
  canvas.setPointerCapture(e.pointerId);
});
canvas.addEventListener("pointermove", e => {
  if (!dragging) return;
  const dx = e.clientX - lx, dy = e.clientY - ly;
  if (Math.hypot(dx, dy) > 3) moved = true;
  lx = e.clientX; ly = e.clientY;
  state.yaw -= dx * 0.008;
  state.pitch = Math.max(-1.15, Math.min(1.15, state.pitch + dy * 0.007));
  renderFrame();
});
canvas.addEventListener("pointerup", e => {
  dragging = false;
  if (!moved) pickAtom(e.clientX, e.clientY);
});
canvas.addEventListener("wheel", e => {
  e.preventDefault();
  const minD = MOL_MAP[state.spec].default_dist * 0.36;
  const maxD = MOL_MAP[state.spec].default_dist * 2.1;
  state.dist = Math.max(minD, Math.min(maxD, state.dist * (1 + e.deltaY * 0.0011)));
  renderFrame();
}, { passive: false });

function pickAtom(cx, cy) {
  let best = null, bestZ = 9;
  for (const s of state.lastAtomScreen) {
    if (Math.hypot(cx - s.x, cy - s.y) <= s.r && s.z < bestZ) {
      bestZ = s.z; best = s.id;
    }
  }
  if (best === null) {
    if (!state.measureMode) { state.selectedId = null; state.measureIds = []; updateHUD(); renderFrame(); }
    return;
  }
  state.selectedId = best;
  if (state.measureMode) {
    if (state.measureIds.length >= 2) state.measureIds = [best];
    else if (!state.measureIds.includes(best)) state.measureIds.push(best);
  }
  updateHUD(); renderFrame();
}

  // Subtle override for ideal framed gallery distances above bottom dock
  const DEFAULT_DISTS = { bdna: 88.0, caffeine: 16.5, atp: 29.0 };
  document.querySelectorAll("[data-spec]").forEach(btn => btn.addEventListener("click", () => {
    state.spec = btn.dataset.spec;
    state.dist = DEFAULT_DISTS[state.spec] || MOL_MAP[state.spec].default_dist;
    state.pitch = state.spec === "bdna" ? 0.14 : 0.34;
    state.yaw = state.spec === "bdna" ? 0.42 : 0.28;
    if (state.spec !== "bdna" && (state.mode === "ribbon" || state.mode === "hbonds")) state.mode = "ball";
    if (state.spec === "bdna" && state.mode === "ball") state.mode = "ribbon";
    state.measureMode = false; state.selectedId = null; state.measureIds = [];
    updateHUD(); renderFrame();
  }));
document.querySelectorAll("[data-mode]").forEach(btn => btn.addEventListener("click", () => {
  state.mode = btn.dataset.mode;
  updateHUD(); renderFrame();
}));
document.getElementById("btnStage").addEventListener("click", () => {
  state.stage = state.stage === "gallery" ? "obsidian" : "gallery";
  updateHUD(); renderFrame();
});
document.getElementById("btnMeasure").addEventListener("click", () => {
  state.measureMode = !state.measureMode;
  if (!state.measureMode) state.measureIds = [];
  updateHUD(); renderFrame();
});
document.getElementById("btnSpin").addEventListener("click", () => {
  state.spin = !state.spin; updateHUD();
});
document.getElementById("btnReset").addEventListener("click", () => {
  const m = MOL_MAP[state.spec];
  state.yaw = state.spec === "bdna" ? 0.42 : 0.28;
  state.pitch = state.spec === "bdna" ? 0.14 : 0.34;
  state.dist = DEFAULT_DISTS[state.spec] || m.default_dist;
  state.measureMode = false; state.selectedId = null; state.measureIds = [];
  updateHUD(); renderFrame();
});

// Deterministic public API for QA / video capture / automated rubrics
window.molecularApp = {
  getState: () => ({ ...state }),
  setSpecimen: id => {
    if (!MOL_MAP[id]) return;
    state.spec = id; state.dist = DEFAULT_DISTS[id] || MOL_MAP[id].default_dist;
    state.measureMode = false; state.selectedId = null; state.measureIds = [];
    updateHUD(); renderFrame();
  },
  setMode: mode => { state.mode = mode; updateHUD(); renderFrame(); },
  setStage: stage => { state.stage = stage; updateHUD(); renderFrame(); },
  setCamera: (yaw, pitch, dist) => {
    state.spin = false;
    state.yaw = yaw; state.pitch = pitch;
    if (dist !== undefined) state.dist = dist;
    updateHUD(); renderFrame();
  },
  selectAtom: id => { state.selectedId = id; updateHUD(); renderFrame(); },
  measurePair: (a, b) => { state.measureMode = true; state.measureIds = [a, b]; state.selectedId = b; updateHUD(); renderFrame(); },
  renderNow: () => renderFrame(),
};
window.renderAtTime = t => {
  state.spin = false;
  state.yaw = 0.42 + t * 0.42;
  renderFrame();
};

updateHUD();
renderFrame();

let lastT = performance.now();
function loop(now) {
  const dt = Math.min(0.05, (now - lastT) / 1000);
  lastT = now;
  if (state.spin && !dragging) {
    state.yaw += dt * 0.22;
    renderFrame();
  }
  requestAnimationFrame(loop);
}
requestAnimationFrame(loop);
window.addEventListener("resize", renderFrame);
})();
</script>
</body>
</html>
"""

out = HERE / "index.html"
out.write_text(HTML.replace("__MOLECULES_JSON__", DATA), encoding="utf-8")
print(f"Built {out} ({out.stat().st_size / 1024:.1f} KB)")
