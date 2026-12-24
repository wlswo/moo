// 첫 화면 휴대폰의 몸체를 WebGL로 그린다.
// 모델 파일은 없다. 휴대폰 모양(둥근 모서리의 판, 옆 버튼, 버튼 둘레의 틈)을 거리 함수로 적고,
// 픽셀마다 광선을 쏘아 금속과 유리의 반사, 벽에 지는 부드러운 그림자를 계산한다.
// 화면 안(대화)은 그대로 HTML이고, CSS의 3D 변환과 셰이더의 카메라를 같은 값으로 맞춰 겹친다.
// WebGL2가 없거나 셰이더가 실패하면 아무것도 하지 않는다(그때는 CSS로 그린 휴대폰이 보인다).
(() => {
  "use strict";
  const stage = document.querySelector(".hero-phone");
  const tilt = stage && stage.querySelector(".tilt");
  const phone = tilt && tilt.querySelector(".phone");
  if (!phone) return;

  const EYE = 5200;                                    // site.css의 .hero-phone perspective와 같은 값(px)
  const PAD = { left: 0.5, right: 0.5, top: 0.24, bottom: 0.56 };   // 휴대폰 둘레에 남기는 자리(폭에 대한 비율): 옆면과 그림자
  const REST = [12, 0.8];                             // 서 있는 각도(좌우, 위아래). 움직이지 않는다. site.css의 .tilt와 같은 값

  const VERT = `#version 300 es
void main() {
  vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2));
  gl_Position = vec4(p * 2. - 1., 0., 1.);
}`;

  // 길이의 단위는 휴대폰 폭(=1). 축은 CSS와 같다: x 오른쪽, y 아래, z 보는 사람 쪽. 앞 유리가 z=0이고 몸은 뒤로 T만큼.
  const FRAG = `#version 300 es
precision highp float;
uniform vec2 uRes, uCenter;
uniform float uW, uHh, uDist;
uniform mat3 uRot;
uniform int uSS;
out vec4 frag;

const float T = .115, RC = .1575, E = .042, LIP = .0085;   // 두께, 모서리 반지름, 가장자리 둥글림, 앞에서 보이는 금속 테두리
const float BZ = .019, PROT = .007, SINK = .02;           // 버튼: 폭의 절반, 튀어나온 높이, 몸 안으로 들어간 깊이
const float WALL = .34;                                    // 휴대폰 뒤 벽까지의 거리(그림자가 지는 곳)
const vec3 SUN = vec3(-.0999, -.5494, .8296);              // 그림자를 만드는 빛(조금 왼쪽, 위쪽 앞)
const vec3 UP = vec3(0., -1., 0.);

float rrect(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.)) + min(max(q.x, q.y), 0.) - r; }
float face(vec2 p) { return rrect(p, vec2(.5, uHh), RC); }
float body(vec3 p) {
  vec2 w = vec2(face(p.xy) + E, abs(p.z + T * .5) - T * .5 + E);
  return min(max(w.x, w.y), 0.) + length(max(w, 0.)) - E;
}
// 옆 버튼 하나. side는 -1 왼쪽, 1 오른쪽. cy와 len은 휴대폰 높이에 대한 비율(가운데가 0).
// 옆에서 보면 알약 모양이고, 바깥으로 lo부터 hi까지 차지한다.
float key(vec3 p, float side, float cy, float len, float grow, float lo, float hi, float f) {
  vec3 q = vec3((p.x - side * .5) * side, p.y - cy * 2. * uHh, p.z + T * .5);
  float r = BZ + grow;
  float d = length(vec2(max(abs(q.y) - (len * uHh + grow - r), 0.), q.z)) - r;
  vec2 w = vec2(d + f, abs(q.x - (lo + hi) * .5) - (hi - lo) * .5 + f);
  return min(max(w.x, w.y), 0.) + length(max(w, 0.)) - f;
}
// 왼쪽: 동작 버튼, 볼륨 둘. 오른쪽: 전원.
float keys(vec3 p, float grow, float lo, float hi, float f) {
  float a = min(key(p, -1., -.3045, .045, grow, lo, hi, f), key(p, -1., -.216, .076, grow, lo, hi, f));
  float b = min(key(p, -1., -.126, .076, grow, lo, hi, f), key(p, 1., -.1725, .115, grow, lo, hi, f));
  return min(a, b);
}
// 가장 가까운 면까지의 거리와 무엇인지(0 몸, 1 버튼)
vec2 map(vec3 p) {
  float b = body(p);
  if (b > .07) return vec2(b - .006, 0.);
  if (abs(p.x) < .42) return vec2(b, 0.);
  b = max(b, -keys(p, .0034, -.012, .1, 0.));     // 버튼 둘레의 틈
  float k = keys(p, 0., -SINK, PROT, .0042);
  return k < b ? vec2(k, 1.) : vec2(b, 0.);
}
vec3 normal(vec3 p) {
  const vec2 e = vec2(.0005, 0.);
  return normalize(vec3(map(p + e.xyy).x - map(p - e.xyy).x, map(p + e.yxy).x - map(p - e.yxy).x, map(p + e.yyx).x - map(p - e.yyx).x));
}
// 틈과 모서리의 어두움
float occ(vec3 p, vec3 n) {
  float a = 0., w = 1.;
  for (int i = 1; i <= 4; i++) { float h = .0032 * float(i); a += w * (h - map(p + n * h).x); w *= .6; }
  return clamp(1. - a / .011, 0., 1.);
}

// 스튜디오 조명: 방향 dir에 놓인 네모난 조명판(가장자리가 부드럽다)
float panel(vec3 r, vec3 dir, vec3 up, vec2 size, float soft) {
  float c = dot(r, dir);
  if (c <= 0.) return 0.;
  vec3 sx = normalize(cross(up, dir)), sy = cross(dir, sx);
  vec2 q = abs(vec2(dot(r, sx), dot(r, sy)) / c);
  vec2 a = 1. - smoothstep(size - soft, size + soft, q);
  return a.x * a.y;
}
vec3 sky(vec3 r) {
  float up = -r.y;
  vec3 c = mix(vec3(.012, .013, .016), vec3(.20, .21, .235), smoothstep(-.7, .85, up));
  c += vec3(.30, .42, .10) * .10 * smoothstep(.15, .95, -up);                                   // 바닥에서 올라오는 라임빛
  c += 7.0 * panel(r, normalize(vec3(-.955, -.04, .295)), UP, vec2(.085, 1.25), .035);          // 왼쪽의 긴 조명: 테두리에 밝은 줄
  c += .95 * panel(r, normalize(vec3(-.80, -.04, -.60)), UP, vec2(.20, 1.4), .20);             // 왼쪽 뒤: 옆면을 은은하게
  c += 3.4 * panel(r, normalize(vec3(-.36, -.04, -.93)), UP, vec2(.045, 1.2), .03);             // 뒤쪽의 가는 줄
  c += 2.4 * panel(r, normalize(vec3(.46, -.08, -.885)), UP, vec2(.16, 1.3), .10);              // 오른쪽 뒤: 오른쪽 테두리
  c += 3.0 * panel(r, normalize(vec3(.0, -.975, .22)), vec3(0., 0., 1.), vec2(1.1, .26), .14);  // 위
  c += .5 * panel(r, normalize(vec3(.0, .97, .24)), vec3(0., 0., 1.), vec2(1.0, .3), .2);       // 아래(약하게)
  return c;
}
// 가까이 있는 조명처럼: 휴대폰의 위쪽과 아래쪽이 조명을 다른 각도로 본다
vec3 env(vec3 pw, vec3 r) {
  const float R = 3.2;
  float b = dot(pw, r);
  float t = -b + sqrt(max(b * b - dot(pw, pw) + R * R, 0.));
  return sky(normalize(pw + r * t));
}
vec3 tone(vec3 c) { c = 1. - exp(-c * 1.55); return pow(c, vec3(1. / 2.2)); }

vec3 shade(vec3 p, vec3 rd, float id) {
  vec3 nl = normal(p);
  vec3 n = uRot * nl, v = uRot * rd, pw = uRot * p;
  float c = clamp(dot(n, -v), 0., 1.);
  float fres = pow(1. - c, 5.);
  vec3 e = env(pw, reflect(v, n));
  float f2 = face(p.xy);
  vec3 col;
  if (id < .5 && f2 < -LIP && p.z > -T * .5) {
    // 앞 유리(가장자리는 살짝 굽어 있다). 금속과 만나는 곳은 어두운 틈.
    float seam = 1. - smoothstep(.0006, .0024, -LIP - f2);
    col = e * (.04 + .96 * fres) * (1. - .85 * seam);
  } else if (id < .5 && f2 < -LIP) {
    col = vec3(.035, .036, .04) + e * (.03 + .4 * fres) * .35;          // 뒤 유리(무광)
  } else {
    // 티타늄 테두리와 버튼. 안테나 줄은 반사가 적은 띠.
    vec3 f0 = vec3(.118, .121, .134);
    col = e * mix(f0, vec3(1.), fres);
    float side = (1. - smoothstep(.0024, .0036, abs(abs(p.y) - (uHh - .2)))) * step(.45, abs(p.x));
    float ends = (1. - smoothstep(.0024, .0036, abs(abs(p.x) - .28))) * step(uHh - .05, abs(p.y));
    col = mix(col, vec3(.014) + e * .045, max(side, ends) * (1. - id));
  }
  return col * occ(p, nl);
}

vec4 at(vec2 f) {
  vec2 p = (f - uCenter) / uW;
  vec3 ro = vec3(0., 0., uDist), rd = normalize(vec3(p, -uDist));
  mat3 inv = transpose(uRot);
  vec3 lo = inv * ro, ld = inv * rd;
  float px = 1.2 / uW;
  vec3 bmin = vec3(-.512, -uHh - .006, -T - .006), bmax = vec3(.512, uHh + .006, .006);
  vec4 col = vec4(0.);

  // 몸체
  vec3 id3 = 1. / (ld + vec3(1e-7));
  vec3 t1 = (bmin - lo) * id3, t2 = (bmax - lo) * id3;
  vec3 ta = min(t1, t2), tb = max(t1, t2);
  float tn = max(max(ta.x, ta.y), ta.z), tf = min(min(tb.x, tb.y), tb.z);
  if (tn < tf) {
    float t = tn, best = 1e9, bt = tn, id = 0.;
    bool hit = false;
    for (int i = 0; i < 80; i++) {
      vec2 m = map(lo + ld * t);
      if (m.x < best) { best = m.x; bt = t; id = m.y; }
      if (m.x < .00022) { hit = true; break; }
      t += m.x;
      if (t > tf) break;
    }
    if (hit || best < px) {
      float cov = hit ? 1. : 1. - best / px;       // 윤곽선은 스친 거리만큼만 칠한다
      col = vec4(tone(shade(lo + ld * bt, ld, id)), 1.) * cov;
    }
  }
  if (col.a > .999) return col;

  // 뒤 벽에 지는 그림자
  vec3 qw = ro + rd * ((-WALL - ro.z) / rd.z);
  vec3 so = inv * qw, sd = inv * SUN;
  vec3 is3 = 1. / (sd + vec3(1e-7));
  vec3 s1 = (bmin - .42 - so) * is3, s2 = (bmax + .42 - so) * is3;
  vec3 sa = min(s1, s2), sb = max(s1, s2);
  float sn = max(max(sa.x, sa.y), sa.z), sf = min(min(sb.x, sb.y), sb.z);
  float lit = 1.;
  if (sn < sf && sf > 0.) {
    float t = max(sn, .02);
    for (int i = 0; i < 30; i++) {
      float h = body(so + sd * t);
      lit = min(lit, 2.3 * h / t);
      t += clamp(h, .012, .2);
      if (lit < .004 || t > sf) break;
    }
    lit = smoothstep(0., .8, lit);
  }
  float edge = min(min(f.x, uRes.x - f.x), min(f.y, uRes.y - f.y)) / uW;
  float a = .17 * (1. - lit) * smoothstep(0., .12, edge);
  return col + vec4(vec3(.05, .07, .12) * a, a) * (1. - col.a);
}

void main() {
  vec2 f = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y);
  vec4 sum = vec4(0.);
  float n = float(uSS);
  for (int j = 0; j < uSS; j++) for (int i = 0; i < uSS; i++) sum += at(f + (vec2(float(i), float(j)) + .5) / n - .5);
  frag = sum / (n * n);
}`;

  const canvas = document.createElement("canvas");
  canvas.className = "shell";
  canvas.setAttribute("aria-hidden", "true");
  const gl = canvas.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false });
  if (!gl) return;

  const compile = (type, source) => {
    const shader = gl.createShader(type);
    gl.shaderSource(shader, source);
    gl.compileShader(shader);
    if (gl.getShaderParameter(shader, gl.COMPILE_STATUS)) return shader;
    console.warn("phone shader:", gl.getShaderInfoLog(shader));
    return null;
  };
  const vert = compile(gl.VERTEX_SHADER, VERT);
  const fragShader = compile(gl.FRAGMENT_SHADER, FRAG);
  if (!vert || !fragShader) return;
  const program = gl.createProgram();
  gl.attachShader(program, vert);
  gl.attachShader(program, fragShader);
  gl.linkProgram(program);
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) { console.warn("phone shader:", gl.getProgramInfoLog(program)); return; }
  gl.useProgram(program);
  const at = Object.fromEntries(["uRes", "uCenter", "uW", "uHh", "uDist", "uRot", "uSS"].map((name) => [name, gl.getUniformLocation(program, name)]));

  // 캔버스를 휴대폰 뒤에 깔고, CSS로 그린 테두리와 옆면은 숨긴다(site.css의 .gl)
  stage.insertBefore(canvas, tilt);
  stage.classList.add("gl");
  tilt.style.transform = `rotateY(${REST[0]}deg) rotateX(${REST[1]}deg)`;
  canvas.addEventListener("webglcontextlost", () => { stage.classList.remove("gl"); tilt.style.transform = ""; canvas.remove(); alive = false; });

  let alive = true;
  let drawn = "";                 // 마지막으로 그린 크기(같으면 다시 그리지 않는다)

  // 휴대폰은 한 각도로 서 있고 움직이지 않는다. 그래서 크기가 바뀔 때만 다시 그린다.
  const draw = () => {
    const w = phone.offsetWidth, h = phone.offsetHeight;
    if (!alive || !w || !h) return;
    const left = Math.round(stage.clientWidth / 2 - (0.5 + PAD.left) * w);
    const top = Math.round(-PAD.top * w);
    const boxW = Math.ceil((1 + PAD.left + PAD.right) * w), boxH = Math.ceil(h + (PAD.top + PAD.bottom) * w);
    const scale = Math.min(devicePixelRatio || 1, 2);
    const width = Math.round(boxW * scale), height = Math.round(boxH * scale);
    const key = [w, h, left, width, height].join();
    if (key === drawn) return;
    drawn = key;
    canvas.style.cssText = `left:${left}px;top:${top}px;width:${boxW}px;height:${boxH}px`;
    canvas.width = width;
    canvas.height = height;
    const a = REST[0] * Math.PI / 180, b = REST[1] * Math.PI / 180;
    const ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(b), sb = Math.sin(b);
    // CSS의 rotateY(a) rotateX(b)와 같은 행렬(열 순서)
    const rot = [ca, 0, -sa, sa * sb, cb, ca * sb, sa * cb, -sb, ca * cb];
    gl.viewport(0, 0, width, height);
    gl.uniform2f(at.uRes, width, height);
    gl.uniform2f(at.uCenter, (stage.clientWidth / 2 - left) * scale, (h / 2 - top) * scale);
    gl.uniform1f(at.uW, w * scale);
    gl.uniform1f(at.uHh, h / w / 2);
    gl.uniform1f(at.uDist, EYE / w);
    gl.uniformMatrix3fv(at.uRot, false, rot);
    gl.uniform1i(at.uSS, 2);        // 픽셀마다 네 번 쏘아 윤곽을 또렷하게
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };

  draw();
  addEventListener("resize", draw);
  new ResizeObserver(draw).observe(phone);
})();
