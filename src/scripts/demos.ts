import { $, $$, svg } from './dom';

/** Responsive website: the slider resizes a real container-query layout. */
export function webDemo() {
  const root = $('[data-resize]'), track = $('.track', root), input = $<HTMLInputElement>('input', root), browser = $('.browser', root), labels = $$('.ctl li', root);
  const names: string[] = JSON.parse(input.dataset.sizes!);
  const apply = () => {
    const room = track.clientWidth, full = Math.max(room, 680), v = +input.value;
    // On a narrow phone the wider layouts are shown scaled down, so all three stay reachable
    const w = 216 + (full - 216) * (v / 100), k = Math.min(1, room / w), i = w <= 340 ? 0 : w <= 620 ? 1 : 2; // same breakpoints as the container queries
    browser.style.width = `${w}px`; browser.style.height = `${100 / k}%`; browser.style.transform = k < 1 ? `scale(${k})` : '';
    input.setAttribute('aria-valuetext', names[i]);
    labels.forEach((l, n) => l.classList.toggle('on', n === i));
  };
  input.addEventListener('input', apply);
  new ResizeObserver(apply).observe(track);
}

/** Production line: moves only while on screen; stopping a station halts it and alerts. */
export function factoryDemo() {
  const root = $('[data-line].fab'), button = $('button', root), text = $('[data-run]', root);
  new IntersectionObserver(([e]) => root.classList.toggle('live', e.isIntersecting)).observe(root);
  button.addEventListener('click', () => {
    const halt = root.classList.toggle('halt');
    button.textContent = halt ? button.dataset.go! : button.dataset.stop!;
    text.textContent = halt ? text.dataset.halt! : text.dataset.run!;
  });
}

/** Automation rule: find where the stock line crosses the chosen level. */
export function ruleDemo() {
  const root = $('[data-rule]'), input = $<HTMLInputElement>('input', root), out = $('output', root), chart = $<SVGSVGElement>('svg', root), result = $('strong', root);
  const days: string[] = JSON.parse(root.dataset.days!), stock = [96, 88, 71, 60, 43, 28, 17];
  const rtl = document.documentElement.dir === 'rtl';
  const draw = () => {
    const w = chart.clientWidth, h = chart.clientHeight, limit = +input.value, base = h - 30;
    if (!w) return;
    const pad = 26, x = (i: number) => { const p = pad + (i / 6) * (w - pad * 2); return rtl ? w - p : p; }, y = (v: number) => 8 + (1 - v / 100) * (base - 8);
    const hit = stock.findIndex((v) => v <= limit);
    chart.setAttribute('viewBox', `0 0 ${w} ${h}`);
    chart.replaceChildren(
      svg('path', { d: `M${x(0)} ${y(stock[0])}${stock.slice(1).map((v, i) => `L${x(i + 1)} ${y(v)}`).join('')}V${base}H${x(0)}z`, fill: 'var(--field-mint)', opacity: 0.55 }),
      svg('path', { d: `M0 ${base}H${w}`, stroke: 'var(--ink)', 'stroke-width': 1.5 }),
      svg('path', { d: `M0 ${y(limit)}H${w}`, stroke: 'var(--dot)', 'stroke-width': 2, 'stroke-dasharray': '7 6' }),
      svg('path', { d: `M${stock.map((v, i) => `${x(i)} ${y(v)}`).join('L')}`, stroke: 'var(--ink)', 'stroke-width': 3, 'stroke-linejoin': 'round' }),
      ...stock.map((v, i) => { const g = svg('circle', { cx: x(i), cy: y(v), r: 5, fill: 'var(--white)', stroke: 'var(--ink)', 'stroke-width': 2.5 }); g.append(svg('title', {}, `${days[i]}: ${v}`)); return g; }),
      ...days.map((d, i) => svg('text', { x: x(i), y: h - 6, 'text-anchor': 'middle', 'font-size': w < 520 ? 11.5 : 14, fill: i === hit ? 'var(--ink)' : 'var(--slate)', 'font-weight': i === hit ? 600 : 400 }, w < 520 && !rtl ? d.slice(0, 3) : w < 520 ? d.replace('ال', '') : d)),
    );
    if (hit >= 0) chart.append(svg('rect', { x: x(hit) - 11, y: y(stock[hit]) - 11, width: 22, height: 22, rx: 2, fill: 'var(--dot)', stroke: 'var(--white)', 'stroke-width': 3, transform: `rotate(45 ${x(hit)} ${y(stock[hit])})` }));
    out.textContent = input.value;
    const said = hit >= 0 ? `${root.dataset.result} ${days[hit]}` : root.dataset.none!;
    if (result.textContent !== said) result.textContent = said;
  };
  input.addEventListener('input', draw);
  new ResizeObserver(draw).observe(chart);
}
