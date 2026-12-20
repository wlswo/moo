// 작은 움직임만 맡는다. 스크립트가 없어도 글과 그림은 모두 보인다.
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const root = document.documentElement;

  // ── 들어올 때 로고 ─────────────────────────────────────
  // 앱 스플래시(앱 레포 design/splash/reference/script.js)와 같은 길과 시간표로 손글씨 Moo를 그린다.
  const logo = (canvas) => {
    const INK = "#f4f4f5", ACCENT = "#c6f36b", DOTS = "#85878f", WEIGHT = 20, SHADOW = 7;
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

  const intro = document.querySelector(".intro");
  const begin = (then) => {
    if (!intro || !root.classList.contains("intro-on")) { intro?.remove(); return then(); }
    const canvas = intro.querySelector("canvas");
    const { END, resize, draw } = logo(canvas);
    resize();
    addEventListener("resize", resize);
    let time = 0, last = 0, raf = 0, done = false;
    const finish = () => {
      if (done) return;
      done = true;
      cancelAnimationFrame(raf);
      try { sessionStorage.setItem("moo-intro", "1"); } catch (e) {}
      intro.classList.add("out");
      then();
      setTimeout(() => { root.classList.remove("intro-on"); intro.remove(); removeEventListener("resize", resize); }, 600);
    };
    const frame = (now) => {
      time += last ? Math.min(0.05, (now - last) / 1000) : 0;
      last = now;
      draw(Math.min(time, END));
      if (time < END + 0.45) raf = requestAnimationFrame(frame);
      else finish();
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

  // ── 처음 보일 때 올라오기, 1년 뒤 모이는 돈 세기 ─────────
  const start = () => {
    const seen = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (!entry.isIntersecting) continue;
        entry.target.classList.add("in");
        seen.unobserve(entry.target);
      }
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    document.querySelectorAll(".reveal").forEach((el) => seen.observe(el));

    const chip = document.querySelector("[data-count]");
    if (chip && !reduce) {
      const out = chip.querySelector("b");
      const to = Number(chip.dataset.count);
      const fmt = new Intl.NumberFormat(chip.dataset.locale);
      const show = (n) => { out.textContent = chip.dataset.format.replace("{n}", fmt.format(n)); };
      show(0);
      setTimeout(() => {
        const t0 = performance.now();
        const tick = (now) => {
          const p = Math.min(1, (now - t0) / 1500);
          show(Math.round(to * (1 - Math.pow(1 - p, 3))));
          if (p < 1) requestAnimationFrame(tick);
        };
        requestAnimationFrame(tick);
      }, 900);
    }
  };
  begin(start);

  // ── 기능: 휴대폰 안에서 그 기능이 움직인다 ──────────────
  const tour = document.querySelector(".tour");
  const steps = [...document.querySelectorAll(".step")];
  const stack = [...document.querySelectorAll(".tour-phone video")];
  const narrow = matchMedia("(max-width: 900px)");
  let inView = false, active = steps[0]?.dataset.shot, card = 0;

  // 영상 밑의 얇은 흰 줄: 돌고 있는 영상이 지난 만큼 찬다. 넓은 화면은 오른쪽 휴대폰 밑 하나, 좁은 화면은 카드마다.
  const lines = new Map();
  stack.forEach((v) => lines.set(v, document.querySelector(".tour-phone .play i")));
  steps.forEach((s) => { const v = s.querySelector("video"); if (v) lines.set(v, s.querySelector(".play i")); });
  let painting = 0;
  const paint = () => {
    painting = 0;
    let again = false;
    for (const [v, line] of lines) {
      if (v.paused || !line) continue;
      if (v.duration) line.style.setProperty("--p", (v.currentTime / v.duration).toFixed(4));
      again = true;
    }
    if (again) painting = requestAnimationFrame(paint);
  };
  lines.forEach((_, v) => v.addEventListener("playing", () => { if (!painting) painting = requestAnimationFrame(paint); }));

  const run = (video, on) => {
    if (!on || reduce || !inView) { if (!video.paused) video.pause(); return; }
    if (video.paused) {
      video.preload = "auto";
      video.currentTime = 0;
      lines.get(video)?.style.setProperty("--p", "0");
      video.play().catch(() => {});
    }
  };
  const sync = () => {
    if (narrow.matches) {
      stack.forEach((v) => run(v, false));
      steps.forEach((s, i) => run(s.querySelector("video"), i === card));
    } else {
      steps.forEach((s) => run(s.querySelector("video"), false));
      stack.forEach((v) => run(v, v.dataset.shot === active));
    }
  };
  if (tour && steps.length) {
    new IntersectionObserver(([entry]) => { inView = entry.isIntersecting; sync(); }, { threshold: 0.15 }).observe(tour);
    narrow.addEventListener("change", sync);
    document.addEventListener("visibilitychange", () => { if (document.hidden) [...stack, ...steps.map((s) => s.querySelector("video"))].forEach((v) => v.pause()); else sync(); });

    // 넓은 화면: 가운데에 온 글의 기능을 오른쪽 휴대폰에서 처음부터 보여준다.
    const pick = (key) => {
      if (key === active && stack.some((v) => v.classList.contains("on"))) return;
      active = key;
      steps.forEach((s) => s.classList.toggle("on", s.dataset.shot === key));
      stack.forEach((v) => {
        v.classList.toggle("on", v.dataset.shot === key);
        if (v.dataset.shot !== key) v.pause();
      });
      sync();
    };
    const middle = new IntersectionObserver((entries) => {
      for (const entry of entries) if (entry.isIntersecting) pick(entry.target.dataset.shot);
    }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach((s) => middle.observe(s));
    steps[0].classList.add("on");

    // 좁은 화면: 옆으로 넘기는 카드. 보이는 카드의 영상만 돌고, 점으로 자리를 보여준다.
    const row = document.querySelector(".steps");
    const dots = document.querySelector(".dots");
    const buttons = steps.map((step) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", step.querySelector("h3").textContent);
      b.addEventListener("click", () => row.scrollTo({ left: step.offsetLeft - (row.clientWidth - step.clientWidth) / 2, behavior: reduce ? "auto" : "smooth" }));
      dots.append(b);
      return b;
    });
    const current = (i) => {
      card = i;
      buttons.forEach((b, j) => b.toggleAttribute("aria-current", i === j));
      sync();
    };
    const side = new IntersectionObserver((entries) => {
      for (const entry of entries) if (entry.isIntersecting) current(steps.indexOf(entry.target));
    }, { root: row, threshold: 0.6 });
    steps.forEach((s) => side.observe(s));
    buttons[0].toggleAttribute("aria-current", true);
  }

  // ── 첫 화면 휴대폰: 마우스 쪽으로 살짝 기운다 ───────────
  const tilt = document.querySelector(".tilt");
  const hero = document.querySelector(".hero");
  if (tilt && hero && !reduce && matchMedia("(pointer: fine)").matches) {
    hero.addEventListener("pointermove", (e) => {
      const r = hero.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - 0.5;
      const y = (e.clientY - r.top) / r.height - 0.5;
      tilt.style.setProperty("--rx", `${(-y * 7).toFixed(2)}deg`);
      tilt.style.setProperty("--ry", `${(x * 9).toFixed(2)}deg`);
    });
    hero.addEventListener("pointerleave", () => {
      tilt.style.setProperty("--rx", "0deg");
      tilt.style.setProperty("--ry", "0deg");
    });
  }

  // ── moo: 프로 줄에 올리거나 moo를 누르면 선글라스를 쓴다 ──
  const moo = document.querySelector(".moo");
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
