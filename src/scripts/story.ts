import { $, $$ } from './dom';

/** Scroll position (in screens) → rendered frame. Flat stretches are the pauses on each layer. */
const TIMELINE: [number, number][] = [[0, 0], [0.85, 32], [1.3, 32], [1.7, 42], [2.15, 42], [2.55, 52], [3, 52], [3.4, 62], [3.85, 62], [4.3, 76]];
const PANEL_STARTS = [0, 20, 37, 47, 57, 69]; // frame at which each panel takes over
const HERO_OUT = 5;
const LAST = 76, STILLS = [0, 32, 42, 52, 62];

const frameAt = (screens: number) => {
  for (let i = 1; i < TIMELINE.length; i++) {
    const [x0, f0] = TIMELINE[i - 1], [x1, f1] = TIMELINE[i];
    if (screens <= x1) return f0 + (f1 - f0) * Math.max(0, (screens - x0) / (x1 - x0));
  }
  return LAST;
};

export function story() {
  if (!document.documentElement.classList.contains('live')) return;
  const root = $('[data-story]'), view = $('.view', root), canvas = $<HTMLCanvasElement>('canvas', root), ctx = canvas.getContext('2d')!, panels = $$('[data-panel]', root);
  const small = Math.min(innerWidth, innerHeight * 0.55) * Math.min(devicePixelRatio, 2) < 1100 && innerWidth < 900;
  const src = root.dataset.src!, pad = (n: number) => String(n).padStart(3, '0');
  const frames: (HTMLImageElement | undefined)[] = [], sharp = new Map<number, HTMLImageElement>();
  let shown = 0, drawn = '', active = 0, running = false;

  const nearest = (f: number) => { for (let d = 0; d <= LAST; d++) { const hit = frames[f - d] ?? frames[f + d]; if (hit) return hit; } };
  const draw = () => {
    const f = Math.round(shown), still = f === LAST ? 0 : f; // the device closes into the pose it opened from
    const settled = Math.abs(shown - f) < 0.05 && sharp.get(still);
    const img = settled || (f === LAST && frames[0]) || nearest(Math.min(f, LAST - 1));
    if (img && img.src !== drawn) {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(img, 0, 0, canvas.width, canvas.height);
      drawn = img.src; root.classList.add('drawn');
    }
    view.style.setProperty('--shade', String(Math.max(0, 1 - shown / 14, (shown - 66) / 10)));
    let p = PANEL_STARTS.findLastIndex((s) => shown >= s);
    if (p === 0 && shown > HERO_OUT) p = -1;
    if (p !== active) { panels.forEach((el, i) => el.classList.toggle('on', i === p)); active = p; }
  };
  const target = () => frameAt(Math.max(0, -root.getBoundingClientRect().top) / innerHeight);
  const tick = () => {
    const to = target(), gap = to - shown;
    shown = Math.abs(gap) < 0.04 ? to : shown + gap * 0.22;
    draw();
    if (shown !== to) requestAnimationFrame(tick); else running = false;
  };
  const wake = () => { if (!running) { running = true; requestAnimationFrame(tick); } };
  const size = () => { const k = Math.min(devicePixelRatio, 2), w = Math.min(1400, Math.round(view.clientWidth * k)); if (w && w !== canvas.width) { canvas.width = w; canvas.height = Math.round(w * 1.15); ctx.imageSmoothingQuality = 'high'; drawn = ''; wake(); } };

  const load = async (url: string) => { const i = new Image(); i.src = url; await i.decode(); return i; };
  const loadAll = async () => {
    const seen = new Set<number>(), order: number[] = [];
    // Coarse to fine: the whole motion is usable after the first dozen frames
    for (const step of [8, 4, 2, 1]) for (let f = 0; f < LAST; f += step) if (!seen.has(f)) { seen.add(f); order.push(f); }
    const queue = order.map((f) => async () => { frames[f] = await load(`${src}/${small ? 540 : 900}/${pad(f)}.webp`); });
    queue.splice(12, 0, ...STILLS.map((f) => async () => { sharp.set(f, await load(`${src}/still/${pad(f)}-${small ? 700 : 1400}.webp`)); }));
    await Promise.all(Array.from({ length: 6 }, async () => { for (let job; (job = queue.shift());) { await job().catch(() => {}); wake(); } }));
  };
  addEventListener('scroll', wake, { passive: true });
  new ResizeObserver(size).observe(view);
  shown = target();
  wake();
  if (document.readyState === 'complete') loadAll(); else addEventListener('load', loadAll);
}
