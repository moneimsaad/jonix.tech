// The four screens of the steps section, wide (1600x900) and phone (1000x1080): discovery board, design tool, code editor, live system.
// node steps-art.cjs <fonts folder> <JetBrains Mono folder> <out folder>   writes w0..w3.png and p0..p3.png; steps.py renders the desk and steps-post.py puts them on the screen
const { chromium } = require('playwright');
const fs = require('fs');
const [, , FD, MD, OUT] = process.argv;
const face = (n, f, w) => `@font-face{font-family:${n};font-weight:${w};src:url(data:font/woff2;base64,${fs.readFileSync(f).toString('base64')})}`;
const fonts =
  face('Alex', `${FD}/alexandria-arabic-wght-normal.woff2`, '200 900') +
  face('AlexL', `${FD}/alexandria-latin-wght-normal.woff2`, '200 900') +
  face('Mono', `${MD}/jetbrains-mono-latin-400-normal.woff2`, 400) +
  face('Mono', `${MD}/jetbrains-mono-latin-600-normal.woff2`, 600);
const base = `${fonts}*{box-sizing:border-box;margin:0}body{font-family:Alex,AlexL;direction:rtl;overflow:hidden;position:relative;font-variant-ligatures:none;-webkit-font-smoothing:antialiased}
.a{position:absolute}.f{display:flex;align-items:center}svg{display:block;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}`;
const at = (x, y, w, h) => `left:${x}px;top:${y}px;width:${w}px;height:${h}px;`;
const svg = (w, h, b, a = '') => `<svg class="a" width="${w}" height="${h}" style="left:0;top:0" ${a}>${b}</svg>`;
const ic = (d, s) => `<svg viewBox="0 0 24 24" width="${s}" height="${s}">${d}</svg>`;
const rough = `<filter id="r" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence baseFrequency=".014" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="7"/></filter>`;

// 0: how the work runs today, on paper notes, and where it gets stuck
const note = (x, y, w, h, c, r, t, s, fs0) =>
  `<div class="a" style="${at(x, y, w, h)}background:${c};rotate:${r}deg;box-shadow:0 14px 22px -8px #0006;padding:${h * 0.13}px ${w * 0.09}px;color:#14262a"><b style="font:600 ${fs0}px/1.3 Alex;display:block">${t}</b><span style="font:500 ${fs0 * 0.7}px/1.45 Alex;color:#14262acc">${s}</span></div><i class="a" style="${at(x + w / 2 - 34, y - 14, 68, 28)}background:#ffffffa6;rotate:${r * -1.5}deg"></i>`;
