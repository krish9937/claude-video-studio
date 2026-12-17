/* boxed-keyword.js: word-synced "kicker / BOXED KEYWORD / tail" captions, on-twos collage, ghost-word cards.
   Deterministic + seek-safe (GSAP 3). Style guide: ../../references/style-boxed-keyword-teaser.md */
(function () {
  const F2 = 2 / 25; // one pose = 2 frames at 25 fps ("on twos"); use BK.init({fps}) for other rates
  const BK = { pose: F2, lead: 0.04 };
  BK.init = (o) => { if (o.fps) BK.pose = (o.fps >= 50 ? 4 : 2) / o.fps; if (o.lead != null) BK.lead = o.lead; };
  // Wait for the real font before measuring. Never wait on requestAnimationFrame (HyperFrames virtualises time).
  BK.ready = (fn) => document.fonts.load("100px Anton").then(() => document.fonts.ready).then(fn);
  // Any ease, held in 2-frame poses.
  BK.twos = (ease, dur) => {
    const e = gsap.parseEase(ease), n = Math.max(1, Math.round(dur / BK.pose));
    return (p) => (p >= 1 ? 1 : e(Math.floor(p * n + 1e-6) / n));
  };
  const el = (cls, parent, txt) => { const d = document.createElement("div"); d.className = cls; if (txt != null) d.textContent = txt; parent.appendChild(d); return d; };
  const show = (tl, n, t) => { gsap.set(n, { opacity: 0 }); tl.set(n, { opacity: 1 }, Math.max(0, t)); };

  /* Caption block. c = { start, end, kicker:[[word,t],...], key:[text,t], tail:[[word,t],...] }
     Words appear with NO animation, at their final position (layout is reserved), `lead` s before the voice.
     Key size = fill the column `colW`, capped at `maxKey` px, so short words go taller and long ones stay in. */
  BK.caption = (tl, host, c, o = {}) => {
    const colW = o.colW || 984, maxKey = o.maxKey || 330;
    const b = el("bk-block", host);
    const line = (cls, words) => { const l = el(cls, b); words.forEach(([w, t]) => { const s = document.createElement("span"); s.textContent = w; l.appendChild(s); l.appendChild(document.createTextNode(" ")); show(tl, s, t - BK.lead); }); return l; };
    if (c.kicker) line("bk-line bk-kicker", c.kicker);
    const box = el("bk-key", b), inner = el("bk-key-t", box, c.key[0]);
    inner.style.fontSize = "100px";
    const pad = 32, size = Math.min(maxKey, (100 * (colW - 2 * pad)) / inner.offsetWidth);
    inner.style.fontSize = size + "px";
    show(tl, box, c.key[1] - BK.lead);
    if (c.tail) line("bk-line bk-tail", c.tail);
    gsap.set(b, { opacity: 0 });
    tl.set(b, { opacity: 1 }, Math.max(0, c.start - BK.lead)).set(b, { opacity: 0 }, c.end);
    return b;
  };

  /* Ghost-word card: colour card + giant tone-on-tone word + B&W cut-out. Drifts in on twos, then HARD-CUTS away. */
  BK.card = (tl, card, t, end, o = {}) => {
    const w = card.querySelector(".bk-ghost");
    if (w) { w.style.fontSize = "100px"; w.style.fontSize = (100 * card.clientWidth * 0.86) / w.offsetWidth + "px"; }
    gsap.set(card, { opacity: 0 });
    tl.set(card, { opacity: 1 }, t)
      .fromTo(card, { x: o.fromX == null ? 60 : o.fromX, y: 14 }, { x: 0, y: 0, duration: 0.4, ease: BK.twos("expo.out", 0.4), immediateRender: false }, t)
      .set(card, { opacity: 0 }, end);
  };

  /* Collage: B&W satellites slide out from BEHIND the colour hero, then tuck back in. Hero pictures swap with hard cuts.
     swaps = [[imgEl, t], ...] (one per spoken example; first one = start). */
  BK.collage = (tl, root, hero, sats, swaps, t, end) => {
    gsap.set(root, { opacity: 0 });
    tl.set(root, { opacity: 1 }, t).set(root, { opacity: 0 }, end);
    tl.fromTo(hero, { scale: 0.62 }, { scale: 1, duration: 0.4, ease: BK.twos("expo.out", 0.4), immediateRender: false }, t);
    const hx = hero.offsetLeft + hero.offsetWidth / 2, hy = hero.offsetTop + hero.offsetHeight / 2;
    sats.forEach((s, i) => {
      const from = { x: hx - (s.offsetLeft + s.offsetWidth / 2), y: hy - (s.offsetTop + s.offsetHeight / 2), scale: 0.6 };
      const a = t + i * BK.pose;
      tl.fromTo(s, from, { x: 0, y: 0, scale: 1, duration: 0.48, ease: BK.twos("expo.out", 0.48), immediateRender: false }, a);
      gsap.set(s, from);
      tl.to(s, { ...from, duration: 0.32, ease: BK.twos("power3.in", 0.32) }, end - 0.32 - (sats.length - 1 - i) * 0.02);
    });
    BK.swap(tl, swaps);
  };
  BK.swap = (tl, swaps) => swaps.forEach(([n, t], i) => { gsap.set(n, { opacity: i ? 0 : 1 }); if (i) tl.set(n, { opacity: 1 }, t).set(swaps[i - 1][0], { opacity: 0 }, t); });

  /* Flicker run: centred pictures swapped every pose, each a bit wider, landing on the named thing. */
  BK.flicker = (tl, root, imgs, t, end) => {
    gsap.set(root, { opacity: 0 });
    tl.set(root, { opacity: 1 }, t).set(root, { opacity: 0 }, end);
    BK.swap(tl, imgs.map((n, i) => [n, t + i * BK.pose]));
  };
  window.BK = BK;
})();
