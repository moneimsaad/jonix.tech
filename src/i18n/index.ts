import { ar, type Dict } from './ar';
import { en } from './en';

export type Lang = 'ar' | 'en';
export const dictionaries: Record<Lang, Dict> = { ar, en };
export const dirOf = (lang: Lang) => (lang === 'ar' ? 'rtl' : 'ltr');
export const pathOf = (lang: Lang) => (lang === 'ar' ? '/' : '/en/');
export const otherLang = (lang: Lang): Lang => (lang === 'ar' ? 'en' : 'ar');
export type { Dict };
