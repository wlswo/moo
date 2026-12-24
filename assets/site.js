// 작은 움직임만 맡는다. 스크립트가 없어도 글과 그림은 모두 보인다.
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;

  // ── 들어올 때 로고 ─────────────────────────────────────
  // 앱 스플래시(앱 레포 design/splash/reference/script.js)와 같은 길과 시간표로 손글씨 Moo를 그린다.
  const logo = (canvas) => {
    const INK = "#15171c", ACCENT = "#c6f36b", DOTS = "#c3c8d1", WEIGHT = 20, SHADOW = 7;
    const lerp = (a, b, v) => a + (b - a) * v;
    const inOut = (v) => (v < 0.5 ? 4 * v ** 3 : 1 - (2 - 2 * v) ** 3 / 2);
    const soft = (v) => v * v * (3 - 2 * v);
    const pop = (v) => 1 + 2.4 * (v - 1) ** 3 + 1.4 * (v - 1) ** 2;
    const track = (keys) => (time) => {
      if (time <= keys[0][0]) return keys[0][1];
      for (let i = 1; i < keys.length; i++) {
        const [at, value, ease = soft] = keys[i];
        const [from, start] = keys[i - 1];
        if (time < at) return lerp(start, value, ease((time - from) / (at - from)));
      }
      return keys.at(-1)[1];
    };
    const bezier = (points, steps = 40) => {
      const line = [points[0]];
      for (let i = 0; i + 3 < points.length; i += 3) {
        const [a, b, c, d] = points.slice(i, i + 4);
        for (let s = 1; s <= steps; s++) {
          const t = s / steps, u = 1 - t;
          line.push([0, 1].map((k) => u ** 3 * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t ** 3 * d[k]));
        }
      }
      return line;
    };
    const measure = (line) => {
      const at = [0];
      for (let i = 1; i < line.length; i++) at.push(at[i - 1] + Math.hypot(line[i][0] - line[i - 1][0], line[i][1] - line[i - 1][1]));
      return { line, at, length: at.at(-1) };
    };
    const M = bezier([
      [8, 90], [12, 66], [14, 46], [18, 26], [21, 10], [36, 8], [41, 24], [44, 36], [47, 46], [51, 58],
      [55, 44], [59, 30], [65, 17], [72, 4], [85, 8], [86, 24], [87, 48], [90, 68], [99, 90],
    ]);
    const ring = (x, y, rx, ry, tilt) => {
      const turn = (tilt * Math.PI) / 180, line = [];
      for (let a = -50; a >= -50 - 380; a -= 4) {
        const angle = (a * Math.PI) / 180;
        const [px, py] = [Math.cos(angle) * rx, Math.sin(angle) * ry];
        line.push([x + px * Math.cos(turn) - py * Math.sin(turn), y + px * Math.sin(turn) + py * Math.cos(turn)]);
      }
      return line;
    };
    const O1 = ring(133, 57, 17, 18.5, -14), O2 = ring(188, 70, 18.5, 16.5, 16);
    const LINE = bezier([[215, 106], [178, 112], [146, 109], [112, 113]]);
    const DOT = { x: 231, y: 81, radius: 10 };
    const BOUNDS = { left: -2, right: 241 + SHADOW, top: 0, bottom: 119 + SHADOW };
    const CENTER = [(BOUNDS.left + BOUNDS.right) / 2, (BOUNDS.top + BOUNDS.bottom) / 2];
    const arriving = bezier([[142, 64], [110, 66], [88, 112], [44, 115], [14, 117], [4, 112], M[0]]);
    const write = measure([...arriving, ...M]);
    const circling = bezier([[92, 44], [124, 44], [160, 42], [196, 44], [232, 47], [256, 58], [256, 78], [256, 98], [240, 102], LINE[0]]);
    const underline = measure([...circling, ...LINE]);
    const o1 = measure(O1), o2 = measure(O2);
    const arrive = measure(arriving).length, circled = measure(circling).length;
    const STROKES = [
      { path: write, tail: track([[0.23, 8], [0.8, arrive, inOut]]), head: track([[0.13, 8], [1.1, write.length]]), size: track([[0.17, 0.4], [0.35, 1]]) },
      { path: underline, tail: track([[0.23, 8], [0.87, circled, inOut]]), head: track([[0.13, 8], [0.99, underline.length]]), size: track([[0.17, 0.4], [0.35, 0.6]]), accent: true },
      { path: o1, head: track([[0.8, 0], [1.25, o1.length, inOut]]) },
      { path: o2, head: track([[1, 0], [1.45, o2.length, inOut]]) },
    ];
    const dotSize = track([[1.2, 0], [1.5, 1, pop]]);
    const lift = track([[1.38, 0], [1.68, 1, pop]]);
    const END = 1.7;

    const pen = canvas.getContext("2d");
    let unit = 1, dots;
    const resize = () => {
      const ratio = Math.min(devicePixelRatio || 1, 3);
      canvas.width = Math.round(canvas.clientWidth * ratio);
      canvas.height = Math.round(canvas.clientHeight * ratio);
      const width = Math.min(canvas.clientWidth * 0.62, 340) * ratio; // 휴대폰에서는 앱처럼, 넓은 화면에서는 340px까지
      unit = width / (BOUNDS.right - BOUNDS.left);
      const half = Math.max(2, Math.round(unit * 1.7)), size = Math.max(1, Math.round(half * 0.62));
      const tile = document.createElement("canvas");
      tile.width = tile.height = half * 2;
      const brush = tile.getContext("2d");
      brush.fillStyle = DOTS;
      brush.fillRect(0, 0, size, size);
      brush.fillRect(half, half, size, size);
      dots = pen.createPattern(tile, "repeat");
      dots.setTransform(new DOMMatrix().scale(1 / unit));
    };
    const stroke = ({ line, at, length }, from, to, size) => {
      const [a, b] = [Math.max(0, from), Math.min(length, to)];
      if (b - a < 0.05) return;
      const pointAt = (i, s) => {
        const v = (s - at[i - 1]) / (at[i] - at[i - 1] || 1);
        return [lerp(line[i - 1][0], line[i][0], v), lerp(line[i - 1][1], line[i][1], v)];
      };
      let i = 1;
      while (at[i] < a) i++;
      pen.beginPath();
      pen.moveTo(...pointAt(i, a));
      for (; at[i] < b; i++) pen.lineTo(...line[i]);
      pen.lineTo(...pointAt(i, b));
      pen.lineWidth = WEIGHT * size;
      pen.stroke();
    };
    const draw = (time) => {
      const { width, height } = canvas;
      pen.setTransform(1, 0, 0, 1, 0, 0);
      pen.clearRect(0, 0, width, height);
      pen.lineCap = pen.lineJoin = "round";
      const paint = (offset, ink, accent) => {
        const at = (size, center) => Math.round(size / 2 - center * unit + offset * unit);
        pen.setTransform(unit, 0, 0, unit, at(width, CENTER[0]), at(height, CENTER[1]));
        for (const { path, tail, head, size, accent: colored } of STROKES) {
          pen.strokeStyle = colored ? accent : ink;
          stroke(path, tail ? tail(time) : 0, head(time), size ? size(time) : 1);
        }
        const dot = dotSize(time);
        if (dot > 0) {
          pen.fillStyle = accent;
          pen.beginPath();
          pen.arc(DOT.x, DOT.y, DOT.radius * dot, 0, 2 * Math.PI);
          pen.fill();
        }
      };
      if (lift(time) > 0) paint(SHADOW * lift(time), dots, dots);
      paint(0, INK, ACCENT);
    };
    return { END, resize, draw };
  };

  // ── 로고 뒤에 퍼지는 물결 ─────────────────────────────
  // 로고가 다 그려지면 로고 자리에서 색의 고리가 화면 끝까지 퍼지고, 고리가 지나간 자리에 페이지가 드러난다.
  // 스플래시(흰 바탕과 로고)를 WebGL로 옮겨 그려서, 물결 바로 앞의 로고는 유리 너머처럼 밀리고 색이 갈라져 보인다.
  // WebGL2가 안 되면 false를 돌려주고, 그때는 스플래시가 그냥 흐려지며 걷힌다.
  const sweep = (intro, source, done) => {
    const TIME = 1250;
    const canvas = document.createElement("canvas");
    canvas.className = "sweep";
    canvas.width = source.width;
    canvas.height = source.height;
    const gl = canvas.getContext("webgl2", { alpha: true, premultipliedAlpha: true, antialias: false });
    if (!gl) return false;
    const VERT = `#version 300 es
void main() {
  vec2 p = vec2(float((gl_VertexID << 1) & 2), float(gl_VertexID & 2));
  gl_Position = vec4(p * 2. - 1., 0., 1.);
}`;
    const FRAG = `#version 300 es
precision highp float;
uniform vec2 uRes;
uniform float uT;
uniform sampler2D uLogo;
out vec4 frag;

float hash(vec2 p) { p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float noise(vec2 p) {
  vec2 i = floor(p), f = fract(p);
  f = f * f * (3. - 2. * f);
  return mix(mix(hash(i), hash(i + vec2(1., 0.)), f.x), mix(hash(i + vec2(0., 1.)), hash(i + vec2(1., 1.)), f.x), f.y);
}
// 흰 바탕 위의 로고
vec3 splash(vec2 at) { vec4 l = texture(uLogo, at / uRes); return l.rgb + (1. - l.a); }

void main() {
  vec2 f = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y);
  vec2 v = f - uRes * .5;
  float far = length(uRes) * .5;                 // 가장 먼 모서리까지
  float d = length(v);
  vec2 dir = v / max(d, 1.);
  float band = far * .46;                        // 고리의 두께
  float e = uT < .5 ? 2. * uT * uT : 1. - 2. * (1. - uT) * (1. - uT);
  float on = smoothstep(0., .12, uT);            // 처음 한순간은 스플래시 그대로
  // 가장자리가 물처럼 일렁인다
  float reach = e * (far + band * 1.2);
  float wave = noise(dir * 1.3 + uT * 1.1) - .5;
  float front = reach + wave * min(band * .16, reach * .22) * on;
  float x = (front - d) / band;                  // 0은 앞 가장자리, 1은 고리의 끝

  if (x < 0.) {
    // 물결 앞: 스플래시. 가장자리 가까이는 바깥으로 밀려 보이고 색이 갈라진다.
    float near = exp(x * 5.5) * on;
    vec2 at = f - dir * band * .075 * near;
    vec2 split = dir * band * .014 * near;
    vec3 c = vec3(splash(at - split).r, splash(at).g, splash(at + split).b);
    c = mix(c, vec3(.93, 1., .72), .7 * near * near);
    frag = vec4(c, 1.);
    return;
  }
  // 고리: 앞은 밝고, 라임에서 초록, 민트로 가며 옅어진다. 그 뒤는 비어서 페이지가 보인다.
  float t = x + (noise(v / far * 3.2 + uT * 1.6) - .5) * .3;
  vec3 c = mix(vec3(.93, 1., .72), vec3(.776, .953, .42), smoothstep(0., .2, t));
  c = mix(c, vec3(.56, .88, .43), smoothstep(.2, .55, t));
  c = mix(c, vec3(.42, .84, .68), smoothstep(.55, 1., t));
  c += (1. - smoothstep(0., .045, x)) * .32 * on;          // 앞 가장자리에 맺히는 빛
  float a = pow(1. - smoothstep(.1, 1., x), 1.7);
  frag = vec4(min(c, 1.) * a, a);
}`;
    const compile = (type, text) => {
      const shader = gl.createShader(type);
      gl.shaderSource(shader, text);
      gl.compileShader(shader);
      return gl.getShaderParameter(shader, gl.COMPILE_STATUS) ? shader : null;
    };
    const vert = compile(gl.VERTEX_SHADER, VERT), fragment = compile(gl.FRAGMENT_SHADER, FRAG);
    if (!vert || !fragment) return false;
    const program = gl.createProgram();
    gl.attachShader(program, vert);
    gl.attachShader(program, fragment);
    gl.linkProgram(program);
    if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return false;
    gl.useProgram(program);
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, true);
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, source);
    for (const [name, value] of [["MIN_FILTER", gl.LINEAR], ["MAG_FILTER", gl.LINEAR], ["WRAP_S", gl.CLAMP_TO_EDGE], ["WRAP_T", gl.CLAMP_TO_EDGE]]) {
      gl.texParameteri(gl.TEXTURE_2D, gl[`TEXTURE_${name}`], value);
    }
    gl.viewport(0, 0, canvas.width, canvas.height);
    gl.uniform2f(gl.getUniformLocation(program, "uRes"), canvas.width, canvas.height);
    const clock = gl.getUniformLocation(program, "uT");
    const paint = (t) => { gl.uniform1f(clock, t); gl.drawArrays(gl.TRIANGLES, 0, 3); };
    paint(0);
    intro.append(canvas);
    intro.classList.add("sweeping");   // 흰 바탕과 2D 로고를 걷는다(site.css). 이제 스플래시는 이 캔버스가 그린다.
    let from = 0;
    const frame = (now) => {
      from ||= now;
      const t = Math.min((now - from) / TIME, 1);
      paint(t);
      if (t < 1) requestAnimationFrame(frame);
      else done();
    };
    requestAnimationFrame(frame);
    return true;
  };

  const intro = document.querySelector(".intro");
  const begin = (then) => {
    if (!intro || !root.classList.contains("intro-on")) { intro?.remove(); return then(); }
    const canvas = intro.querySelector("canvas");
    const { END, resize, draw } = logo(canvas);
    resize();
    addEventListener("resize", resize);
    let time = 0, last = 0, raf = 0, done = false;
    const leave = () => { root.classList.remove("intro-on"); intro.remove(); removeEventListener("resize", resize); };
    // 다 그려졌으면(wave가 true) 물결이 퍼지며 걷힌다. 그리는 중에 누르거나 WebGL이 안 되면 그냥 흐려지며 걷힌다.
    const finish = (wave) => {
      if (done) return;
      done = true;
      cancelAnimationFrame(raf);
      try { sessionStorage.setItem("moo-intro", "1"); } catch (e) {}
      if (wave === true && sweep(intro, canvas, leave)) return then();
      intro.classList.add("out");
      then();
      setTimeout(leave, 600);
    };
    const frame = (now) => {
      time += last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      draw(Math.min(time, END));
      if (time < END + 0.3) raf = requestAnimationFrame(frame);
      else finish(true);
    };
    raf = requestAnimationFrame(frame);
    intro.addEventListener("click", finish);
    addEventListener("keydown", finish, { once: true });
  };

  // ── 머리와 언어 ────────────────────────────────────────
  const top = document.querySelector(".top");
  const onScroll = () => top.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  const lang = document.querySelector(".lang");
  if (lang) {
    document.addEventListener("click", (e) => { if (lang.open && !lang.contains(e.target)) lang.open = false; });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && lang.open) { lang.open = false; lang.querySelector("summary").focus(); }
    });
  }

  // ── 처음 보일 때 올라오기 ──────────────────────────────
  const start = () => {
    const seen = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("in");
        seen.unobserve(entry.target);
      }
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".reveal").forEach((el) => seen.observe(el));
    talk();
  };

  // ── 첫 화면 휴대폰: 대화가 차례로 돈다 ──────────────────
  // 입력 칸에 한 글자씩 쓰고, 보내면 내 말풍선이 되고, moo가 잠깐 생각한 뒤 답한다.
  const talk = () => {
    const chat = document.querySelector(".chat");
    if (!chat) return;
    const talks = [...chat.querySelectorAll(".talk")];
    const typed = chat.querySelector(".typed");
    const send = chat.querySelector(".send");
    if (reduce || talks.length === 0) {
      talks[0]?.classList.add("on");
      talks[0]?.querySelectorAll(".m").forEach((m) => m.classList.add("in"));
      return;
    }
    let visible = false;
    new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; }, { threshold: 0.2 }).observe(chat);
    const sleep = (ms) => new Promise((done) => setTimeout(done, ms));
    // 화면에 보일 때만 흐른다. 안 보이면 그 자리에서 기다린다.
    const wait = async (ms) => {
      await sleep(ms);
      while (!visible || document.hidden) await sleep(250);
    };
    const dots = document.createElement("p");
    dots.className = "m dots";
    dots.innerHTML = "<i></i><i></i><i></i>";
    // 앞의 대화는 다음 말을 보낼 때까지 남아 있다가, 보내는 순간 새 대화로 바뀐다.
    let before = null;
    const play = async (box) => {
      const [mine, ...replies] = box.querySelectorAll(".m");
      await wait(before ? 2800 : 500);
      const text = [...mine.textContent];
      const pace = text.some((c) => c > "\u2e7f") ? 85 : 42; // 한글과 가나는 천천히
      for (let i = 1; i <= text.length; i++) {
        typed.textContent = text.slice(0, i).join("");
        send.classList.add("ready");
        await sleep(pace);
      }
      await wait(420);
      send.classList.add("go");
      await sleep(130);
      typed.textContent = "";
      send.classList.remove("ready", "go");
      if (before) {
        before.classList.add("out");
        await sleep(300);
        before.classList.remove("on", "out");
        before.querySelectorAll(".m").forEach((m) => m.classList.remove("in"));
      }
      box.classList.add("on");
      mine.classList.add("in");
      for (const reply of replies) {
        await wait(380);
        box.append(dots);
        await wait(reply.classList.contains("rec") ? 700 : 950);
        dots.remove();
        reply.classList.add("in");
      }
      before = box;
    };
    (async () => { for (let i = 0; ; i = (i + 1) % talks.length) await play(talks[i]); })();
  };
  begin(start);

  // ── 앱 화면: 알약을 누르면 휴대폰 안의 영상이 바뀐다 ─────
  // 영상이 끝나면 다음 기능으로 넘어가고, 고른 알약의 밑줄이 영상이 지난 만큼 찬다.
  const stage = document.querySelector(".stage");
  const pills = [...document.querySelectorAll(".pill")];
  if (stage && pills.length) {
    const row = pills[0].parentElement;
    const shots = [...stage.querySelectorAll(".shot")];
    const videos = [...stage.querySelectorAll("video")];
    const of = (key) => videos.find((v) => v.dataset.shot === key);
    let active = pills[0].dataset.shot, inView = false, painting = 0;
    // 브라우저는 영상을 많이 줄여 그리면 글씨와 줄무늬가 깨진다. 그래서 같은 영상을 여러 크기로 두고(sizes.sh),
    // 화면에 그려지는 크기(확대 비율과 화면 밀도까지)에 가장 가까운 것을 쓴다.
    const SIZES = [340, 440, 560, 700, 880];
    const load = (video) => {
      const need = video.clientWidth * (devicePixelRatio || 1) * 0.95;
      const width = SIZES.find((w) => w >= need) || SIZES.at(-1);
      const url = `${video.dataset.src}${width === SIZES.at(-1) ? "" : `-${width}`}.mp4`;
      if (video.dataset.at === url) return false;
      video.dataset.at = url;
      video.src = url;
      return true;
    };
    const paint = () => {
      painting = 0;
      const video = of(active);
      if (!video || video.paused) return;
      if (video.duration) pills.find((p) => p.dataset.shot === active).style.setProperty("--p", (video.currentTime / video.duration).toFixed(4));
      painting = requestAnimationFrame(paint);
    };
    const sync = () => {
      for (const video of videos) {
        const on = video.dataset.shot === active && inView && !reduce && !document.hidden;
        if (!on) { if (!video.paused) video.pause(); continue; }
        if (video.paused) {
          load(video);
          video.preload = "auto";
          video.play().catch(() => {});
        }
      }
    };
    const pick = (key, center) => {
      active = key;
      for (const pill of pills) {
        const on = pill.dataset.shot === key;
        pill.classList.toggle("on", on);
        pill.setAttribute("aria-selected", on);
        pill.style.setProperty("--p", "0");
        // 좁은 화면에서는 고른 알약이 줄 가운데로 온다(페이지는 움직이지 않는다).
        if (on && center) row.scrollTo({ left: row.scrollLeft + pill.getBoundingClientRect().left - row.getBoundingClientRect().left - (row.clientWidth - pill.clientWidth) / 2, behavior: reduce ? "auto" : "smooth" });
      }
      shots.forEach((s) => s.classList.toggle("on", s.dataset.shot === key));
      for (const video of videos) {
        const on = video.dataset.shot === key;
        video.classList.toggle("on", on);
        if (on) { try { video.currentTime = 0; } catch (e) {} } else video.pause();
      }
      sync();
    };
    pills.forEach((pill) => pill.addEventListener("click", () => pick(pill.dataset.shot, true)));
    videos.forEach((video, i) => {
      video.addEventListener("playing", () => { if (!painting) painting = requestAnimationFrame(paint); });
      video.addEventListener("ended", () => pick(videos[(i + 1) % videos.length].dataset.shot, inView));
    });
    new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; sync(); }, { threshold: 0.25 }).observe(stage);
    document.addEventListener("visibilitychange", sync);
    // 확대 비율이나 창 크기가 바뀌면 맞는 크기의 영상으로 바꾼다.
    let settle = 0;
    addEventListener("resize", () => {
      clearTimeout(settle);
      settle = setTimeout(() => { const video = of(active); if (video && inView && load(video)) sync(); }, 250);
    });
  }

  // ── moo: 프로 줄에 올리거나 moo를 누르면 선글라스를 쓴다 ──
  const moo = document.querySelector(".moo-box .moo");
  if (moo) {
    moo.addEventListener("click", () => moo.classList.toggle("cool"));
    document.querySelectorAll("[data-shades]").forEach((el) => {
      const on = () => moo.classList.add("cool");
      const off = () => moo.classList.remove("cool");
      el.addEventListener("pointerenter", on);
      el.addEventListener("pointerleave", off);
      el.addEventListener("focus", on);
      el.addEventListener("blur", off);
    });
  }
})();
