import { $, $$, calm } from './dom';

type Sector = { id: string; name: string; need: string; modules: Record<string, string> };

/** Sector map: the hub follows the chosen sector and the five lines fan out from it to their rows. */
export function industries() {
  const root = $('[data-industries]'), items: Sector[] = JSON.parse(root.dataset.industries!);
  const tabs = $$<HTMLButtonElement>('[role=tab]', root), rows = $$('li[data-line]', root), fan = $<SVGSVGElement>('.fan', root), hub = $<SVGGElement>('.hub', fan);
  const panel = $('[role=tabpanel]', root), need = $('.need', root);
  const paths = rows.map((r) => $<SVGPathElement>(`path[data-line="${r.dataset.line}"]`, fan));
  let now = 0, hubY = 0, frame = 0;

  const targetY = () => { const f = fan.getBoundingClientRect(), t = tabs[now].getBoundingClientRect(); return t.top + t.height / 2 - f.top; };
  const draw = (y: number) => {
    hubY = y;
    const f = fan.getBoundingClientRect();
    if (!f.width) return;
    const x0 = 36;
    rows.forEach((r, i) => {
      const b = $('i', r).getBoundingClientRect(), end = b.top + b.height / 2 - f.top, mid = (x0 + f.width) / 2;
      paths[i].setAttribute('d', `M${x0} ${y}C${mid} ${y} ${mid} ${end} ${f.width + 3} ${end}`);
    });
    hub.setAttribute('transform', `translate(${x0} ${y})`);
  };
  const glide = () => {
    cancelAnimationFrame(frame);
    const from = hubY, to = targetY();
    if (calm()) return draw(to);
    const t0 = performance.now();
    const tick = (t: number) => { const k = Math.min(Math.max(t - t0, 0) / 420, 1); draw(from + (to - from) * (1 - (1 - k) ** 3)); if (k < 1) frame = requestAnimationFrame(tick); };
    frame = requestAnimationFrame(tick);
  };
  const choose = (i: number, focus = false) => {
    now = i;
    const s = items[i];
    tabs.forEach((t, n) => { t.setAttribute('aria-selected', String(n === i)); t.tabIndex = n === i ? 0 : -1; });
    if (focus) tabs[i].focus();
    panel.setAttribute('aria-labelledby', tabs[i].id);
    need.textContent = s.need;
    rows.forEach((r, n) => {
      const m = s.modules[r.dataset.line!];
      r.classList.toggle('off', !m); paths[n].classList.toggle('off', !m);
      $('b', r).textContent = m ?? root.dataset.unused!;
    });
    // Active lines are drawn above the unused ones
    paths.filter((p) => !p.classList.contains('off')).forEach((p) => fan.insertBefore(p, hub));
    glide();
  };
  tabs.forEach((t, i) => {
    t.addEventListener('click', () => choose(i));
    t.addEventListener('keydown', (e) => {
      const rtl = document.documentElement.dir === 'rtl';
      const step = { ArrowDown: 1, ArrowUp: -1, ArrowRight: rtl ? -1 : 1, ArrowLeft: rtl ? 1 : -1 }[e.key];
      const to = e.key === 'Home' ? 0 : e.key === 'End' ? tabs.length - 1 : step ? (i + step + tabs.length) % tabs.length : -1;
      if (to >= 0) { e.preventDefault(); choose(to, true); }
    });
  });
  rows.forEach((r, n) => paths[n].classList.toggle('off', r.classList.contains('off')));
  new ResizeObserver(() => { cancelAnimationFrame(frame); draw(targetY()); }).observe(root);
}
