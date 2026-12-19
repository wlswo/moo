// 작은 움직임만 맡는다. 스크립트가 없어도 글과 그림은 모두 보인다.
(() => {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;

  // 머리: 내리면 아래 선
  const top = document.querySelector(".top");
  const onScroll = () => top.classList.toggle("scrolled", scrollY > 8);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // 언어: 바깥을 누르거나 Esc로 닫는다
  const lang = document.querySelector(".lang");
  if (lang) {
    document.addEventListener("click", (e) => { if (lang.open && !lang.contains(e.target)) lang.open = false; });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape" && lang.open) { lang.open = false; lang.querySelector("summary").focus(); }
    });
  }

  // 처음 보일 때 올라오기
  const seen = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      entry.target.classList.add("in");
      seen.unobserve(entry.target);
    }
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  document.querySelectorAll(".reveal").forEach((el) => seen.observe(el));

  // 1년 뒤 모이는 돈: 0부터 센다
  const chip = document.querySelector("[data-count]");
  if (chip && !reduce) {
    const out = chip.querySelector("b");
    const to = Number(chip.dataset.count);
    const fmt = new Intl.NumberFormat(chip.dataset.locale);
    const show = (n) => { out.textContent = chip.dataset.format.replace("{n}", fmt.format(n)); };
    show(0);
    setTimeout(() => {
      const start = performance.now();
      const tick = (now) => {
        const p = Math.min(1, (now - start) / 1500);
        show(Math.round(to * (1 - Math.pow(1 - p, 3))));
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }, 900);
  }

  // 이렇게 써요: 가운데에 온 글의 화면을 보여준다
  const steps = [...document.querySelectorAll(".step")];
  const shots = [...document.querySelectorAll(".tour-phone img")];
  if (steps.length && shots.length) {
    const pick = (key) => {
      steps.forEach((s) => s.classList.toggle("on", s.dataset.shot === key));
      shots.forEach((i) => i.classList.toggle("on", i.dataset.shot === key));
    };
    const middle = new IntersectionObserver((entries) => {
      for (const entry of entries) if (entry.isIntersecting) pick(entry.target.dataset.shot);
    }, { rootMargin: "-45% 0px -45% 0px" });
    steps.forEach((s) => middle.observe(s));
    pick(steps[0].dataset.shot);

    // 좁은 화면에서는 옆으로 넘긴다: 지금 카드를 점으로 보여준다
    const row = document.querySelector(".steps");
    const dots = document.querySelector(".dots");
    if (row && dots) {
      const buttons = steps.map((step, i) => {
        const b = document.createElement("button");
        b.type = "button";
        b.setAttribute("aria-label", step.querySelector("h3").textContent);
        b.addEventListener("click", () => row.scrollTo({ left: step.offsetLeft - (row.clientWidth - step.clientWidth) / 2, behavior: reduce ? "auto" : "smooth" }));
        dots.append(b);
        return b;
      });
      const current = (i) => buttons.forEach((b, j) => b.toggleAttribute("aria-current", i === j));
      const side = new IntersectionObserver((entries) => {
        for (const entry of entries) if (entry.isIntersecting) current(steps.indexOf(entry.target));
      }, { root: row, threshold: 0.6 });
      steps.forEach((s) => side.observe(s));
      current(0);
    }
  }

  // 첫 화면 휴대폰: 마우스 쪽으로 살짝 기운다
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

  // moo: 프로 줄에 올리거나 moo를 누르면 선글라스를 쓴다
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
