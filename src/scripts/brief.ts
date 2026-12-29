import { $, $$ } from './dom';
import { contact } from '../lib/site';

/** Turns the sentence into a plain-text brief. Nothing leaves the browser. */
export function brief() {
  const form = $<HTMLFormElement>('[data-brief]'), t = JSON.parse(form.dataset.t!), say = $('[data-say]', form), copy = $('[data-copy]', form);
  const text = () => {
    const lines = $$<HTMLSelectElement>('select', form).map((s) => `${s.getAttribute('aria-label')}: ${s.value}`);
    const note = $<HTMLTextAreaElement>('textarea', form).value.trim();
    return [t.title, '', ...lines, ...(note ? ['', note] : [])].join('\n');
  };
  let timer = 0;
  const flash = (msg: string) => { copy.textContent = msg; say.textContent = msg; clearTimeout(timer); timer = window.setTimeout(() => { copy.textContent = t.copy; say.textContent = ''; }, 2600); };
  copy.addEventListener('click', () => navigator.clipboard?.writeText(text()).then(() => flash(t.copied), () => flash(t.failed)) ?? flash(t.failed));
  $('[data-download]', form).addEventListener('click', () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob(['\ufeff' + text()], { type: 'text/plain;charset=utf-8' }));
    a.download = t.file; a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  });
  form.addEventListener('submit', (e) => {
    e.preventDefault();
    if (contact.email) location.href = `mailto:${contact.email}?subject=${encodeURIComponent(t.title)}&body=${encodeURIComponent(text())}`;
  });
}
