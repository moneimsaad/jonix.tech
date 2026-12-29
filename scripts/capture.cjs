// Share images, documentation screenshots and self-contained previews. Needs playwright and a running `npm run preview`.
const { chromium } = require('playwright'); const fs = require('fs');
const U = 'http://localhost:4321/', langs = ['ar', 'en'], url = (l) => U + (l === 'en' ? 'en/' : '');
fs.mkdirSync('docs/screenshots/sections', { recursive: true }); fs.mkdirSync('docs/preview', { recursive: true });
(async () => {
  const b = await chromium.launch();
  const open = async (l, width, height, scale = 1) => { const p = await b.newPage({ viewport: { width, height }, deviceScaleFactor: scale, reducedMotion: 'reduce' }); await p.goto(url(l)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); return p; };
  const jobs = [];
  for (const l of langs) {
    jobs.push((async () => { const p = await open(l, 1200, 630); await p.addStyleTag({ content: '.top{display:none!important}' }); await p.screenshot({ path: `public/og-${l}.png` }); })());
    for (const [w, h] of [[390, 844], [768, 1024], [1440, 900]]) jobs.push((async () => {
      const p = await open(l, w, h, w === 390 ? 2 : 1);
      await p.screenshot({ path: `docs/screenshots/${l}-${w}-first-screen.png` });
      await p.screenshot({ path: `docs/screenshots/${l}-${w}-full.png`, fullPage: true });
      if (w === 1440) { await p.addStyleTag({ content: '.top,.skip{display:none!important}' }); for (const s of ['solutions', 'industries', 'approach', 'start']) await p.locator('#' + s).screenshot({ path: `docs/screenshots/sections/${l}-${s}.png` }); }
    })());
  }
  await Promise.all(jobs); await b.close();
  // One file per language that opens without a server
  for (const l of langs) {
    let h = fs.readFileSync(l === 'ar' ? 'dist/index.html' : 'dist/en/index.html', 'utf8');
    h = h.replace(/<link rel="preload"[^>]*>/g, '').replace(/<script>(?:(?!<\/script>)[\s\S])*jonix-lang(?:(?!<\/script>)[\s\S])*location\.replace[\s\S]*?<\/script>/, '');
    h = h.replace(/<script type="module" src="(\/_astro\/[^"]+)"><\/script>/g, (_, f) => `<script type="module">${fs.readFileSync('dist' + f, 'utf8')}</script>`);
    h = h.replace(/\/_astro\/[\w.-]+\.woff2/g, (f) => 'data:font/woff2;base64,' + fs.readFileSync('dist' + f).toString('base64'));
    h = h.replace('/favicon.svg', 'data:image/svg+xml,' + encodeURIComponent(fs.readFileSync('dist/favicon.svg', 'utf8')));
    h = h.replace(/href="\/en\/"/g, 'href="jonix-en.html"').replace(/href="\/"/g, 'href="jonix-ar.html"');
    fs.writeFileSync(`docs/preview/jonix-${l}.html`, h);
  }
})();
