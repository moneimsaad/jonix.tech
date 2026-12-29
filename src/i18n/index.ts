import { ar, type Dict } from './ar';
import { en } from './en';

export type Lang = 'ar' | 'en';
export const dictionaries: Record<Lang, Dict> = { ar, en };
export const dirOf = (lang: Lang) => (lang === 'ar' ? 'rtl' : 'ltr');
/** Prefixes a root-relative path with the folder the site is served from */
export const withBase = (path: string) => import.meta.env.BASE_URL.replace(/\/$/, '') + path;
export const pathOf = (lang: Lang) => withBase(lang === 'ar' ? '/' : '/en/');
export const otherLang = (lang: Lang): Lang => (lang === 'ar' ? 'en' : 'ar');
export type { Dict };
