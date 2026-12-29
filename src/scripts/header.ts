import { $, $$ } from './dom';

export function header() {
  const top = $('[data-header]'), sheet = $<HTMLDialogElement>('[data-menu]');
  const stick = () => top.classList.toggle('stuck', scrollY > 8);
  addEventListener('scroll', stick, { passive: true });
  stick();

  $('[data-menu-open]').addEventListener('click', () => { sheet.showModal(); document.documentElement.style.overflow = 'hidden'; });
  $('[data-menu-close]').addEventListener('click', () => sheet.close());
  sheet.addEventListener('close', () => { document.documentElement.style.overflow = ''; });
  $$('a', sheet).forEach((a) => a.addEventListener('click', () => sheet.close()));
  matchMedia('(min-width: 900px)').addEventListener('change', () => sheet.close());

  // Remember the language and keep the reader at the same section when switching
  $$<HTMLAnchorElement>('[data-lang]').forEach((a) => a.addEventListener('click', () => {
    try { localStorage.setItem('jonix-lang', a.dataset.lang!); } catch { /* storage blocked: the link still works */ }
    const here = $$('main > section[id]').findLast((s) => s.getBoundingClientRect().top < innerHeight / 2);
    a.hash = here?.id ?? '';
  }));

  const spy = new IntersectionObserver((entries) => entries.forEach((e) => {
    const link = document.querySelector(`[data-spy="${e.target.id}"]`);
    if (e.isIntersecting) link?.setAttribute('aria-current', 'true'); else link?.removeAttribute('aria-current');
  }), { rootMargin: '-45% 0px -54%' });
  $$('[data-spy]').forEach((l) => spy.observe(document.getElementById(l.dataset.spy!)!));
}
