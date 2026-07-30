/* Deterministic animation helpers. Scenes implement window.seek(t) using these.
   Everything is a pure function of t (seconds) — no rAF, no Date. */
(function (w) {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const lerp = (a, b, u) => a + (b - a) * u;
  const smooth = (u) => { u = clamp(u); return u * u * (3 - 2 * u); };
  const easeOutCubic = (u) => { u = clamp(u); return 1 - Math.pow(1 - u, 3); };
  const easeInOutCubic = (u) => { u = clamp(u); return u < .5 ? 4*u*u*u : 1 - Math.pow(-2*u+2,3)/2; };
  const easeOutBack = (u) => { u = clamp(u); const c1=1.70158, c3=c1+1; return 1 + c3*Math.pow(u-1,3) + c1*Math.pow(u-1,2); };

  // progress of a segment [t0, t0+dur] at time t, eased 0..1
  function seg(t, t0, dur, ease = easeOutCubic) { return ease(clamp((t - t0) / dur)); }

  // set element: fade + rise. p in 0..1. rise px.
  function fadeRise(el, p, rise = 40) {
    if (!el) return;
    el.style.opacity = p;
    el.style.transform = `translateY(${(1 - p) * rise}px)`;
  }
  function fade(el, p) { if (el) el.style.opacity = p; }
  function scaleIn(el, p, from = .9) {
    if (!el) return; el.style.opacity = p; el.style.transform = `scale(${lerp(from,1,p)})`;
  }

  // number that counts from a..b over a segment, formatted
  function count(t, t0, dur, a, b, fmt = (x)=>x.toFixed(2)) {
    return fmt(lerp(a, b, easeOutCubic(clamp((t - t0) / dur))));
  }

  // stagger: returns eased progress for item i given per-item gap
  function stag(t, t0, gap, dur, i, ease = easeOutCubic) {
    return ease(clamp((t - (t0 + i * gap)) / dur));
  }

  w.A = { clamp, lerp, smooth, easeOutCubic, easeInOutCubic, easeOutBack,
          seg, fadeRise, fade, scaleIn, count, stag };

  // Cost-meter convenience: call A.meter(t, holdValue, {from,to,t0,dur})
  w.A.meter = function (t, opts = {}) {
    const el = document.querySelector(".meter .val");
    const dot = document.querySelector(".meter .dot");
    if (!el) return;
    const { from = 0, to = 0, t0 = 0, dur = 1 } = opts;
    const v = lerp(from, to, easeOutCubic(clamp((t - t0) / dur)));
    el.textContent = "$" + v.toFixed(2);
    if (dot) {
      const paid = v > 0.005;
      dot.style.background = paid ? "var(--pay)" : "var(--ok)";
      dot.style.boxShadow = `0 0 18px ${paid ? "var(--pay)" : "var(--ok)"}`;
    }
  };
})(window);
