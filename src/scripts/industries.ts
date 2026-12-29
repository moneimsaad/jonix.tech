import { $, $$ } from './dom';

export function industries() {
  const root = $('[data-industries]'), list = $('[role=tablist]', root), tabs = $$<HTMLButtonElement>('[role=tab]', root), panes = $$('[role=tabpanel]', root);
  const choose = (i: number, focus = false) => {
    tabs.forEach((t, n) => { t.setAttribute('aria-selected', String(n === i)); t.tabIndex = n === i ? 0 : -1; panes[n].classList.toggle('on', n === i); });
    if (focus) tabs[i].focus({ preventScroll: true });
    // On phones the list scrolls sideways: bring the choice to the middle
    const l = list.getBoundingClientRect(), t = tabs[i].getBoundingClientRect();
    if (list.scrollWidth > list.clientWidth) list.scrollBy({ left: t.left + t.width / 2 - l.left - l.width / 2, behavior: 'smooth' });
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
}
