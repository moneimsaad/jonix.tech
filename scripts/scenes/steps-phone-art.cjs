// The three flat faces of the phone version of the steps board (sketch, plan, live), same geometry, 1000x1080.
// node steps-phone-art.cjs <site url> <out folder>   (the site is opened only for its fonts)
const { chromium } = require('playwright');
const R = (x, y, w, h, a = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" ${a}/>`;
const boxes = (a) => R(515, 165, 450, 190, a) + R(35, 165, 450, 190, a) + R(35, 390, 930, 370, a) + R(35, 795, 930, 250, a);
const words =
  '<path d="M770 65H940M730 220h200M640 290h290M250 220h200M160 290h290M650 850h280M70 850h180M650 920h210M650 985h280M70 985h180"/>';
const curve = 'M70 480C150 490 170 580 270 575S400 545 480 600 600 660 700 640 850 690 930 700';
const svg = (bg, sw, st, b) =>
  `<svg width="1000" height="1080" fill="none" stroke-linecap="round" stroke-width="${sw}" stroke="${st}" style="display:block;background:${bg}">${b}</svg>`;
const t = (x, y, s, w, c, v) => `<text x="${x}" y="${y}" style="font:${w} ${s}px Alex" fill="${c}" stroke="none">${v}</text>`;
const art = [
  svg('#f8eedb', 8, '#1d3438', `<filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence baseFrequency=".016" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="18"/></filter><g filter="url(#r)">${R(14, 14, 972, 1052)}<path d="M14 130H986"/><circle cx="85" cy="70" r="32"/>${boxes()}${words}<path d="${curve}" stroke-width="11"/><g stroke="#c9502a" stroke-width="13"><ellipse cx="738" cy="258" rx="236" ry="118"/><path d="M330 1010C470 1000 500 900 470 790M415 850l55-62 60 48"/></g></g>`),
  svg('#0d4650', 5, '#eaf6f4', `<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" stroke="#ffffff1c" stroke-width="2"/></pattern></defs>${R(0, 0, 1000, 1080, 'fill="url(#g)" stroke="none"')}${R(14, 14, 972, 1052)}<path d="M14 130H986"/><circle cx="85" cy="70" r="32"/>${boxes('stroke-dasharray="18 12"')}<path d="M35 390l930 370M965 390L35 760" stroke="#ffffff38"/><g stroke-width="15" stroke="#eaf6f4cc">${words}</g><path stroke="#ffb020" stroke-width="6" d="M35 373H965M35 360v26M965 360v26M500 165v190M487 165h26M487 355h26M20 795v250M8 795h24M8 1045h24"/>`),
  svg('#dfe7e6', 0, 'none', `${R(0, 0, 1000, 130, 'fill="#04191d"')}${t(955, 86, 54, 600, '#fff', 'شركتك')}<circle cx="85" cy="66" r="36" fill="#ffb020"/>${t(97, 80, 38, 600, '#04191d', 'م')}${R(515, 165, 450, 190, 'fill="#fff"')}${R(35, 165, 450, 190, 'fill="#0c3a42"')}${t(935, 222, 34, 500, '#4a6266', 'الإيرادات')}${t(935, 308, 66, 600, '#04191d', '٢٫٤ مليون ج')}${t(455, 222, 34, 500, '#bcd6d3', 'مستحقات العملاء')}${t(455, 308, 66, 600, '#fff', '٣٢٠ ألف ج')}${R(35, 390, 930, 370, 'fill="#fff"')}${t(935, 452, 38, 600, '#04191d', 'الإيرادات والمصروفات')}<path d="${curve}V735H70z" fill="#b9dcd5"/><path d="${curve}" stroke="#0c3a42" stroke-width="13"/><path d="M70 610C250 640 330 630 500 680S800 705 930 722" stroke="#ffb020" stroke-width="10" stroke-dasharray="2 20"/>${R(35, 795, 930, 250, 'fill="#fff"')}${R(35, 920, 930, 125, 'fill="#fff0cf"')}${t(935, 872, 44, 600, '#04191d', 'أمر شراء، ٨٥ ألف')}${t(935, 998, 44, 600, '#04191d', 'عقد توريد، ٣٢٠ ألف')}${[822, 947].map((y) => R(65, y, 210, 72, 'fill="#b3e2cb"') + t(245, y + 50, 38, 600, '#12493a', '✓ معتمد')).join('')}`),
];
(async () => {
  const b = await chromium.launch(),
    p = await b.newPage({ viewport: { width: 1000, height: 1080 } });
  await p.goto(process.argv[2]);
  for (const [i, a] of art.entries()) {
    await p.evaluate(async (h) => {
      document.documentElement.className = '';
      document.body.innerHTML = `<div style="position:fixed;inset:0;z-index:99;direction:rtl">${h}</div>`;
      await Promise.all(['500 30px Alex', '600 30px Alex'].map((f) => document.fonts.load(f, 'شركتك')));
    }, a);
    await p.waitForTimeout(300);
    await p.screenshot({ path: `${process.argv[3]}/p${i}.png` });
  }
  await b.close();
})();