const arrow = (d) => `<path d="${d}" stroke="#14323a" stroke-width="7"/>`;
const board = (p) => {
  const S = p ? 48 : 46,
    n = p
      ? [note(540, 180, 390, 210, '#ffc04d', 2, 'طلب شراء', 'يُكتب على ورق', S), note(70, 180, 390, 210, '#a9d8d1', -2, 'ملف إكسل', 'يُنقل يدويًا', S), note(540, 540, 390, 210, '#f28b63', -1.5, 'موافقة المدير', 'بعد أكثر من اتصال', S), note(70, 540, 390, 210, '#fff', 2, 'المورد', 'يستلم الطلب', S)]
      : [note(1210, 190, 320, 200, '#ffc04d', 2, 'طلب شراء', 'يُكتب على ورق', S), note(830, 190, 320, 200, '#a9d8d1', -2, 'ملف إكسل', 'يُنقل يدويًا', S), note(450, 190, 320, 200, '#f28b63', 1.5, 'موافقة المدير', 'بعد أكثر من اتصال', S - 2), note(70, 190, 320, 200, '#fff', -2, 'المورد', 'يستلم الطلب', S)];
  const lines = p
    ? arrow('M530 285H478m20-20l-20 20 20 20') + arrow('M262 408C262 480 735 440 735 520m-22-20l22 22 22-22') + arrow('M530 645H478m20-20l-20 20 20 20')
    : arrow('M1202 290h-42m18-18l-18 18 18 18') + arrow('M822 290h-42m18-18l-18 18 18 18') + arrow('M442 290h-42m18-18l-18 18 18 18');
  const red = p
    ? '<ellipse cx="735" cy="646" rx="244" ry="150"/><path d="M735 806V868"/>'
    : '<ellipse cx="610" cy="292" rx="206" ry="146"/><path d="M610 448V520"/>';
  const T = p ? [60, 40, 880, 60] : [70, 48, 1460, 76];
  const goals = ['طلب إلكتروني من أي مكان', 'موافقة من الهاتف', 'سجل واحد لكل الطلبات'];
  return `<body style="background:#f3f1ea"><div class="a" style="${at(...T)}color:#14323a;font:600 ${p ? 54 : 62}px/1.4 Alex;background:none;height:auto">كيف يسير العمل اليوم؟</div>
${svg(p ? 1000 : 1600, p ? 1080 : 900, `${rough}<g filter="url(#r)">${lines}</g>`)}${n.join('')}${svg(p ? 1000 : 1600, p ? 1080 : 900, `${rough}<g filter="url(#r)" stroke="#c9401f" stroke-width="10">${red}</g>`)}
${p ? `<div class="a" style="right:60px;top:872px;font:700 48px/1.4 Alex;color:#c9401f">هنا يتعطل العمل</div><div class="a f" style="right:60px;left:60px;top:968px;gap:20px;font:600 41px Alex;color:#0c5a58">${ic('<path d="M4 13l5 5L20 6" stroke-width="3"/>', 52)}الحل: موافقة من الهاتف</div>`
      : `<div class="a" style="left:380px;width:460px;text-align:center;top:524px;font:700 48px/1.4 Alex;color:#c9401f">هنا يتعطل العمل</div><div class="a" style="right:70px;top:500px;width:640px;color:#14323a"><b style="font:600 46px Alex">ما نحتاجه</b>${goals.map((g) => `<p class="f" style="gap:18px;font:500 38px Alex;margin-top:28px;color:#0c5a58">${ic('<path d="M4 13l5 5L20 6" stroke-width="3"/>', 46)}${g}</p>`).join('')}</div>
<div class="a" style="${at(110, 650, 590, 170)}rotate:-1deg;background:#fff;box-shadow:0 14px 22px -8px #0006;padding:22px 30px;font:500 34px/1.7 Alex;color:#14323a">من يستخدم النظام؟<br><b style="font-weight:600;color:#a83c1a">المشتريات، المدير، المخزن</b></div>`}</body>`;
};

// The product being designed and launched: the same system the services section shows
const B = [78, 104, 96, 130, 122, 164, 206],
  bars = (w, h, two, c = ['#0c4048', '#ffb020']) =>
    `<div style="display:flex;align-items:flex-end;justify-content:space-between;width:${w}px;height:${h}px">${B.map((v) => `<span style="display:flex;align-items:flex-end;gap:${w * 0.006}px;height:100%">${[v, v * 0.68].slice(0, two ? 2 : 1).map((q, k) => `<i style="width:${w * (two ? 0.044 : 0.09)}px;height:${(q / 210) * 100}%;background:${c[k]}"></i>`).join('')}</span>`).join('')}</div>`;

// 1: the design tool: screens on a canvas, one selected, its colours and type, a teammate's cursor
const cur = (x, y, c, t, s) =>
  `<div class="a" style="left:${x}px;top:${y}px;direction:ltr"><svg width="${s}" height="${s}" viewBox="0 0 24 24" style="stroke:#fff;fill:${c};stroke-width:1.5"><path d="M4 3l16 7-7 2.500-3 7z"/></svg><span style="position:absolute;left:${s * 0.8}px;top:${s * 0.85}px;background:${c};color:#fff;font:600 ${s * 0.52}px/1 Alex;padding:${s * 0.2}px ${s * 0.32}px;border-radius:8px;white-space:nowrap">${t}</span></div>`;
