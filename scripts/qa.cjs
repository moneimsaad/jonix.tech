// Browser checks on a running preview. Usage: npm run preview, then npm run qa [url]
const { chromium } = require('playwright');
const url = process.argv[2] || 'http://localhost:4321/';
const sizes = [[1920, 950], [1536, 730], [1366, 600], [1024, 768], [1024, 1366], [820, 1180], [480, 720], [430, 800], [390, 844], [360, 640], [320, 568]];
(async () => {
  const browser = await chromium.launch();
  let failed = 0;
  const check = (ok, text) => { if (!ok) failed++; console.log(ok ? 'ok  ' : 'FAIL', text); };
  for (const [width, height] of sizes) {
    const page = await browser.newPage({ viewport: { width, height } });
    const errors = [];
    page.on('pageerror', (e) => errors.push(e.message));
    page.on('response', (r) => { if (r.status() >= 400) errors.push(r.url()); });
    await page.goto(url);
    await page.waitForTimeout(1200);
    const at = () => page.evaluate(() => scrollY / innerHeight);
    await page.mouse.move(width / 2, height / 2);
    await page.mouse.wheel(0, 120);
    await page.waitForTimeout(1300);
    const one = await at();
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    check(Math.abs(one - 1) < 0.02 && !overflow && !errors.length, `${width}x${height} one scroll moves ${one.toFixed(2)} section, overflow ${overflow} ${errors.join(' ')}`);
    await page.close();
  }
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto(`${url}#start`);
  await page.waitForTimeout(2200);
  await page.locator('input[name=need]').first().click();
  await page.click('#nx');
  await page.waitForTimeout(400);
  await page.locator('input[name=biz]').first().click();
  await page.click('#nx');
  await page.waitForTimeout(400);
  await page.fill('#note', 'اختبار & رموز #1');
  await page.click('#nx');
  // Direct sending is on: refuse the request here, so nothing is saved, and check what the visitor is offered
  if (await page.locator('[name=phone]').count()) {
    await page.route('**/documents:commit*', (route) => route.abort());
    await page.waitForTimeout(400);
    await page.fill('[name=name]', 'اختبار');
    await page.fill('[name=phone]', '01000000000');
    await page.click('#nx');
    await page.waitForSelector('#wa:not([hidden])');
  }
  const links = await page.evaluate(() => ['wa', 'ml'].map((id) => decodeURIComponent(document.getElementById(id).href)));
  check(links.every((l) => l.includes('اختبار & رموز #1')), 'the project summary reaches the WhatsApp and email links');
  await browser.close();
  process.exit(failed ? 1 : 0);
})();
