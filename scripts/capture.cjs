// Share images and documentation screenshots. Needs playwright and a running `npm run preview`.
const { chromium } = require('playwright'); const fs = require('fs');
const U = 'http://localhost:4321/', langs = ['ar', 'en'], url = (l) => U + (l === 'en' ? 'en/' : '');
fs.mkdirSync('docs/screenshots/sections', { recursive: true }); 
(async () => {
  const b = await chromium.launch();
  const open = async (l, width, height, scale = 1) => { const p = await b.newPage({ viewport: { width, height }, deviceScaleFactor: scale, reducedMotion: 'reduce' }); await p.goto(url(l)); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400); return p; };
  const jobs = [];
  for (const l of langs) {
    jobs.push((async () => { const p = await open(l, 1200, 630); await p.addStyleTag({ content: '.top{display:none!important}' }); await p.screenshot({ path: `public/og-${l}.png` }); })());
    for (const [w, h] of [[390, 844], [768, 1024], [1440, 900]]) jobs.push((async () => {
      const p = await open(l, w, h, w === 390 ? 2 : 1);
      await p.screenshot({ path: `docs/screenshots/${l}-${w}-first-screen.jpg` });
      await p.screenshot({ path: `docs/screenshots/${l}-${w}-full.jpg`, fullPage: true });
      if (w === 1440) { await p.addStyleTag({ content: '.top,.skip{display:none!important}' }); for (const s of ['industries', 'approach', 'start']) await p.locator('#' + s).screenshot({ path: `docs/screenshots/sections/${l}-${s}.jpg` }); }
    })());
  }
  await Promise.all(jobs);
  // The scroll-driven stage, stop by stop
  await Promise.all(langs.flatMap((l) => [[390, 760], [820, 1180], [844, 390], [1440, 900]].map(async ([width, height]) => {
    const p = await b.newPage({ viewport: { width, height } }); await p.goto(url(l)); await p.waitForLoadState('networkidle');
    for (const [i, y] of [0, 0.55, 1.1, 1.95, 2.8, 3.65, 4.3].entries()) { await p.evaluate((y) => scrollTo({ top: y * innerHeight, behavior: 'instant' }), y); await p.waitForTimeout(2800); await p.screenshot({ path: `docs/screenshots/story/${l}-${width}-${i}.jpg`, quality: 88, type: 'jpeg' }); }
  })));
  await b.close();
})();