const mini = (x, y, w, h) => {
  const u = w / 620;
  return `<div class="a" style="${at(x, y, w, h)}background:#eef3f2;box-shadow:0 20px 40px #0007;overflow:hidden"><div class="a" style="right:0;top:0;bottom:0;width:${118 * u}px;background:#04191d;color:#fff;font:600 ${23 * u}px Alex;padding:${20 * u}px ${16 * u}px">شركتك${[1, 0.8, 0.9, 0.7, 0.85].map((q, k) => `<i style="display:block;height:${9 * u}px;width:${80 * q * u}px;background:${k ? '#ffffff3d' : '#ffb020'};margin-top:${(k ? 20 : 30) * u}px"></i>`).join('')}</div>
<b class="a" style="right:${142 * u}px;top:${18 * u}px;font:600 ${28 * u}px Alex;color:#04191d">نظرة عامة</b>${[0, 1, 2].map((k) => `<div class="a" style="right:${(142 + k * 157) * u}px;top:${70 * u}px;width:${145 * u}px;height:${88 * u}px;background:${k == 2 ? '#0c4048' : '#fff'};color:${k == 2 ? '#fff' : '#04191d'};padding:${12 * u}px;font:500 ${17 * u}px/1.3 Alex">${['الإيرادات', 'المصروفات', 'المستحقات'][k]}<b style="display:block;font:600 ${25 * u}px/1.5 Alex">${['٢٫٤ مليون', '١٫٦ مليون', '٣٢٠ ألف'][k]}</b></div>`).join('')}
<div class="a" style="right:${142 * u}px;top:${172 * u}px;width:${459 * u}px;bottom:${18 * u}px;background:#fff;padding:${18 * u}px">${bars(420 * u, h - 226 * u, 1)}</div></div>`;
};
const phone = (x, y, w, h) => {
  const u = w / 230;
  return `<div class="a" style="${at(x, y, w, h)}background:#fff;box-shadow:0 20px 40px #0008;padding:${20 * u}px ${16 * u}px;color:#04191d;border-radius:${18 * u}px"><span style="font:500 ${15 * u}px Alex;color:#4a6266">بانتظار اعتمادك</span><b style="display:block;font:600 ${25 * u}px/1.5 Alex">أمر شراء</b><b style="display:block;font:600 ${31 * u}px/1.4 Alex;color:#0c5a58">٨٥ ألف ج</b><i style="display:block;height:${9 * u}px;background:#dfe9e7;margin-top:${16 * u}px"></i><i style="display:block;height:${9 * u}px;width:70%;background:#dfe9e7;margin-top:${11 * u}px"></i><div class="a" style="left:${16 * u}px;right:${16 * u}px;bottom:${66 * u}px;height:${40 * u}px;border:${2 * u}px solid #0c4048;font:600 ${18 * u}px/${36 * u}px Alex;text-align:center">تفاصيل</div><div class="a" style="left:${16 * u}px;right:${16 * u}px;bottom:${16 * u}px;height:${42 * u}px;background:#ffb020;font:600 ${20 * u}px/${42 * u}px Alex;text-align:center">اعتماد</div></div>`;
};
const sel = (x, y, w, h, t, s) =>
  `<div class="a" style="${at(x - 6, y - 6, w + 12, h + 12)}border:4px solid #ffb020"></div>${[[x, y], [x + w, y], [x, y + h], [x + w, y + h]].map(([a, b]) => `<i class="a" style="${at(a - 11, b - 11, 22, 22)}background:#fff;border:4px solid #ffb020"></i>`).join('')}<span class="a" style="left:${x + w / 2}px;top:${y + h + 20}px;translate:-50%;direction:ltr;background:#ffb020;color:#04191d;font:600 ${s}px/1 AlexL;padding:${s * 0.3}px ${s * 0.5}px;border-radius:6px;white-space:nowrap">${t}</span>`;
