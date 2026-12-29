import { $, $$, calm, wait } from './dom';

/** Hero simulation: the dot rides the line, and each station reacts as it arrives. */
export function orderSim() {
  const root = $('[data-sim]'), button = $<HTMLButtonElement>('[data-send]', root), status = $('[data-status]', root);
  const at = (n: string) => $(`[data-at="${n}"]`, root);
  const dash = at('dash'), plant = at('plant'), phone = at('phone');
  const count = $('[data-count]', dash), bar = $('.now i', dash), state = $('.state', plant);
  const live: string[] = JSON.parse(root.dataset.live!);
  const scenes = $$<SVGSVGElement>('.flow', root).map((s) => ({
    token: $<SVGGElement>('.token', s),
    legs: (JSON.parse(s.dataset.legs!) as string[]).map((d) => { const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', d); return p; }),
  }));
  let busy = false, orders = 24;

  const place = (leg: number, k: number) => scenes.forEach(({ token, legs }) => {
    const p = legs[leg].getPointAtLength(legs[leg].getTotalLength() * k);
    token.setAttribute('transform', `translate(${p.x} ${p.y})`);
  });
  const ride = (leg: number, ms: number) => calm() ? (place(leg, 1), Promise.resolve()) : new Promise<void>((done) => {
    let t0 = 0;
    const tick = (t: number) => {
      t0 ||= t;
      const k = Math.min((t - t0) / ms, 1);
      place(leg, k < 0.5 ? 2 * k * k : 1 - (2 - 2 * k) ** 2 / 2);
      if (k < 1) requestAnimationFrame(tick); else done();
    };
    requestAnimationFrame(tick);
  });
  const pause = (ms: number) => (calm() ? Promise.resolve() : wait(ms));

  async function run(announce: boolean) {
    if (busy) return;
    busy = true;
    const say = (i: number) => { if (announce) status.textContent = live[i]; };
    button.setAttribute('aria-disabled', 'true');
    button.textContent = button.dataset.busy!;
    phone.classList.remove('s1', 's2'); dash.classList.remove('hit');
    place(0, 0); say(0);
    await ride(0, 900);
    plant.classList.add('hit'); phone.classList.add('s1'); state.textContent = state.dataset.busy!; say(1);
    await pause(1500);
    plant.classList.remove('hit'); state.textContent = state.dataset.done!;
    await ride(1, 1000);
    phone.classList.add('s2'); say(2);
    await pause(500);
    await ride(2, 1200);
    dash.classList.add('hit'); count.textContent = String(++orders); bar.style.height = `${Math.min(62 + (orders - 24) * 9, 100)}%`; say(3);
    await pause(700);
    button.removeAttribute('aria-disabled'); button.textContent = button.dataset.idle!; state.textContent = state.dataset.idle!;
    busy = false;
  }
  button.addEventListener('click', () => run(true));

  // Plays once by itself when visible, then only on request
  if (!calm()) new IntersectionObserver((e, o) => { if (e.some((x) => x.isIntersecting)) { o.disconnect(); setTimeout(() => run(false), 1600); } }, { threshold: 0.4 }).observe(root);
}
