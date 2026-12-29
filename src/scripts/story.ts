import { $, $$ } from './dom';
import data from '../data/frames.json';

/** The film has six stops. Between stops, scrolling moves the camera; on arriving at a stop, a short clip plays by itself
 *  in which the interface works (an order travels, a card moves, bars grow). A clip ships only the part of the picture that moves. */
interface Clip { first: number; last: number; box: number[] }
interface Film { size: number[]; clips: Clip[] }
/** Scroll range, in screens, over which each stop holds */
const HOLDS = [[0, 0.03], [0.85, 1.3], [1.7, 2.15], [2.55, 3], [3.4, 3.85], [4.22, 99]];
const CLIP_FPS = 20;

export function story() {
  const html = document.documentElement;
  if (!html.classList.contains('live')) return;
  const root = $('[data-story]'), box = $('.view', root), canvas = $<HTMLCanvasElement>('canvas', root), ctx = canvas.getContext('2d')!, panels = $$('[data-panel]', root), stage = $('.stage', root);
  // The poster says whether this browser reads AVIF. If not, the page keeps its still version.
  if ($<HTMLImageElement>('.hero img', root).currentSrc.endsWith('.webp')) { html.classList.remove('live'); return; }

  const portrait = matchMedia('(orientation: portrait)'), src = root.dataset.src!, pad = (n: number) => String(n).padStart(3, '0');
  let name = '', film!: Film, clips!: Clip[], frames: (HTMLImageElement | undefined)[] = [], sharp = new Map<number, HTMLImageElement>();
  let queue: (() => Promise<void>)[] = [], asked = new Set<number>(), busy = 0, ready = false;
  let shown = 0, drawn = '', active = 0, running = false, before = 0;

  /* Loading: the stop on screen first, then the next two as the visitor moves on */
  const get = async (url: string) => { const i = new Image(); i.src = url; await i.decode(); return i; };
  const pump = () => {
    while (busy < 6 && queue.length) { const job = queue.shift()!; busy++; job().catch(() => {}).finally(() => { busy--; wake(); pump(); }); }
  };
  const ask = (n: number) => { const f = frames, dir = name; if (asked.has(n)) return; asked.add(n); queue.push(async () => { f[n] = await get(`${src}/${dir}/${pad(n)}.avif`); }); };
  const askSharp = (n: number) => { const s = sharp, dir = name; if (asked.has(-1 - n)) return; asked.add(-1 - n); queue.push(async () => { s.set(n, await get(`${src}/still/${dir}-${pad(n)}.avif`)); }); };
  const askStop = (i: number) => {
    const c = clips[i]; if (!c) return;
    const start = i ? clips[i - 1].last + 1 : 0;
    ask(c.first);
    for (const step of [4, 2, 1]) for (let n = start; n < c.first; n += step) ask(n);
    for (let n = c.first + 1; n <= c.last; n++) ask(n);
    if (!i) askSharp(0);
    askSharp(c.last);
  };
  const near = () => { if (!ready) return; const i = Math.max(0, clips.findIndex((c) => shown <= c.last)); askStop(i); clips.forEach((c) => ask(c.first)); askStop(i + 1); if (shown > clips[0].last) askStop(i + 2); pump(); };

  /* Drawing */
  const clipOf = (n: number) => clips.find((c) => n > c.first && n <= c.last);
  const has = (n: number) => { const c = clipOf(n); return frames[n] && (!c || frames[c.first]) ? n : -1; };
  const nearest = (n: number) => { for (let d = 0; d <= frames.length; d++) { const hit = Math.max(has(n - d), has(n + d)); if (hit >= 0) return hit; } return -1; };
  const draw = () => {
    const n = Math.floor(shown + 0.001), best = shown === n ? sharp.get(n) : undefined, f = best ? n : nearest(n), key = `${f}${best ? 's' : ''}`;
    if (f >= 0 && key !== drawn && !(shown === 0 && !best && !drawn)) {
      const { width: w, height: h } = canvas, c = best ? undefined : clipOf(f);
      ctx.clearRect(0, 0, w, h);
      ctx.drawImage(best ?? frames[c ? c.first : f]!, 0, 0, w, h);
      if (c) {
        const kx = w / film.size[0], ky = h / film.size[1], x = Math.round(c.box[0] * kx), y = Math.round(c.box[1] * ky), pw = Math.round(c.box[2] * kx) - x, ph = Math.round(c.box[3] * ky) - y;
        ctx.clearRect(x, y, pw, ph); ctx.drawImage(frames[f]!, x, y, pw, ph);
      }
      drawn = key; root.classList.add('drawn');
    }
    // Each text takes over halfway through the move to its stop; the first leaves early, so the scene has room
    let p = clips.findLastIndex((c, i) => !i || shown >= (clips[i - 1].last + c.first) / 2);
    if (!p && shown > clips[0].last + 2.5) p = -1;
    if (p !== active) { panels.forEach((el, i) => el.classList.toggle('on', i === p)); active = p; }
  };

  /* Moving */
  const target = () => {
    const at = Math.max(0, -root.getBoundingClientRect().top) / stage.clientHeight; // not innerHeight: that grows when a phone hides its address bar
    for (let i = 0; i < clips.length; i++) {
      if (at < HOLDS[i][0]) { const a = clips[i - 1].last, [x0, x1] = [HOLDS[i - 1][1], HOLDS[i][0]]; return a + (clips[i].first - a) * (at - x0) / (x1 - x0); }
      if (at <= HOLDS[i][1]) return clips[i].last;
    }
    return clips.at(-1)!.last;
  };
  const step = (dt: number) => {
    const to = target();
    if (to > shown) {
      const c = clips.find((c) => shown >= c.first && shown < c.last);
      if (c && to === c.last) { if (ready && has(Math.floor(shown) + 1) >= 0) shown = Math.min(to, shown + CLIP_FPS * dt); return; }
      if (c) { shown = Math.min(c.last, shown + 90 * dt); return; }
      const aim = Math.min(to, clips.find((c) => c.first > shown)?.first ?? to);
      shown = Math.min(aim, shown + Math.max((to - shown) * 12, CLIP_FPS) * dt);
    } else if (to < shown) {
      const c = clips.find((c) => shown > c.first && shown <= c.last);
      if (c) { shown = Math.max(c.first, to, shown - 150 * dt); return; }
      const aim = Math.max(to, clips.findLast((c) => c.last < shown)?.last ?? 0);
      shown = Math.max(aim, shown - Math.max((shown - to) * 12, CLIP_FPS) * dt);
    }
  };
  const tick = (now: number) => {
    const was = shown; step(Math.min(0.05, (now - before) / 1000)); before = now;
    draw(); near();
    if (shown !== was) requestAnimationFrame(tick); else running = false;
  };
  const wake = () => { if (!running) { running = true; before = performance.now(); requestAnimationFrame(tick); } };

  const size = () => {
    const w = Math.min(name === 'tall' ? 1200 : 1400, Math.round(box.clientWidth * Math.min(devicePixelRatio, 2)));
    if (w && w !== canvas.width) { canvas.width = w; canvas.height = Math.round(w * film.size[1] / film.size[0]); ctx.imageSmoothingQuality = 'high'; drawn = drawn && 'resize'; wake(); }
  };
  /** Phones and upright tablets get their own film, framed closer */
  const pick = () => {
    name = portrait.matches ? 'tall' : 'wide'; film = (data as unknown as Record<string, Record<string, Film>>)[html.lang][name]; clips = film.clips;
    frames = []; frames.length = clips.at(-1)!.last + 1; sharp = new Map(); queue = []; asked = new Set(); canvas.width = 0; size();
  };
  pick();
  const at = target(); shown = at === clips[0].last ? 0 : at; // the first clip plays on arrival; a deep link lands on a finished picture
  portrait.addEventListener('change', () => { pick(); wake(); });
  addEventListener('scroll', wake, { passive: true });
  new ResizeObserver(size).observe(box);
  wake();
  const go = () => { ready = true; wake(); };
  if (document.readyState === 'complete') go(); else addEventListener('load', go);
}