const tools = ['<path d="M5 3l14 7-6 2.500-3 6.500z"/>', '<path d="M7 2v20M17 2v20M2 7h20M2 17h20"/>', '<rect x="4" y="4" width="16" height="16"/>', '<path d="M12 3l5 9-5 9-5-9zM12 10v11"/>', '<path d="M5 5h14M12 5v15"/>'];
const design = (p) => {
  const W = p ? 1000 : 1600,
    H = p ? 1080 : 900,
    th = p ? 104 : 78,
    bar = `<div class="a f" style="${at(0, 0, W, th)}background:#10191b;direction:ltr;padding:0 24px;gap:${p ? 16 : 12}px;color:#d5e3e1">${tools.map((t, k) => `<span style="display:grid;place-items:center;width:${th * 0.7}px;height:${th * 0.7}px;border-radius:8px;${k ? '' : 'background:#ffb020;color:#04191d'}">${ic(t, th * 0.42)}</span>`).join('')}<b style="margin:auto;font:600 ${p ? 36 : 28}px Alex;color:#fff">نظام شركتك</b>${p ? '' : `<span style="background:#ffb020;color:#04191d;font:600 25px/1 Alex;padding:13px 24px 15px;border-radius:8px">معاينة النموذج</span>`}</div>`,
    canvas = `background:#263235 radial-gradient(#ffffff17 2px,transparent 2.5px) 0 0/32px 32px`;
  if (p)
    return `<body style="${canvas}">${bar}<span class="a" style="right:50px;top:136px;font:500 32px Alex;color:#b9cdca">نظرة عامة</span>${mini(50, 186, 900, 470)}${phone(120, 520, 290, 450)}${svg(W, H, '<path d="M600 660C600 820 540 850 436 850m22-20l-22 20 22 20" stroke="#ffb020" stroke-width="6"/>')}${sel(120, 520, 290, 450, '390 × 844', 32)}${cur(640, 800, '#d9542b', 'مصمم الواجهات', 58)}</body>`;
  const sw = ['#06282d', '#0c5a58', '#ffb020', '#c9502a', '#f6e9d3'];
  return `<body style="${canvas}">${bar}
<div class="a" style="${at(1330, 78, 270, 822)}background:#162225;color:#cfe0dd;padding:26px 24px;font:500 27px Alex"><b style="font-weight:600;color:#fff">الشاشات</b>${['نظرة عامة', 'الاعتمادات', 'المشتريات', 'المخزون', 'التقارير'].map((t, k) => `<p class="f" style="gap:14px;margin:0 -12px;margin-top:${k ? 6 : 18}px;padding:11px 12px;${k == 1 ? 'background:#ffb02026;color:#ffc04d' : ''}">${ic('<rect x="4" y="5" width="16" height="14"/>', 26)}${t}</p>`).join('')}</div>
<div class="a" style="${at(0, 78, 250, 822)}background:#162225;color:#cfe0dd;padding:26px 24px;font:500 27px Alex"><b style="font-weight:600;color:#fff">الألوان</b><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:20px 0 38px">${sw.map((c) => `<i style="aspect-ratio:1;background:${c};border:2px solid #ffffff30"></i>`).join('')}</div><b style="font-weight:600;color:#fff">الخط</b><p style="font:600 70px/1.5 Alex;color:#fff">أبجد</p><p style="margin-top:22px;font-weight:600;color:#fff">المكوّنات</p><p style="background:#ffb020;color:#04191d;font:600 27px/1 Alex;text-align:center;padding:16px 0 19px;margin-top:18px">اعتماد</p><p style="border:3px solid #cfe0dd;font:600 27px/1 Alex;text-align:center;padding:13px 0 16px;margin-top:14px">تفاصيل</p></div>
<span class="a" style="right:310px;top:112px;font:500 27px Alex;color:#b9cdca">نظرة عامة</span>${mini(570, 160, 720, 480)}${phone(300, 270, 262, 480)}${svg(W, H, '<path d="M930 645C930 780 720 760 596 700m30-6l-30 6 14 28" stroke="#ffb020" stroke-width="5"/>')}${sel(300, 270, 262, 480, '390 × 844', 25)}${cur(980, 720, '#d9542b', 'مصمم الواجهات', 48)}</body>`;
};

