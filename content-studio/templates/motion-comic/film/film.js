/* linkutm Link in Bio: "The momo truck that moves every day". Motion comic, 1920x1080 authored, 4K60 render.
   Every story shot = a Kling clip inside an inked panel; every app moment = the REAL Link in Bio renderer DOM (ui_bundle.js).
   Beats are anchored to the dialogue timestamps (caps.js, film time = VO + 0.15 s). Build runs inside MK.ready. */
window.buildFilm = function () {
  const DUR = 72.6;
  const $ = (s) => document.querySelector(s);
  const clamp = (x, a, b) => Math.max(a, Math.min(b, x));
  const NI = { immediateRender: false };
  MK.init({ root: "#root", seed: 5 });
  const tl = gsap.timeline({ paused: true });
  const G = window.GEO;
  const scenes = ["#sA", "#sB", "#sC", "#sD", "#sE", "#sF", "#sPage", "#sG", "#sH", "#sI", "#sK", "#sJ"];
  scenes.forEach((s, i) => { $(s).style.zIndex = 10 * (i + 1); });
  MK.hide(tl, scenes.slice(1));
  const hideAt = (s, t) => tl.set(s, { autoAlpha: 0 }, t);
  const showAt = (s, t) => tl.set(s, { autoAlpha: 1 }, t);
  const camXY = (p) => ({ x: -7 + p[0] * 0.9708, y: -85 + p[1] * 0.9708 });      // clip-css (1920x1080) -> cam px
  const stageXY = (p) => { const c = camXY(p); return { x: c.x + 35, y: c.y + 31 }; };
  const focusPush = (cam, p, t, dur, to, ease) => {                                // push toward a point (cam coords)
    tl.set(cam, { transformOrigin: `${p.x}px ${p.y}px` }, t);
    tl.fromTo(cam, { scale: 1 }, { scale: to, duration: dur, ease: ease || "sine.inOut", ...NI }, t);
    MK.note("secondary", "push", t);
  };
  const stamp = (sel, t, rot) => { tl.set(sel, { rotation: rot || 0 }, 0); MK.hide(tl, sel); MK.crunch(tl, sel, t, { from: 1.8, amp: 8 }); };
  const unstamp = (sel, t) => tl.to(sel, { scale: 0, autoAlpha: 0, duration: 0.16, ease: "power2.in" }, t);
  const hflash = (sel, t) => { tl.fromTo(sel, { scale: 0.15, opacity: 1 }, { scale: 1.6, opacity: 0, duration: 0.32, ease: "power2.out", ...NI }, t); };

  /* ---------------- real UI mounting (shadow roots, shared sheets) ---------------- */
  const PAGE_SHEET = new CSSStyleSheet(); PAGE_SHEET.replaceSync(UI.css);
  const ED_SHEET = new CSSStyleSheet(); ED_SHEET.replaceSync(UI.ecss);
  const q1 = (s) => (s || "").replace(/"/g, "'");
  function mountPage(host, name, mapImg) {
    const m = UI.meta[name]; const sr = host.attachShadow({ mode: "open" }); sr.adoptedStyleSheets = [PAGE_SHEET];
    sr.innerHTML = `<div class="__html ${m.htmlClass}" style="${q1(m.htmlStyle)}"><div class="__body ${m.bodyClass}" style="${q1(m.bodyStyle)}">${UI.pages[name]}</div></div>`;
    sr.querySelectorAll(".ph-iframe").forEach((d) => {
      d.style.position = "relative"; d.style.overflow = "hidden"; d.style.background = "#fff6e5";
      d.innerHTML = `<img src="assets/img/${mapImg || "map_night.svg"}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover" alt="">`;
    });
    // hide the Next dev-tools badge and floating widget the capture picked up
    sr.querySelectorAll("nextjs-portal,[data-nextjs-dev-tools-button],[data-next-badge-root]").forEach((e) => e.remove());
    return sr;
  }
  function mountEd(host, name) {
    const m = UI.emeta[name]; const sr = host.attachShadow({ mode: "open" }); sr.adoptedStyleSheets = [ED_SHEET];
    sr.innerHTML = `<div class="__html ${m.htmlClass}"><div class="__body ${m.bodyClass}" style="background:transparent">${UI.ed[name]}</div></div>`;
    return sr;
  }
  const leafText = (root, txt) => [...root.querySelectorAll("*")].find((e) => e.childElementCount === 0 && e.textContent.trim() === txt);
  function addPage(scr, name, map) {
    const o = document.createElement("div"); o.className = "pgO"; const h = document.createElement("div"); h.className = "pgH";
    o.appendChild(h); scr.insertBefore(o, scr.querySelector(".isl")); return { o, sr: mountPage(h, name, map) };
  }

  /* ================= A: HOOK 0 - 7.30 ================= */
  MK.push(tl, "#camA", 0, 7.3, { from: 1.0, to: 1.08 });
  const pinSvg = '<svg viewBox="0 0 84 110" width="84" height="110"><path d="M42 106 C 30 80 4 60 4 38 A 38 38 0 1 1 80 38 C 80 60 54 80 42 106Z" fill="#ff6200" stroke="#111" stroke-width="7"/><circle cx="42" cy="38" r="14" fill="#fff" stroke="#111" stroke-width="6"/></svg>';
  const pins = [];
  G.pinsA.forEach((p, i) => {
    const r = document.createElement("div"); r.className = "rig"; r.style.cssText = `left:${p[0] - 42}px;top:${p[1] + 60}px;width:84px;height:110px;z-index:22`;
    const e = document.createElement("div"); e.className = "pin"; e.innerHTML = pinSvg; r.appendChild(e); $("#camA").appendChild(r); pins.push(e);
    MK.idle(tl, r, 5.2, 2.0, { rot: 3, y: 10, period: 1.0 + 0.13 * i });
  });
  tl.set(pins, { autoAlpha: 0 }, 0);
  MK.stickers(tl, pins, VOT.two + 0.15, { stagger: 0.07 });

  /* A -> B: panel-split. A's frame is cut on two diagonal gutters and the strips fly apart, revealing panel 1 (C2a). */
  const T1 = 7.30;
  const P = { // panel polygons in stage px (28..1892, 24..916)
    full: [[28, 24], [1892, 24], [1892, 916], [28, 916]],
    p1: [[28, 24], [644, 24], [594, 916], [28, 916]],
    p2: [[656, 24], [1284, 24], [1234, 916], [606, 916]],
    p3: [[1296, 24], [1892, 24], [1892, 916], [1246, 916]],
  };
  const polyCss = (pts, ox, oy) => "polygon(" + pts.map((q) => `${q[0] - ox}px ${q[1] - oy}px`).join(",") + ")";
  const strips = [];
  [P.p1, P.p2, P.p3].forEach((poly, k) => {
    const s = document.createElement("div"); s.className = "slice"; s.style.zIndex = 40; s.style.clipPath = polyCss(poly, 28, 24);
    const c = $("#panelA").cloneNode(true); c.removeAttribute("id");
    c.querySelectorAll("video").forEach((v) => v.remove());
    c.style.left = "0px"; c.style.top = "0px";
    c.querySelector(".cam").removeAttribute("id"); c.querySelector(".cam").style.transform = "scale(1.08)";
    s.appendChild(c); $("#sA").appendChild(s); strips.push(s);
  });
  tl.set(strips, { autoAlpha: 0 }, 0);
  tl.set(strips, { autoAlpha: 1 }, T1);
  tl.set("#sA", { zIndex: 35 }, T1);                       // the flying strips must stay above panel 1
  tl.set("#panelA", { autoAlpha: 0 }, T1); tl.set("#pinsA", { autoAlpha: 0 }, T1);
  pins.forEach((p) => tl.set(p.parentNode, { autoAlpha: 0 }, T1));
  strips.forEach((s, k) => {
    tl.to(s, { y: k === 1 ? 1000 : -1000, rotation: k === 1 ? 4 : -4, duration: 0.55, ease: "power3.in" }, T1 + 0.04 * k);
  });
  MK.blur(tl, strips, T1, 0.6, { axis: "y", max: 16 });
  showAt("#sB", T1); hideAt("#sA", T1 + 0.7);
  MK.note("transition", "panel-split", T1);

  /* ================= B: SPOTS 7.30 - 13.05 ================= */
  // panel 1 starts full-frame (C2a: "Meet Raju"), shrinks into the left slice on "college gate"
  const morph = { u: 0 };
  const lerpPoly = (a, b, u) => a.map((q, i) => [q[0] + (b[i][0] - q[0]) * u, q[1] + (b[i][1] - q[1]) * u]);
  const gut = $("#gutPath");
  const drawGut = (u, show2, show3) => {
    const p1 = lerpPoly(P.full, P.p1, u);
    $("#pB1").style.clipPath = polyCss(p1, 28, 24);
    const path = (pts) => "M" + pts.map((q) => q.join(" ")).join(" L") + " Z";
    gut.setAttribute("d", path(p1) + (show2 ? " " + path(P.p2) : "") + (show3 ? " " + path(P.p3) : ""));
  };
  tl.fromTo(morph, { u: 0 }, { u: 1, duration: 0.42, ease: "power3.inOut", ...NI }, 10.22);
  tl.fromTo("#inB1", { x: 0 }, { x: G.offB[0], duration: 0.42, ease: "power3.inOut", ...NI }, 10.22);
  drawGut(0, false, false);
  const eIO = gsap.parseEase("power3.inOut");
  const gutFrame = (t) => {          // computed from the clock: the driver tween renders before later tweens, so never read their proxies
    if (t > 7.2 && t < 13.7) { const u = eIO(clamp((t - 10.22) / 0.42, 0, 1)); drawGut(u, u > 0.6, u > 0.6); }
  };
  tl.set("#pB2", { clipPath: polyCss(P.p2, 28, 24) }, 0); tl.set("#pB3", { clipPath: polyCss(P.p3, 28, 24) }, 0);
  tl.set("#inB2", { x: G.offB[1] }, 0); tl.set("#inB3", { x: G.offB[2] }, 0);
  tl.set(["#pB2", "#pB3"], { autoAlpha: 0 }, 0);
  tl.set("#pB2", { autoAlpha: 1 }, 11.15);
  tl.fromTo("#pB2", { x: 980 }, { x: 0, duration: 0.38, ease: "power3.out", ...NI }, 11.15);
  MK.blur(tl, "#pB2", 11.15, 0.38, { axis: "x", max: 18 });
  tl.set("#pB3", { autoAlpha: 1 }, 12.08);
  tl.fromTo("#pB3", { y: 980 }, { y: 0, duration: 0.38, ease: "power3.out", ...NI }, 12.08);
  MK.blur(tl, "#pB3", 12.08, 0.38, { axis: "y", max: 18 });
  MK.note("entrance", "panel-slide", 11.15);
  MK.push(tl, "#inB1", 7.3, 2.9, { from: 1.0, to: 1.05 });
  // sliding location pin: two label elements so each word rewrite owns fresh spans
  const lp = $("#locL"); lp.textContent = "";
  const la = document.createElement("span"), lb = document.createElement("span");
  la.style.cssText = lb.style.cssText = "display:inline-block;position:relative";
  lp.appendChild(la); lp.appendChild(lb);
  MK.rewrite(tl, la, "College gate", "Office park", 11.18);
  MK.rewrite(tl, lb, "Office park", "Night market", 12.12);
  tl.set(lb, { display: "none" }, 0); tl.set(lb, { display: "inline-block" }, 11.95); tl.set(la, { display: "none" }, 11.95);
  tl.set("#locPin", { x: 150, y: 50, autoAlpha: 0 }, 0);
  tl.set("#locPin", { autoAlpha: 1 }, 10.30);
  tl.fromTo("#locPin", { scale: 0 }, { scale: 1, duration: 0.3, ease: "back.out(2.2)", ...NI }, 10.30);
  tl.to("#locPin", { x: 790, duration: 0.42, ease: "power3.inOut" }, 11.12);
  tl.to("#locPin", { x: 1440, duration: 0.42, ease: "power3.inOut" }, 12.06);
  MK.idle(tl, "#pB1", 10.7, 2.3, { rot: 0.3, y: 3, period: 1.6 });

  /* B -> C: whip left */
  MK.whip(tl, "#sB", "#sC", 13.05, { dir: "left", dur: 0.5 });

  /* ================= C: GAG 13.05 - 20.75 ================= */
  stamp("#stHuh", 14.94, 8);
  unstamp("#stHuh", 16.2);
  // freeze-frame on the confused face: halftone + desaturate + caption box + push + tumbleweed keeps rolling
  tl.fromTo("#htC", { opacity: 0 }, { opacity: 0.55, duration: 0.12, ...NI }, 16.30);
  tl.fromTo("#frzC", { filter: "saturate(1)" }, { filter: "saturate(0.55) contrast(1.06)", duration: 0.12, ...NI }, 16.30);
  MK.note("entrance", "freeze-frame", 16.30);
  focusPush("#camC", camXY(G.buntyC), 16.30, 4.45, 1.32, "power1.inOut");
  MK.hide(tl, "#cbGag");
  MK.springIn(tl, "#cbGag", 16.55, { from: "left", dist: 260 });
  tl.set("#tumble", { x: -260, y: 640, autoAlpha: 1, rotation: 0 }, 0);
  tl.fromTo("#tumble", { x: -260, rotation: 0 }, { x: 1950, rotation: 900, duration: 4.4, ease: "none", ...NI }, 16.30);
  for (let k = 0; k < 6; k++) {
    tl.fromTo("#tumble", { y: 640 }, { y: 560, duration: 0.36, ease: "power2.out", yoyo: true, repeat: 1, ...NI }, 16.30 + k * 0.74);
  }
  MK.note("secondary", "tumbleweed", 16.30);

  /* C -> D: ink tear (jagged rip opens from the centre, cream paper edge) */
  function inkTear(outSel, inSel, t, dur) {
    dur = dur || 0.55;
    const edge = document.createElement("div");
    edge.style.cssText = `position:absolute;left:0;top:0;width:1920px;height:940px;background:#fff6e5;pointer-events:none;z-index:${parseInt($(inSel).style.zIndex) - 1}`;
    $("#stage").appendChild(edge);
    const p = { u: 0 }, N = 26;
    const jag = (k, ph) => 34 * Math.sin(k * 2.7 + ph) + 18 * Math.sin(k * 6.1 + ph * 2) + 10 * ((k * 37) % 7 - 3);
    const poly = (u, pad) => {
      const half = u * 1150 + pad; const L = [], R = [];
      for (let k = 0; k <= N; k++) { const y = (k / N) * 940; L.push(`${960 - half + jag(k, 0.3) * (0.4 + u)}px ${y}px`); R.push(`${960 + half + jag(k, 2.1) * (0.4 + u)}px ${y}px`); }
      return "polygon(" + L.concat(R.reverse()).join(",") + ")";
    };
    tl.set(edge, { autoAlpha: 0 }, 0);
    tl.set([inSel, edge], { autoAlpha: 1 }, t);
    tl.fromTo(p, { u: 0 }, { u: 1, duration: dur, ease: "power2.inOut", ...NI,
      onUpdate: () => { $(inSel).style.clipPath = poly(p.u, 0); edge.style.clipPath = poly(p.u, 16); } }, t);
    tl.set(inSel, { clipPath: "none" }, t + dur + 0.01);
    tl.set(edge, { autoAlpha: 0 }, t + dur + 0.01);
    tl.fromTo(outSel, { scale: 1 }, { scale: 1.05, duration: dur, ease: "power2.in", ...NI }, t);
    hideAt(outSel, t + dur + 0.02);
    MK.note("transition", "ink-tear", t);
  }
  tl.set("#sD", { clipPath: "polygon(960px 0px,960px 0px,960px 940px,960px 940px)" }, 0);
  inkTear("#sC", "#sD", 20.75);

  /* ================= D: PAIN 20.75 - 29.85 ================= */
  document.querySelectorAll("#sD .vid, #sD .frz").forEach((e) => (e.style.top = "-20px"));
  MK.idle(tl, "#camD", 20.75, 7.5, { rot: 0.45, y: 5, period: 0.5 });     // handheld runs through the freeze until the push (4K gate: no still > 1.2 s)
  stamp("#stBz1", 21.05, -10); unstamp("#stBz1", 22.3);
  stamp("#stBz2", 23.35, 7); unstamp("#stBz2", 24.6);
  ["#dm1", "#dm2", "#dm3", "#dm4"].forEach((d, i) => { MK.hide(tl, d); MK.stickers(tl, d, [25.40, 26.37, 27.47, 27.85][i]); });
  focusPush("#camD", { x: G.insetD[0], y: G.insetD[1] }, 28.25, 1.55, 2.05, "power2.inOut");
  MK.crane(tl, "#sD", "#sE", 29.85, { dir: "up", dur: 0.5 });

  /* ================= E: TURN 29.85 - 34.75 ================= */
  const qrE = camXY(G.qrE);
  focusPush("#camE", qrE, 32.3, 2.45, 1.42, "power1.inOut");
  stamp("#stSlap", 33.82, -9); hflash("#hfE", 33.82);
  MK.shake(tl, "#camE", 33.84, { amp: 9, dur: 0.18, note: false });
  stamp("#stDone", 34.14, 5);
  /* E -> F: iris opens from the QR sticker into the scan shot */
  const qrES = stageXY(G.qrE);
  const ir = { r: 0 };
  tl.set("#sF", { clipPath: `circle(0px at ${qrES.x}px ${qrES.y}px)` }, 0);
  showAt("#sF", 34.75);
  tl.fromTo(ir, { r: 0 }, { r: 2300, duration: 0.55, ease: "power3.in", ...NI,
    onUpdate: () => { $("#sF").style.clipPath = `circle(${ir.r}px at ${qrES.x}px ${qrES.y}px)`; } }, 34.75);
  tl.set("#sF", { clipPath: "none" }, 35.31);
  hideAt("#sE", 35.32);
  MK.note("transition", "iris-open", 34.75);

  /* ================= F: SCAN 34.75 - 36.95, then dive into the phone ================= */
  MK.push(tl, "#camF", 34.75, 1.6, { from: 1.0, to: 1.04 });
  const ph = G.phoneF;          // phone screen rect in cam px at the dive
  MK.zoomThrough(tl, "#camF", null, "#sPage", 36.35, { dur: 0.6, rect: { x: ph[0], y: ph[1], w: ph[2], h: ph[3] } });
  hideAt("#sF", 36.96);

  /* ================= F2: THE REAL PAGE 36.95 - 44.30 ================= */
  const pageF = addPage($("#scrF"), "raju_six", "map_night.svg");
  tl.fromTo("#burstF", { rotation: 0 }, { rotation: 24, duration: 8, ease: "none", ...NI }, 36.95);
  MK.note("secondary", "burst-rotate", 36.95);
  MK.idle(tl, "#rigF", 37.0, 7.3, { rot: 1.2, y: 8, period: 2.6 });
  MK.glare(tl, "#glF", 37.3, { dur: 1.0 });
  const blk = (t) => [...pageF.sr.querySelectorAll("[data-blk]")].find((e) => e.getAttribute("data-blk") === t);
  const hdr = blk("__header").parentElement, soc = hdr.nextElementSibling;
  const menuGrp = leafText(pageF.sr, "Steamed momos").closest("[data-blk]");
  const menuLbl = leafText(menuGrp, "Menu"), menuItems = [...menuGrp.querySelectorAll(".min-w-0")];
  const entries = [[hdr, 37.05], [soc, 37.25], [blk("Today: Night Market, Gate 2"), VOT.map - 0.03], [menuLbl, VOT.menu],
    ...menuItems.map((e, i) => [e, VOT.menu + 0.07 + i * 0.07]), [blk("Order on WhatsApp"), VOT.whatsapp], [blk("Tonight's special: Tandoori momos"), VOT.six]];
  entries.forEach(([e, t]) => { if (!e) { console.warn("block missing at", t); return; } tl.set(e, { autoAlpha: 0 }, 0); MK.springIn(tl, e, t, { dist: 70, stagger: 0 }); });
  ["#lb1", "#lb2", "#lb3"].forEach((l, i) => { MK.hide(tl, l); MK.springIn(tl, l, [VOT.map + 0.1, VOT.menu + 0.12, VOT.whatsapp + 0.1][i], { from: "right", dist: 160 }); });
  stamp("#stPop1", VOT.map, -8); unstamp("#stPop1", VOT.map + 0.9);
  stamp("#stPop2", VOT.menu, 6); unstamp("#stPop2", VOT.menu + 0.9);
  stamp("#stPop3", VOT.whatsapp, -5); unstamp("#stPop3", VOT.whatsapp + 0.9);
  MK.hide(tl, "#clock");
  MK.springIn(tl, "#clock", VOT.scheduled - 0.55, { from: "left", dist: 200 });
  MK.rewrite(tl, "#clockT", "5:59 PM", "6:00 PM", VOT.six - 0.02);
  hflash("#hfF", VOT.six);
  MK.shake(tl, "#clock", VOT.six + 0.04, { amp: 8, dur: 0.2, note: false });

  /* F2 -> G: card flip */
  MK.cardFlip(tl, "#sPage", "#sG", 44.42, { dur: 0.55 });
  hideAt("#sPage", 44.98);

  /* ================= G: EDIT 44.55 - 50.30 ================= */
  MK.hide(tl, "#mapCard");
  MK.springIn(tl, "#mapCard", 44.92, { from: "left", dist: 240 });
  MK.idle(tl, "#mapCard", 45.3, 2.0, { rot: 0.8, y: 5, period: 2.0 });
  MK.rewrite(tl, "#mapL", "Night Market · Gate 2", "Office Park · Block B", VOT.edits);
  const mw = { r: 0 };
  tl.fromTo(mw, { r: 0 }, { r: 120, duration: 0.45, ease: "power2.inOut", ...NI, onUpdate: () => { $("#mapB").style.clipPath = `circle(${mw.r}% at 50% 60%)`; } }, 46.30);
  MK.note("secondary", "halftone-wipe", 46.30);
  focusPush("#camG", camXY(G.qrG), 47.55, 2.7, 1.62, "power2.inOut");
  tl.to("#mapCard", { x: -620, rotation: -8, duration: 0.45, ease: "power3.in" }, 47.4);
  stamp("#stSame", VOT.qr11, -6);

  /* G -> H: match cut sticker -> sticker */
  MK.matchCut(tl, "#sG", "#sH", 50.30);

  /* ================= H: PAYOFF 50.30 - 54.55 ================= */
  const buH = camXY(G.buntyH);
  focusPush("#camH", buH, 50.30, 4.2, 1.10, "sine.inOut");
  const fv = $("#vC4f"); fv.style.width = (1864 * 1.9) + "px"; fv.style.height = (1048.5 * 1.9) + "px";
  fv.style.left = G.feetH[0] + "px"; fv.style.top = G.feetH[1] + "px";
  const ff = $("#feetFrz"); ff.style.width = fv.style.width; ff.style.height = fv.style.height; ff.style.left = fv.style.left; ff.style.top = fv.style.top;
  tl.set("#feet", { rotation: 4 }, 0); MK.hide(tl, "#feet");
  MK.springIn(tl, "#feet", 51.0, { from: "bottom", dist: 300 });
  stamp("#stFirst", 51.85, -7);
  // halftone confetti from Bunty's raised phone
  const COLS = ["#ff6200", "#ffd23f", "#3fa9f5", "#111111", "#ffffff"];
  const conf = [];
  const ph0 = stageXY(G.phoneH);
  for (let i = 0; i < 46; i++) {
    const d = document.createElement("div"); d.className = "conf"; d.style.background = COLS[i % 5]; d.style.border = "3px solid #111";
    d.style.left = ph0.x + "px"; d.style.top = ph0.y + "px"; $("#sH").appendChild(d); conf.push(d);
  }
  tl.set(conf, { autoAlpha: 0 }, 0);
  [50.45, 51.85].forEach((t0, b) => {
    conf.forEach((d, i) => {
      if (i % 2 !== b) return;
      const ang = MK.rand() * Math.PI * 2, sp = 260 + MK.rand() * 420;
      const dx = Math.cos(ang) * sp, dy = -Math.abs(Math.sin(ang)) * sp - 120;
      tl.set(d, { autoAlpha: 1, x: 0, y: 0, rotation: 0 }, t0);
      tl.to(d, { x: dx, y: dy, rotation: MK.rand() * 540, duration: 0.42, ease: "power2.out" }, t0);
      tl.to(d, { y: dy + 720 + MK.rand() * 200, x: dx * 1.25, rotation: "+=360", duration: 1.5, ease: "power1.in" }, t0 + 0.42);
    });
  });
  MK.note("entrance", "confetti", 50.45);
  /* H -> I: a momo flies into the lens */
  const mo = stageXY(G.windowH);
  tl.set("#momoFly", { x: mo.x - 100, y: mo.y - 85, scale: 0, autoAlpha: 0 }, 0);
  tl.set("#momoFly", { autoAlpha: 1 }, 54.05);
  tl.fromTo("#momoFly", { scale: 0, rotation: -20 }, { scale: 0.6, rotation: 8, duration: 0.3, ease: "back.out(2)", ...NI }, 54.05);
  tl.set("#sH", { zIndex: 105 }, 54.3);                    // H (with the momo) stays above I until the momo fills the lens
  MK.flyIntoLens(tl, "#momoFly", "#sI", 54.40, { dur: 0.55, scale: 16, out: "#sH" });
  tl.set("#momoFly", { x: 860, y: 385 }, 54.40);

  /* ================= I: PROOF 54.70 - 59.50 ================= */
  const rowsSr = mountEd($("#rowsO"), "rows");
  $("#rowsO").style.transform = "scale(1.43)";
  MK.hide(tl, "#insCard");
  MK.flipIn(tl, "#insCard", 54.95, { axis: "x", dur: 0.5 });
  const nums = [["214", 214], ["221", 221], ["148", 148], ["117", 117], ["302", 302], ["96", 96]];
  const numEls = {};
  nums.forEach(([s, v]) => { const e = leafText(rowsSr, s); if (e) { numEls[s] = e; MK.count(tl, e, 0, v, 55.0, 1.55, { ease: "power3.out" }); } });
  if (numEls["221"]) MK.count(tl, numEls["221"], 221, 224, 58.0, 1.3, { ease: "none" });
  if (numEls["302"]) MK.count(tl, numEls["302"], 302, 304, 58.2, 1.1, { ease: "none" });
  // ring round the Menu collection (measured from the mounted editor DOM, build-time layout, no seeks)
  {
    const a = leafText(rowsSr, "Steamed momos"), c = leafText(rowsSr, "Tandoori momos");
    let anc = a; while (anc && !(anc.contains(c) && anc.textContent.includes("Fried momos"))) anc = anc.parentElement;
    if (anc) {
      const R0 = anc.getBoundingClientRect(), B0 = $("#insCard .bd").getBoundingClientRect(), r = $("#menuRing");
      r.style.left = (R0.left - B0.left - 6) + "px"; r.style.top = (R0.top - B0.top - 6) + "px";
      r.style.width = (R0.width + 12) + "px"; r.style.height = (R0.height + 12) + "px";
    }
  }
  tl.fromTo("#menuRing", { opacity: 0, scale: 1.15 }, { opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2)", ...NI }, 57.29);
  stamp("#stPow", VOT.wins, -10);
  MK.impact(tl, VOT.wins, { target: "#insCard", cam: "#camI", x: 1400, y: 330, flash: 0.35, amp: 14 });
  MK.hide(tl, "#cbMenu"); MK.springIn(tl, "#cbMenu", 57.45, { from: "right", dist: 200 });
  MK.push(tl, "#camI", 54.7, 2.55, { from: 1.0, to: 1.03 });
  tl.fromTo("#camI", { scale: 1.03 }, { scale: 1.10, duration: 0.7, ease: "expo.out", ...NI }, 57.29);       // the one speed ramp
  MK.idle(tl, "#insCard", 57.6, 1.9, { rot: 0.6, y: 5, period: 1.8 });
  tl.set("#sK", { clipPath: "polygon(960px 0px,960px 0px,960px 940px,960px 940px)" }, 0);
  inkTear("#sI", "#sK", 59.50);

  /* ================= K: SHOWCASE 59.50 - 64.95 ================= */
  const looks = ["raju_six", "look_golden-hour", "look_submerged", "look_chroma-wave", "look_botanica", "look_sunset", "look_espresso", "look_blueprint-grid", "look_pigment"];
  const lk = looks.map((n) => addPage($("#scrK"), n, "map_night.svg"));
  lk.forEach((p, i) => { p.o.style.zIndex = 1 + i; if (i) tl.set(p.o, { clipPath: "circle(0% at 50% 45%)" }, 0); });
  const T_LOOK = 59.70, STEP = 0.135;
  lk.slice(1).forEach((p, i) => {
    const w = { r: 0 }, t = T_LOOK + i * STEP;
    tl.fromTo(w, { r: 0 }, { r: 80, duration: 0.13, ease: "power2.in", ...NI, onUpdate: () => { p.o.style.clipPath = `circle(${w.r}% at 50% 45%)`; } }, t);
  });
  MK.note("entrance", "theme-reskin", T_LOOK);
  MK.count(tl, "#thN", 1, 41, T_LOOK, 8 * STEP + 0.05, { ease: "none" });
  tl.set("#themeChip", { rotation: -4 }, 0); MK.hide(tl, "#themeChip");
  MK.springIn(tl, "#themeChip", 59.62, { from: "right", dist: 200 });
  tl.fromTo("#burstK", { rotation: 0 }, { rotation: -20, duration: 5.6, ease: "none", ...NI }, 59.5);
  MK.idle(tl, "#rigK", 59.6, 5.3, { rot: 1.0, y: 7, period: 2.2 });
  // Add-a-block picker + four real block types dealt onto the page
  mountEd($("#pickO"), "picker"); tl.set("#pickO", { scale: 0.64 }, 0);
  MK.hide(tl, "#pickCard");
  MK.springIn(tl, "#pickCard", VOT.any - 0.05, { from: "left", dist: 260 });
  const bnames = [["♪", "Music"], ["▶", "Video"], ["▦", "Collection"], ["@", "Email capture"]];
  const bc = bnames.map(([ic, nm], i) => {
    const d = document.createElement("div"); d.className = "bcard"; d.innerHTML = `<i>${ic}</i>${nm}`;
    d.style.left = "810px"; d.style.top = (330 + i * 92) + "px"; $("#sK").appendChild(d); return d;
  });
  tl.set(bc, { autoAlpha: 0 }, 0);
  MK.dealCards(tl, bc, VOT.any + 0.25, { fromX: -480, fromY: 60, stagger: 0.08 });
  tl.to("#pickCard", { x: -700, rotation: -10, duration: 0.4, ease: "power3.in" }, 61.95);
  // "Your own QR": the page folds into its QR (custom fold: shadow-root pages can't be cloned, so the strips mount their own copy)
  const T_FOLD = VOT.ownqr - 0.45, scrK = $("#scrK");
  const foldBox = document.createElement("div");
  foldBox.style.cssText = "position:absolute;left:0;top:0;width:382px;height:828px;perspective:1400px;z-index:40";
  scrK.appendChild(foldBox);
  const fstrips = [0, 1, 2].map((i) => {
    const s = document.createElement("div"); s.style.cssText = `position:absolute;left:0;top:${i * 276}px;width:382px;height:276.5px;overflow:hidden;backface-visibility:hidden`;
    const inner = document.createElement("div"); inner.style.cssText = `position:absolute;left:0;top:${-i * 276}px;width:382px;height:828px`;
    s.appendChild(inner); foldBox.appendChild(s); addPage(inner, "look_pigment", "map_night.svg");
    bc.forEach((b, k) => { const c = b.cloneNode(true); c.style.left = (810 - 769) + "px"; c.style.top = (330 + k * 92 - 56) + "px"; c.style.opacity = 1; c.style.visibility = "visible"; inner.appendChild(c); });
    return s;
  });
  const qrBox = document.createElement("div"); qrBox.id = "qrO"; scrK.appendChild(qrBox); qrBox.style.zIndex = 45; mountEd(qrBox, "qr");
  tl.set(foldBox, { autoAlpha: 0 }, 0); tl.set(qrBox, { autoAlpha: 0 }, 0);
  tl.set(foldBox, { autoAlpha: 1 }, T_FOLD);
  tl.set([...lk.map((p) => p.o)], { autoAlpha: 0 }, T_FOLD); tl.set(bc, { autoAlpha: 0 }, T_FOLD);
  fstrips.slice().reverse().forEach((s, k) => {
    const i = 2 - k;
    tl.to(s, { rotationX: i === 0 ? -90 : 90, transformOrigin: i === 0 ? "50% 100%" : "50% 0%", y: -i * 138, duration: 0.2, ease: "power2.in" }, T_FOLD + k * 0.12);
  });
  tl.to(foldBox, { scale: 0.6, duration: 0.36, ease: "power2.in" }, T_FOLD);
  tl.set(foldBox, { autoAlpha: 0 }, T_FOLD + 0.40);
  tl.set(qrBox, { autoAlpha: 1, transformPerspective: 1400 }, T_FOLD + 0.36);
  tl.fromTo(qrBox, { rotationY: -100, scale: 0.6 }, { rotationY: 0, scale: 1, duration: 0.38, ease: "back.out(1.7)", ...NI }, T_FOLD + 0.36);
  MK.note("transition", "fold", T_FOLD);
  stamp("#stQR", VOT.ownqr, -6);
  // own domain: address pill rewrites
  tl.set("#addr", { autoAlpha: 0 }, 0); tl.set("#addrTick", { scale: 0 }, 0);
  MK.springIn(tl, "#addr", 59.85, { from: "right", dist: 220 });
  MK.rewrite(tl, "#addrT", "lnkutm.me/rajumomos", "rajumomos.com", VOT.even);
  tl.to("#addrTick", { scale: 1, duration: 0.3, ease: "back.out(2.4)" }, VOT.domain + 0.25);
  /* K -> J: page sweep (2D: the comic page is peeled off up-left with a curling shadow edge, the drive-off lies beneath).
     A 3D rotationY page-turn blacked out the whole capture in the draft, so this stays 2D. */
  tl.set("#sK", { zIndex: 130 }, 65.1);
  showAt("#sJ", 65.15);
  tl.set("#sK", { transformOrigin: "0% 0%", boxShadow: "30px 30px 60px rgba(0,0,0,0)" }, 65.1);
  tl.to("#sK", { x: -2100, y: -260, rotation: -14, duration: 0.6, ease: "power3.in", boxShadow: "40px 40px 70px rgba(0,0,0,.55)" }, 65.15);
  MK.blur(tl, "#sK", 65.15, 0.6, { axis: "x", max: 14 });
  hideAt("#sK", 65.76);
  MK.note("transition", "page-sweep", 65.15);

  /* ================= J: CTA 64.95 - 72.6 ================= */
  MK.push(tl, "#camJ", 64.95, 7.6, { from: 1.0, to: 1.07 });
  tl.set(["#ctaPhone", "#ctaShadow"], { autoAlpha: 0 }, 0);
  MK.drop(tl, "#ctaPhone", VOT.lib - 0.3, { shadow: "#ctaShadow", height: 900, dur: 0.38 });
  tl.fromTo("#ctaLogo", { clipPath: "inset(0 100% 0 0)" }, { clipPath: "inset(0 0% 0 0)", duration: 0.5, ease: "power2.inOut", ...NI }, VOT.linkutm - 0.2);
  MK.note("entrance", "logo-reveal", VOT.linkutm - 0.2);
  MK.typeOn(tl, "#ctaUrl", "lnkutm.me/you", VOT.linkutm + 0.35, { cps: 22 });
  MK.hide(tl, "#ctaBtn");
  MK.springIn(tl, "#ctaBtn", VOT.claim - 0.3, { dist: 90 });
  tl.to("#ctaBtn", { scale: 0.9, duration: 0.08, ease: "power2.in" }, VOT.name - 0.06);
  tl.to("#ctaBtn", { scale: 1, duration: 0.3, ease: "elastic.out(1,0.5)" }, VOT.name + 0.02);
  tl.fromTo("#ctaRing", { opacity: 1, scale: 0.3 }, { opacity: 0, scale: 5, duration: 0.55, ease: "power2.out", ...NI }, VOT.name - 0.04);
  MK.idle(tl, "#camJ", VOT.name + 0.1, 72.6 - VOT.name - 0.1, { rot: 0.0, y: 2, period: 1.0 });

  /* ================= captions band (seek-safe: drawn from tl.time()) ================= */
  const cap = $("#cap"), box = $("#capBox"), tag = $("#capTag");
  let curCap = -1;
  const drawCap = () => {
    const t = tl.time();
    let k = -1;
    for (let i = 0; i < CAPS.length; i++) if (t >= CAPS[i].a && t < CAPS[i].b) { k = i; break; }
    if (k !== curCap) {
      curCap = k;
      if (k < 0) { cap.style.display = "none"; }
      else {
        const c = CAPS[k]; cap.style.display = "block";
        cap.className = c.spk === "NOOR" ? "" : "chr";
        tag.textContent = c.spk; box.textContent = c.w.map((x) => x[0]).join(" ");
      }
    }
    if (k >= 0) {
      const u = clamp((t - CAPS[k].a) / 0.16, 0, 1), e = 1 - Math.pow(1 - u, 3);
      const w = cap.offsetWidth;
      cap.style.transform = `translateX(${-w / 2}px) translateY(${(1 - e) * 16}px) scale(${0.9 + 0.1 * e}) rotate(${CAPS[k].spk === "NOOR" ? -0.6 : 0.8}deg)`;
    }
  };
  const drv = { v: 0 };
  tl.fromTo(drv, { v: 0 }, { v: 1, duration: DUR, ease: "none", onUpdate: () => { drawCap(); gutFrame(tl.time()); }, ...NI }, 0);
  return tl;
};
