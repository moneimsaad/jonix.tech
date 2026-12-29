import { defineConfig } from 'astro/config';

export default defineConfig({
  site: 'https://jonix.tech',
  output: 'static',
  i18n: { defaultLocale: 'ar', locales: ['ar', 'en'], routing: { prefixDefaultLocale: false } },
  build: { inlineStylesheets: 'always' },
  devToolbar: { enabled: false },
});