// 2: the code editor: the approval the client asked for, being written, with its tests passing
const K = { k: '#c586c0', b: '#569cd6', f: '#dcdcaa', v: '#9cdcfe', s: '#ce9178', c: '#6a9955', t: '#4ec9b0', w: '#d4d4d4' };
const c = (l) =>
  l.replace(/\{(\w):(.*?)\}\}/g, (_, k, t) => `<span style="color:${K[k]}">${t}</span>`);
const ar = (t) => `<bdi style="font-family:Alex;direction:rtl;font-size:.94em">${t}</bdi>`;
const wideCode = [
  `{c:<span style="margin:0 -14px 0 12px">//</span> ${ar('اعتماد أمر شراء')}}}`,
  `{k:export}} {b:async function}} {f:approveOrder}}(id, user) {`,
  `  {b:const}} {v:order}} = {k:await}} {v:orders}}.{f:find}}(id);`,
  ``,
  `  {k:if}} (!user.{f:can}}({s:'approve'}}, order)) {`,
  `    {k:throw new}} {t:Forbidden}}({s:'${ar('لا تملك الصلاحية')}'}});`,
  `  }`,
  ``,
  `  {k:await}} {v:orders}}.{f:update}}(id, { status: {s:'approved'}} });`,
  `  {k:await}} {f:notify}}(order.owner, {s:'${ar('تم اعتماد طلبك')}'}});`,
  `}`,
];
const slimCode = [
  `{c:<span style="margin:0 -14px 0 12px">//</span> ${ar('اعتماد أمر شراء')}}}`,
  `{b:async function}} {f:approve}}(id, user) {`,
  `  {b:const}} {v:order}} = {k:await}} {f:find}}(id);`,
  ``,
  `  {k:if}} (!user.{f:can}}({s:'approve'}})) {`,
  `    {k:throw new}} {t:Forbidden}}();`,
  `  }`,
  ``,
  `  {k:await}} {f:save}}(id, {s:'approved'}});`,
  `  {k:await}} {f:notify}}(order.owner);`,
  `}`,
];
const act = ['<path d="M8 3h8l4 4v10H8zM8 7H4v14h12v-4"/>', '<circle cx="10" cy="10" r="6"/><path d="M15 15l6 6"/>', '<circle cx="6" cy="5" r="2.500"/><circle cx="6" cy="19" r="2.500"/><circle cx="18" cy="9" r="2.500"/><path d="M6 7.500v9M18 11.500c0 4-8 2-11 5"/>', '<path d="M7 4l12 8-12 8z"/>', '<path d="M4 4h7v7H4zM4 13h7v7H4zM13 13h7v7h-7zM14 3l7 3-3 7-7-3z"/>'];
const code = (p) => {
  const W = p ? 1000 : 1600,
    H = p ? 1080 : 900,
    fsz = p ? 38 : 29,
    lh = p ? 55 : 44,
    ax = p ? 0 : 76,
    ex = p ? 0 : 326,
    tb = p ? 86 : 62,
    top0 = p ? 0 : 50,
    sb = p ? 58 : 42,
    lines = p ? slimCode : wideCode,
    cy = top0 + tb + (p ? 18 : 16),
    ty = p ? 736 : 632,
    x0 = ax + ex,
    git = { 4: '#2ea043', 5: '#2ea043', 6: '#2ea043', 8: '#1b81a8', 9: '#1b81a8' };
  const file = (d, t, k, on) =>
    `<p class="f" style="gap:12px;padding:0 0 0 ${20 + d * 26}px;height:43px;color:${on ? '#fff' : '#c5c5c5'};${on ? 'background:#37373d' : ''}"><span style="color:${k == 'd' ? '#c5c5c5' : k};width:28px;font:600 21px Mono;text-align:center">${k == 'd' ? '⌄' : 'TS'}</span>${t}${on ? '<span style="margin-left:auto;margin-right:18px;color:#e2c08d">M</span>' : ''}</p>`;
  const tests = ['approves a purchase order', p ? 'blocks missing permission' : 'blocks users without permission', 'notifies the order owner'];
  return `<body style="direction:ltr;background:#1e1e1e;color:#d4d4d4;font-family:Mono">
${p ? '' : `<div class="a f" style="${at(0, 0, W, top0)}background:#323233;padding:0 20px;gap:12px">${['#ff5f57', '#febc2e', '#28c840'].map((q) => `<i style="width:18px;height:18px;border-radius:50%;background:${q}"></i>`).join('')}<span class="f" style="margin:auto;width:620px;height:34px;justify-content:center;background:#ffffff14;border:1px solid #ffffff24;border-radius:8px;font:400 21px Mono;color:#ccc">company-system</span></div>
<div class="a" style="${at(0, top0, ax, H)}background:#333333;color:#858585">${act.map((q, k) => `<span style="display:grid;place-items:center;height:76px;${k ? '' : 'color:#fff;border-left:4px solid #fff'}">${ic(q, 38)}</span>`).join('')}</div>
<div class="a" style="${at(ax, top0, ex, H)}background:#252526;font:400 23px Mono;padding-top:18px"><p style="font:400 19px Mono;color:#bbb;padding:0 20px 14px">EXPLORER</p>${file(0, 'approvals', 'd')}${file(1, 'approve.ts', '#519aba', 1)}${file(1, 'approve.test.ts', '#e2a03f')}${file(1, 'notify.ts', '#519aba')}${file(0, 'orders', 'd')}${file(1, 'orders.ts', '#519aba')}${file(1, 'invoice.ts', '#519aba')}${file(0, 'reports', 'd')}${file(1, 'monthly.ts', '#519aba')}${file(0, 'mobile-app', 'd')}${file(1, 'Home.tsx', '#519aba')}</div>`}
<div class="a f" style="${at(x0, top0, W - x0, tb)}background:#252526;font:400 ${p ? 31 : 23}px Mono"><span class="f" style="height:100%;gap:14px;padding:0 26px;background:#1e1e1e;border-top:3px solid #ffb020;color:#fff"><b style="color:#519aba">TS</b>approve.ts<i style="width:13px;height:13px;border-radius:50%;background:#fff"></i></span><span class="f" style="height:100%;gap:14px;padding:0 26px;color:#969696"><b style="color:#e2a03f">TS</b>${p ? 'test.ts' : 'approve.test.ts'}</span></div>
<div class="a" style="left:${x0}px;right:0;top:${cy + 8 * lh}px;height:${lh}px;background:#ffffff0d;border-block:2px solid #ffffff14"></div>
${lines.map((l, k) => `<div class="a" style="left:${x0}px;top:${cy + k * lh}px;height:${lh}px;white-space:pre;font:400 ${fsz}px/${lh}px Mono"><span style="display:inline-block;width:${p ? 74 : 82}px;text-align:right;padding-right:${p ? 24 : 30}px;color:${k == 8 ? '#fff' : '#858585'};font-size:.86em">${k + 1}</span>${git[k] ? `<i class="a" style="left:${p ? 60 : 64}px;top:0;width:6px;height:${lh}px;background:${git[k]}"></i>` : ''}${c(l)}</div>`).join('')}
${p ? '' : `<div class="a" style="right:0;top:${top0 + tb}px;width:112px;height:${ty - top0 - tb}px;border-left:1px solid #ffffff14;padding:16px 12px">${lines.map((l, k) => { const n = l.replace(/<[^>]+>|\{\w:|\}\}/g, '').trimEnd(); return `<i style="display:block;height:5px;margin:0 0 6px ${(n.length - n.trimStart().length) * 3}px;width:${Math.min(80, n.trim().length * 1.7)}px;background:${['#6a9955', '#c586c0', '#569cd6', '', '#c586c0', '#ce9178', '#d4d4d4', '', '#9cdcfe', '#dcdcaa', '#d4d4d4'][k] || 'none'}99"></i>`; }).join('')}</div>`}
<div class="a" style="left:${x0}px;right:0;top:${ty}px;bottom:${sb}px;background:#181818;border-top:2px solid #ffffff24;padding:${p ? 14 : 10}px ${p ? 26 : 28}px;font:400 ${p ? 32 : 25}px/${p ? 50 : 41}px Mono"><p style="font-size:.8em;color:#969696;word-spacing:${p ? 12 : 22}px">PROBLEMS <span style="color:#fff;border-bottom:3px solid #ffb020;padding-bottom:4px">TERMINAL</span></p><p><span style="color:#4ec9b0">$</span> npm test</p>${tests.slice(0, p ? 2 : 3).map((t) => `<p style="color:#bdbdbd"><b style="color:#3fd27a">✓</b> ${t}</p>`).join('')}</div>
<div class="a f" style="left:0;right:0;bottom:0;height:${sb}px;background:#0c5a58;color:#fff;padding:0 22px;gap:28px;font:400 ${p ? 26 : 21}px Mono"><span class="f" style="gap:8px">${ic(act[2], p ? 30 : 24)}approvals</span><span>✓ Tests passed</span>${p ? '' : '<span style="margin-left:auto">TypeScript</span>'}</div>
${p ? cur(716, 408, '#d9542b', 'مطوّر الواجهة', 54) : cur(1210, 318, '#d9542b', 'مطوّر الواجهة', 46)}</body>`;
};

