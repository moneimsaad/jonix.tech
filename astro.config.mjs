import { defineConfig } from 'astro/config';

export default defineConfig({
  // Both are set by the Pages workflow; the defaults serve the site from the root of its own domain
  site: process.env.SITE_ORIGIN || 'https://jonix.tech',
  base: process.env.BASE_PATH || '/',
  output: 'static',
  i18n: { defaultLocale: 'ar', locales: ['ar', 'en'], routing: { prefixDefaultLocale: false } },
  build: { inlineStylesheets: 'always' },
  devToolbar: { enabled: false },
});
