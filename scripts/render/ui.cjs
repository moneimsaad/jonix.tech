// Draws the interface textures shown on the rendered screens. Usage: node ui.cjs <outdir>   → <outdir>/{ar,en}/*.png
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const F = path.join(__dirname, '../../src/assets/fonts/'), files = { '/': __dirname + '/ui.html', '/ar.woff2': F + 'readex-pro-arabic-wght-normal.woff2', '/la.woff2': F + 'readex-pro-latin-wght-normal.woff2' };
(async () => {
  for (const l of ['ar', 'en']) fs.mkdirSync(process.argv[2] + '/' + l, { recursive: true });
  const s = http.createServer((q, r) => (files[q.url] ? r.end(fs.readFileSync(files[q.url])) : r.writeHead(404).end())).listen(0);
  const b = await chromium.launch();
  for (const l of ['ar', 'en']) {
    const p = await b.newPage({ viewport: { width: 1800, height: 1200 }, deviceScaleFactor: 1.5 });
    await p.goto(`http://localhost:${s.address().port}/#${l}`); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    for (const id of await p.$$eval('body > [id]', (e) => e.map((x) => x.id))) await p.locator('#' + id).screenshot({ path: `${process.argv[2]}/${l}/${id}.png` });
    if (process.argv[3]) await p.screenshot({ path: `${process.argv[3]}-${l}.png`, fullPage: true });
  }
  await b.close(); s.close();
})();