// 3: the system the client ends up with, running
const live = (p) => {
  const W = p ? 1000 : 1600,
    row = (t, a, s) => `<div class="f" style="justify-content:space-between;height:${s * 2.35}px;border-top:2px solid #e3ebe9;font:600 ${s}px Alex">${t}<span class="f" style="gap:${s * 0.7}px;font-weight:500;color:#4a6266">${a}<b style="background:#b3e2cb;color:#12493a;font:600 ${s * 0.82}px/1 Alex;padding:${s * 0.32}px ${s * 0.5}px ${s * 0.42}px">معتمد</b></span></div>`,
    kpi = (x, y, w, h, t, v, d, s) => `<div class="a" style="${at(x, y, w, h)}background:${d ? '#0c4048' : '#fff'};color:${d ? '#fff' : '#04191d'};padding:${s * 0.65}px ${s * 0.8}px"><span style="font:500 ${s}px Alex;color:${d ? '#bcd6d3' : '#4a6266'}">${t}</span><b style="display:block;font:600 ${s * 1.75}px/1.45 Alex">${v}</b></div>`,
    key = (s) => `<span class="f" style="gap:${s * 0.35}px;font:500 ${s}px Alex;color:#4a6266"><i style="width:${s * 0.62}px;height:${s * 0.62}px;background:#0c4048"></i>الإيرادات<i style="width:${s * 0.62}px;height:${s * 0.62}px;background:#ffb020;margin-right:${s * 0.6}px"></i>المصروفات</span>`,
    on = (s) => `<span class="f" style="gap:${s * 0.5}px;background:#b3e2cb;color:#12493a;font:600 ${s}px/1 Alex;padding:${s * 0.45}px ${s * 0.7}px ${s * 0.55}px"><i style="width:${s * 0.5}px;height:${s * 0.5}px;border-radius:50%;background:#1b8f5a"></i>النظام يعمل</span>`;
  if (p)
    return `<body style="background:#e6edec"><div class="a f" style="${at(0, 0, W, 130)}background:#04191d;color:#fff;justify-content:space-between;padding:0 45px;font:600 54px Alex">شركتك${on(33)}</div>${kpi(515, 165, 450, 190, 'الإيرادات', '٢٫٤ مليون ج', 0, 36)}${kpi(35, 165, 450, 190, 'المستحقات', '٣٢٠ ألف ج', 1, 36)}<div class="a" style="${at(35, 390, 930, 370)}background:#fff;padding:26px 32px">${key(34)}<div style="margin-top:24px">${bars(866, 246, 1)}</div></div><div class="a" style="${at(35, 795, 930, 250)}background:#fff;padding:8px 32px">${row('أمر شراء', '٨٥ ألف ج', 45)}${row('عقد توريد', '٣٢٠ ألف ج', 45).replace('border-top:2px', 'border-top:2px')}</div></body>`;
  return `<body style="background:#e6edec"><div class="a" style="${at(1300, 0, 300, 900)}background:#04191d;color:#fff;padding:32px 0;font:600 44px Alex"><p style="padding:0 34px 26px">شركتك</p>${[['نظرة عامة', '<path d="M3 11l9-7 9 7v9H3z"/>'], ['المالية', '<rect x="3" y="6" width="18" height="12"/><circle cx="12" cy="12" r="2.500"/>'], ['المشتريات', '<path d="M3 4h3l3 11h9l3-8H7"/><circle cx="10" cy="19" r="1"/><circle cx="17" cy="19" r="1"/>'], ['المخزون', '<path d="M12 3l8 4.500v9L12 21l-8-4.500v-9zM4 7.500l8 4.500 8-4.500M12 12v9"/>'], ['الموظفون', '<circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 4-6 8-6s8 2 8 6"/>'], ['التقارير', '<path d="M5 20V10M11 20V4M17 20v-7M3 20h18"/>']].map(([t, d], k) => `<p class="f" style="gap:18px;padding:0 34px;height:78px;font:500 32px Alex;${k ? 'color:#c4d6d3' : 'background:#0c4048;border-right:7px solid #ffb020;padding-right:27px'}">${ic(d, 34)}${t}</p>`).join('')}</div>
<div class="a f" style="${at(40, 26, 1220, 76)}justify-content:space-between;font:600 50px Alex;color:#04191d">نظرة عامة${on(29)}</div>${kpi(870, 124, 390, 160, 'الإيرادات', '٢٫٤ مليون ج', 0, 31)}${kpi(455, 124, 390, 160, 'المصروفات', '١٫٦ مليون ج', 0, 31)}${kpi(40, 124, 390, 160, 'مستحقات العملاء', '٣٢٠ ألف ج', 1, 31)}
<div class="a" style="${at(630, 310, 630, 550)}background:#fff;padding:28px 32px">${key(29)}<div style="margin-top:34px">${bars(566, 400, 1)}</div></div><div class="a" style="${at(40, 310, 565, 550)}background:#fff;padding:26px 30px;color:#04191d"><b style="font:600 34px/1.4 Alex;display:block;margin-bottom:16px">طلبات اليوم</b>${row('أمر شراء', '٨٥ ألف', 32)}${row('المرتبات', '٤١٠ آلاف', 32)}${row('عقد توريد', '٣٢٠ ألف', 32)}${row('فاتورة عميل', '٤٥ ألف', 32)}${row('طلب صيانة', '١٢ ألف', 32)}</div></body>`;
};
(async () => {
  const b = await chromium.launch();
  await Promise.all(
    [board, design, code, live].flatMap((f, i) =>
      [0, 1].map(async (p) => {
        const g = await b.newPage({ viewport: p ? { width: 1000, height: 1080 } : { width: 1600, height: 900 } });
        await g.setContent(`<style>${base}</style>${f(p)}`);
        await g.evaluate(() => document.fonts.ready);
        await g.screenshot({ path: `${OUT}/${p ? 'p' : 'w'}${i}.png` });
      }),
    ),
  );
  await b.close();
})();
