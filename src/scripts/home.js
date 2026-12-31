const $ = (s, r = document) => [...r.querySelectorAll(s)],
  hd = document.getElementById('hd'),
  mb = document.getElementById('mb'),
  calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
const flip = (els, i) => els.forEach((e, k) => e.classList.toggle('on', k === i));
const tabs = (el, groups, btns, area, cb) => {
  const pz = el.querySelector('.pz'),
    n = btns[0].length;
  let cur = 0,
    auto = !calm,
    seen = false,
    tm;
  const run = () => {
      clearTimeout(tm);
      el.classList.toggle('auto', auto && seen);
      if (auto && seen) tm = setTimeout(() => show(cur + 1), 6500);
    },
    setAuto = (v) => {
      auto = v;
      pz.classList.toggle('play', !v);
      pz.setAttribute('aria-label', v ? 'إيقاف العرض التلقائي' : 'تشغيل العرض التلقائي');
      pz.title = pz.getAttribute('aria-label');
      run();
    };
  const show = (i) => {
    cur = (i + n) % n;
    el.dataset.i = cur;
    groups.forEach((g) => flip(g, cur));
    cb && cb(cur);
    btns.forEach((l) => {
      l.forEach((b, k) => b.setAttribute(b.hasAttribute('aria-expanded') ? 'aria-expanded' : 'aria-pressed', k === cur));
      const c = l[cur],
        r = c.parentNode;
      if (r.scrollWidth > r.clientWidth + 4 && r.matches('.chips,.sn'))
        r.scrollTo({ left: c.offsetLeft - (r.clientWidth - c.offsetWidth) / 2, behavior: calm ? 'auto' : 'smooth' });
    });
    run();
  };
  setAuto(auto);
  btns.forEach((l) =>
    l.forEach((b, i) =>
      b.addEventListener('click', () => {
        setAuto(false);
        show(i);
      }),
    ),
  );
  pz.addEventListener('click', () => setAuto(!auto));
  let sx = 0,
    sy = 0;
  area.addEventListener(
    'touchstart',
    (e) => {
      sx = e.touches[0].clientX;
      sy = e.touches[0].clientY;
    },
    { passive: true },
  );
  area.addEventListener(
    'touchend',
    (e) => {
      if (e.target.closest('.sn,.cs')) return;
      const d = e.changedTouches[0].clientX - sx,
        v = e.changedTouches[0].clientY - sy;
      if (Math.abs(d) > 45 && Math.abs(d) > Math.abs(v) * 1.5) {
        setAuto(false);
        show(cur + (d > 0 ? 1 : -1));
      }
    },
    { passive: true },
  );
  return {
    el,
    show,
    hold() {
      auto && setAuto(false);
    },
    see(v) {
      if (v !== seen) {
        seen = v;
        el.classList.toggle('see', v);
        run();
      }
    },
  };
};
const nv = document.getElementById('night'),
  ck = document.getElementById('ck'),
  TT = [1420, 1575, 1860];
let cm = 1420,
  cr = 0;
const clock = (i) => {
  const a = cm,
    b = TT[i],
    t0 = performance.now(),
    d = calm || b < a ? 1 : 1500;
  cancelAnimationFrame(cr);
  nv.classList.toggle('day', i === 2);
  const f = (t) => {
    const p = Math.max(0, Math.min(1, (t - t0) / d)),
      e = p < 0.5 ? 2 * p * p : 1 - 2 * (1 - p) ** 2;
    cm = Math.round(a + (b - a) * e);
    const h = Math.floor(cm / 60) % 12 || 12;
    ck.textContent = (h + ':' + String(cm % 60).padStart(2, '0')).replace(/\d/g, (x) => '٠١٢٣٤٥٦٧٨٩'[x]);
    ck.parentNode.setAttribute('aria-label', `${ck.textContent}، انتقل إلى الموعد التالي`);
    if (p < 1) cr = requestAnimationFrame(f);
    else dk();
  };
  cr = requestAnimationFrame(f);
};
const dk = () => {
  const s = secs[idx];
  s && rail.classList.toggle('dk', s.matches('.sv,.nv.day'));
};
const wk = document.getElementById('services'),
  ix = document.getElementById('industries'),
  chs = $('.chips button', wk),
  sn = $('.sn button', ix);
const px = $('.px', wk),
  pgo = $('.px-go', wk),
  nt = wk.querySelector('.sph-t');
let ntm;
const note = (t) => {
  clearTimeout(ntm);
  nt.classList.toggle('on', !!t);
  if (!t) return;
  nt.textContent = t;
  ntm = setTimeout(() => nt.classList.remove('on'), 3200);
};
const T = [
  tabs(wk, [$('.lst>li', wk), $('.ui', wk), $('.pu', wk), chs, $('.px', wk)], [$('.lst>li>button', wk), chs], wk, () => note('')),
  tabs(ix, [$('.sb>picture', ix), $('.sp>article', ix), $('.sk>div', ix), sn], [sn], ix),
  tabs(nv, [$('.nb button', nv), $('.nx>div', nv), $('.ncard>div', nv)], [$('.nb button', nv)], nv, clock),
];
const S = T[0],
  ui = $('.ui', wk),
  pu = $('.pu', wk),
  ty = $('.try', wk),
  ap = $('.ap li', ui[0]),
  wt = (p, b, s, t) => {
    p.querySelector('b').textContent = b;
    p.querySelector('small').textContent = s;
    p.querySelector('button').textContent = t;
  };
$('.hero-cap a').forEach((a) =>
  a.addEventListener('click', () => {
    S.hold();
    S.show(+a.dataset.s);
  }),
);
const again = (...e) =>
  e.forEach((x) => {
    x.classList.remove('on');
    void x.offsetWidth;
    x.classList.add('on');
  });
const LB = [
  ['مرتبات الشهر', '٤١٠ آلاف ج', 'اعتمد المرتبات'],
  ['عقد توريد', '٣٢٠ ألف ج', 'اعتمد عقد التوريد'],
];
let ne = 0;
const ACT = [
  () => {
    if (ne === 0) ui[0].classList.add('live');
    if (ne > 2) return;
    ap[ne].classList.add('fin');
    note(['اعتُمد أمر الشراء', 'اعتُمدت المرتبات', 'اعتُمد عقد التوريد'][ne]);
    $('li', px[0])[ne].classList.add('fin');
    ne++;
    if (ne > 2) px[0].querySelector('.px-h3').textContent = 'لا طلبات معلّقة';
    const n = LB[ne - 1];
    n ? wt(pu[0], n[0], n[1], 'اعتماد') : wt(pu[0], 'لا طلبات معلّقة', 'اعتمدت كل شيء', 'تم');
    ty[0].textContent = n ? n[2] : 'اعتمدت كل الطلبات';
    ty[0].disabled = !n;
  },
  () => {
    px[1].classList.add('hit');
    note('سُجّلت المكالمة في ملف العميل');
    const c = ui[1].querySelector('.cd');
    c.classList.add('hit');
    c.querySelector('small').textContent = 'تم الاتصال الآن';
    wt(pu[1], 'سُجّلت المكالمة', 'في ملف العميل', 'تم');
    ty[1].textContent = 'سُجّلت في ملف العميل';
    ty[1].disabled = true;
  },
  () => {
    const o = pu[2].classList.toggle('site');
    px[2].classList.toggle('hit', o);
    ty[2].textContent = o ? 'أغلق الموقع' : 'افتح الموقع على الهاتف';
    pu[2].querySelector('button').textContent = o ? 'إغلاق' : 'افتح';
  },
  () => {
    px[3].classList.add('hit');
    px[3].querySelector('.px-t b').textContent = 'لا طلبات معلّقة';
    setTimeout(() => note('وصل الاعتماد إلى الفريق'), 700);
    const c = ui[3].querySelector('.c');
    c.querySelector('.ah b').textContent = 'لا طلبات معلّقة';
    $('p', c).forEach((p, k) => {
      p.style.setProperty('--k', k);
      p.classList.add('hit');
      p.querySelector('em').textContent = 'معتمد';
    });
    c.querySelector('.toast').textContent = 'اعتُمدت الطلبات الثلاثة';
    again(ui[3]);
    wt(pu[3], 'اعتُمدت الطلبات', 'وأُخطر الفريق', 'تم');
    ty[3].textContent = 'اعتُمدت الطلبات';
    ty[3].disabled = true;
  },
  () => {
    again(ui[4]);
    px[4].classList.remove('hit');
    void px[4].offsetWidth;
    px[4].classList.add('hit');
    setTimeout(() => +wk.dataset.i === 4 && note('صدرت الفاتورة تلقائيًا'), 3000);
    wt(pu[4], 'جارٍ التنفيذ', 'من الموقع إلى ERP', '…');
    setTimeout(() => wt(pu[4], 'صدرت الفاتورة', 'وأُرسلت للعميل', 'أعد'), 3000);
    ty[4].textContent = 'أرسل طلبًا آخر';
  },
];
ACT.forEach((f, k) => {
  const g = () => {
    S.hold();
    if (ty[k].disabled) return;
    f();
    pgo[k].disabled = ty[k].disabled;
    pgo[k].textContent = k === 2 ? (px[2].classList.contains('hit') ? 'العودة إلى الرئيسية' : 'استكشف المشروعات') : ty[k].textContent;
  };
  ty[k].addEventListener('click', g);
  pu[k].querySelector('button').addEventListener('click', g);
  pgo[k].addEventListener('click', g);
});
nv.querySelector('.nc').addEventListener('click', () => {
  T[2].hold();
  T[2].show((+nv.dataset.i + 1) % 3);
});
const pick = (v) => {
  const r = $('input[name=biz]').find((x) => x.value === v);
  if (r) {
    r.checked = true;
    r.dispatchEvent(new Event('input', { bubbles: true }));
    const c = r.closest('.cs');
    if (c.scrollWidth > c.clientWidth + 4) {
      const l = r.parentNode;
      c.scrollLeft += l.getBoundingClientRect().right - c.getBoundingClientRect().right;
    }
  }
};
const NB = $('input[name=need]'),
  NO = NB[NB.length - 1];
NB.forEach((x) =>
  x.addEventListener('change', () => {
    if (x.checked)
      NB.forEach((y) => {
        if (y !== x && (x === NO || y === NO)) y.checked = false;
      });
    paint();
  }),
);
$('.ask').forEach((a, i) =>
  a.addEventListener('click', () => {
    const w = [[0], [0, 3], [2, 3], [2, 3], [0, 3]][i];
    NB.forEach((x, k) => (x.checked = w.includes(k)));
    pick(a.dataset.b);
    step(2);
  }),
);
const DO = [
  (c) => {
    const l = c.querySelector('.n');
    l.className = 'd';
    l.querySelector('em').textContent = 'اعتمد';
  },
  (c) => c.querySelector('.pb').classList.add('sent'),
  (c) => {
    const p = $('.pb p em', c),
      u = $('.pb u', c);
    p[0].textContent = '٢٦ علبة';
    p[1].textContent = '٢٨ علبة';
    u[0].style.cssText = 'width:52%';
    u[1].style.cssText = 'width:56%';
  },
  (c) => {
    c.querySelector('.un .r').className = 's new';
    $('.pb em', c)[0].textContent = '٢٠ من ٢٢';
    $('.pb u', c)[0].style.cssText = 'width:91%';
  },
  (c) => {
    $('.sl i', c)[2].className = 'p';
  },
];
$('.sk>div').forEach((c, i) =>
  c.querySelector('.go3').addEventListener('click', (e) => {
    const b = e.currentTarget;
    if (b.disabled) return;
    T[1].hold();
    DO[i](c);
    b.disabled = true;
    b.classList.add('ok');
    b.textContent = 'تم';
    c.querySelector('.dn').textContent = b.dataset.done;
  }),
);
// Hero lamp: all three diamonds are lit; choosing one lights it alone and names its service
const hero = document.getElementById('top'),
  dia = $('.gem-btn', hero),
  cap = $('.hero-cap p', hero),
  ls = $('.ls', hero);
let lt = 0;
const light = (i) => {
    hero.classList.toggle('lit', i >= 0);
    flip(ls, i);
    flip(cap, i + 1);
    dia.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
  },
  box = hero.querySelector('.hero-cap'),
  // Goes round on its own; waits while the section is away or the visitor is on the caption, and ends at the first choice
  tour = (i) => {
    lt = setTimeout(
      () => {
        if (document.hidden || hero.classList.contains('off') || box.matches(':hover, :focus-within')) return tour(i);
        light(i > 2 ? -1 : i);
        tour((i + 1) % 4);
      },
      i ? 4800 : 4200,
    );
  };
dia.forEach((b, i) =>
  b.addEventListener('click', () => {
    clearTimeout(lt);
    hero.classList.remove('ask-lamp');
    light(b.getAttribute('aria-pressed') === 'true' ? -1 : i);
  }),
);
const wire = () => {
  const m = matchMedia('(max-width:900px) and (orientation:portrait),(min-width:901px) and (max-aspect-ratio:1/1)'),
    put = () =>
      Promise.all(
        ls.map((p) => {
          const g = p.firstElementChild || p.appendChild(new Image());
          g.alt = '';
          g.src = m.matches ? p.dataset.tall : p.dataset.wide;
          return g.decode().catch(() => {});
        }),
      );
  m.addEventListener('change', put);
  hero.classList.add('ask-lamp');
  put().then(() => calm || dia.some((b) => b.getAttribute('aria-pressed') === 'true') || tour(0));
};
document.readyState === 'complete' ? wire() : addEventListener('load', wire);
const root = document.documentElement,
  secs = [...$('main>section'), document.querySelector('footer')],
  rail = document.querySelector('.rail'),
  rb = $('button', rail),
  links = $('nav#nv .hl>a'),
  top0 = document.getElementById('top');
const fm = document.getElementById('fm');
let mode = '',
  idx = -1,
  busy = false,
  raf = 0;
const vsec = document.getElementById('approach'),
  rg = document.getElementById('rg'),
  VI = $('.vw img', vsec),
  ln = vsec.querySelector('.ln'),
  VA = $('.vp article', vsec),
  VB = $('.vb button', vsec),
  VS = vsec.querySelector('.vs');
const tall = matchMedia('(max-width:1000px) and (min-height:501px),(min-width:1001px) and (max-aspect-ratio:1/1)');
let vv = 0,
  vr = 0,
  vt = 0,
  vd = false;
const draw = (v) => {
  vv = v = Math.max(0, Math.min(3, v));
  const k = Math.floor(v),
    f = v - k,
    x = tall.matches ? 81 - 62 * f : 62 - 60 * f,
    n = Math.round(v);
  VI.forEach((e, i) => {
    e.style.visibility = i === k || (i === k + 1 && f > 0.002) ? 'visible' : 'hidden';
    e.style.clipPath = i === k + 1 && f ? `inset(0 0 0 ${x}%)` : 'none';
  });
  ln.style.left = x + '%';
  ln.style.opacity = f > 0.01 && f < 0.99 ? 1 : 0;
  rg.value = v;
  rg.style.setProperty('--v', v / 3);
  rg.setAttribute('aria-valuetext', VB[n].textContent + ': ' + VA[n].querySelector('h3').textContent);
  VA.forEach((e, i) => e.classList.toggle('on', i === n));
  VB.forEach((e, i) => {
    e.classList.toggle('on', i <= n);
    e.setAttribute('aria-pressed', i === n);
  });
};
const glide = (to, d, cb) => {
  cancelAnimationFrame(vr);
  const a = vv,
    t0 = performance.now();
  d = calm ? 1 : d;
  const f = (t) => {
    const p = Math.min(1, (t - t0) / d);
    draw(a + (to - a) * (p < 0.5 ? 2 * p * p : 1 - 2 * (1 - p) ** 2));
    if (p < 1) vr = requestAnimationFrame(f);
    else cb && cb();
  };
  vr = requestAnimationFrame(f);
};
const stopV = () => {
    vd = true;
    clearTimeout(vt);
    cancelAnimationFrame(vr);
    vsec.classList.add('did');
  },
  play = (o) => {
    clearTimeout(vt);
    if (!o) {
      if (!vd) {
        cancelAnimationFrame(vr);
        draw(Math.round(vv));
      }
      return;
    }
    if (vd || calm) return;
    const nxt = () => {
      if (vv > 2.99) {
        vd = true;
        return;
      }
      glide(Math.floor(vv) + 1, 1500, () => (vt = setTimeout(nxt, 1900)));
    };
    vt = setTimeout(nxt, 1700);
  };
rg.addEventListener('input', () => {
  const x = +rg.value;
  stopV();
  draw(x);
});
rg.addEventListener('change', () => glide(Math.round(vv), 350));
rg.addEventListener('keydown', (e) => {
  const d = { ArrowLeft: 1, ArrowUp: 1, ArrowRight: -1, ArrowDown: -1 }[e.key];
  if (d) {
    e.preventDefault();
    stopV();
    glide(Math.max(0, Math.min(3, Math.round(vv) + d)), 600);
  }
});
VB.forEach((b, i) =>
  b.addEventListener('click', () => {
    stopV();
    glide(i, Math.max(500, Math.abs(i - vv) * 800));
  }),
);
{
  let x0 = null,
    v0 = 0,
    w = 1;
  VS.addEventListener('pointerdown', (e) => {
    if (e.button) return;
    x0 = e.clientX;
    v0 = vv;
    w = VS.firstElementChild.offsetWidth * (tall.matches ? 0.4 : 0.26);
  });
  addEventListener('pointermove', (e) => {
    if (x0 === null) return;
    const d = x0 - e.clientX;
    if (Math.abs(d) > 5 || vsec.classList.contains('dg')) {
      if (!vsec.classList.contains('dg')) {
        stopV();
        vsec.classList.add('dg');
      }
      draw(v0 + d / w);
    }
  });
  const end = () => {
    if (x0 === null) return;
    x0 = null;
    if (vsec.classList.contains('dg')) {
      vsec.classList.remove('dg');
      glide(Math.round(vv), 350);
    }
  };
  addEventListener('pointerup', end);
  addEventListener('pointercancel', end);
}
draw(0);
const tops = () => {
  let y = 0;
  const m = root.scrollHeight - innerHeight;
  return secs.map((e) => {
    const t = Math.min(y, m);
    y += e.offsetHeight;
    return t;
  });
};
const nk = document.querySelector('.hl');
const mark = () => {
  const a = nk.querySelector('.now');
  nk.style.setProperty('--o', a ? 1 : 0);
  if (a) nk.style.setProperty('--x', a.offsetLeft + a.offsetWidth / 2 + 'px');
};
document.fonts?.ready.then(mark);
addEventListener('resize', mark);
const active = (i) => {
  if (i === idx) return;
  idx = i;
  const s = secs[i];
  s.classList.add('here');
  top0.classList.toggle('off', i !== 0);
  T.forEach((t) => t.see(t.el === s));
  play(s === vsec);
  hd.classList.toggle('on', i > 0);
  const k = Math.min(i, rb.length - 1);
  rail.style.setProperty('--i', k);
  dk();
  rb.forEach((b, n) => b.setAttribute('aria-current', n === k));
  links.forEach((a) => a.classList.toggle('now', document.querySelector(a.hash) === s));
  hd.style.setProperty('--pr', i / (secs.length - 1));
  mark();
};
const near = () => {
  const t = tops();
  let k = 0;
  t.forEach((v, i) => {
    if (v <= scrollY + innerHeight * 0.5 && (i < t.length - 1 || scrollY >= v - 4)) k = i;
  });
  return k;
};
const go = (i) => {
  i = Math.max(0, Math.min(secs.length - 1, i));
  const a = scrollY,
    b = tops()[i],
    t0 = performance.now(),
    D = calm ? 1 : 780;
  cancelAnimationFrame(raf);
  busy = true;
  active(i);
  const f = (t) => {
    const p = Math.min(1, (t - t0) / D),
      e = p < 0.5 ? 8 * p ** 4 : 1 - (-2 * p + 2) ** 4 / 2;
    scrollTo({ top: a + (b - a) * e, behavior: 'instant' });
    if (p < 1) raf = requestAnimationFrame(f);
    else busy = false;
  };
  raf = requestAnimationFrame(f);
};
const fit = () => {
  root.classList.remove('step', 'snap');
  root.style.setProperty('--vh', innerHeight + 'px');
  const fine = matchMedia('(hover:hover) and (pointer:fine)').matches,
    big = Math.max(...secs.slice(0, -1).map((e) => e.offsetHeight)) / innerHeight;
  mode = innerHeight < 500 ? '' : big < 1.005 ? 'step' : !fine && big < 1.3 ? 'snap' : '';
  if (mode) root.classList.add(mode);
};
let gT = 0,
  gD = 0,
  acc = 0,
  fired = false,
  fT = 0;
addEventListener(
  'wheel',
  (e) => {
    if (mode !== 'step' || hd.classList.contains('open') || e.ctrlKey || Math.abs(e.deltaX) > Math.abs(e.deltaY)) return;
    const ta = e.target.closest('textarea');
    if (ta && ta.scrollHeight > ta.clientHeight + 2) return;
    e.preventDefault();
    const t = e.timeStamp,
      dy = e.deltaY * (e.deltaMode ? 33 : 1),
      d = Math.abs(dy);
    if (t - gT > 140 || (!busy && fired && (d > gD * 1.5 + 8 || (d >= 80 && t - fT > 950)))) {
      acc = 0;
      fired = false;
    }
    gT = t;
    gD = d;
    acc += dy;
    if (!fired && !busy && Math.abs(acc) > 12) {
      fired = true;
      fT = t;
      go(idx + Math.sign(acc));
    }
  },
  { passive: false },
);
const typing = () => fm.contains(document.activeElement) && document.activeElement.matches('textarea, input[type=text], input[type=tel]');
let t0 = null,
  tk = 0;
addEventListener(
  'touchstart',
  (e) => {
    t0 = e.touches.length > 1 ? null : { x: e.touches[0].clientX, y: e.touches[0].clientY };
    tk = 0;
  },
  { passive: true },
);
addEventListener(
  'touchmove',
  (e) => {
    if (
      mode !== 'step' ||
      hd.classList.contains('open') ||
      !t0 ||
      e.touches.length > 1 ||
      typing() ||
      (window.visualViewport && visualViewport.scale > 1.02)
    )
      return;
    const dx = e.touches[0].clientX - t0.x,
      dy = e.touches[0].clientY - t0.y;
    if (!tk) tk = Math.abs(dy) >= Math.abs(dx) ? 1 : 3;
    if (tk === 3) return;
    if (e.cancelable) e.preventDefault();
    if (tk === 1 && !busy && Math.abs(dy) > 26) {
      tk = 2;
      go(idx - Math.sign(dy));
    }
  },
  { passive: false },
);
addEventListener('keydown', (e) => {
  if (e.key === 'Escape') menu(false);
  if (mode !== 'step' || e.altKey || e.ctrlKey || e.metaKey || e.target.closest('input,select,textarea')) return;
  const sp = e.key === ' ';
  if (sp && e.target.closest('button,a')) return;
  const n =
    { ArrowDown: idx + 1, PageDown: idx + 1, ArrowUp: idx - 1, PageUp: idx - 1, Home: 0, End: secs.length - 1 }[e.key] ??
    (sp ? idx + (e.shiftKey ? -1 : 1) : null);
  if (n === null) return;
  e.preventDefault();
  if (!busy) go(n);
});
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href^="#"]');
  if (!a) return;
  menu(false);
  const t = document.querySelector(a.hash);
  if (mode === 'step' && t) {
    e.preventDefault();
    go(secs.indexOf(t));
  }
});
rb.forEach((b, i) => b.addEventListener('click', () => (mode === 'step' ? go(i) : secs[i].scrollIntoView())));
let q = 0,
  idle;
addEventListener(
  'scroll',
  () => {
    if (busy) return;
    q ||
      (q = requestAnimationFrame(() => {
        q = 0;
        if (!busy) active(near());
      }));
    clearTimeout(idle);
    if (mode === 'step')
      idle = setTimeout(() => {
        const k = near();
        if (!busy && !typing() && Math.abs(tops()[k] - scrollY) > 4) go(k);
      }, 260);
  },
  { passive: true },
);
let lw = innerWidth;
addEventListener('resize', () => {
  const k = idx;
  // The keyboard shrinks the page in some browsers: keep the question being answered below the header
  if (typing())
    return void requestAnimationFrame(() => {
      const open = innerHeight < parseInt(root.style.getPropertyValue('--vh')) - 120;
      scrollTo({ top: open ? scrollY + PS[sp].getBoundingClientRect().top - 84 : tops()[idx], behavior: 'instant' });
    });
  if (mode === 'snap' && innerWidth === lw) return;
  lw = innerWidth;
  fit();
  if (mode === 'step') scrollTo({ top: tops()[k], behavior: 'instant' });
});
fm.addEventListener('focusin', () => mode === 'snap' && root.classList.remove('snap'));
fm.addEventListener('focusout', () =>
  setTimeout(() => mode === 'snap' && !fm.contains(document.activeElement) && root.classList.add('snap'), 300),
);
fm.addEventListener('focusout', () =>
  setTimeout(() => mode === 'step' && !typing() && !busy && Math.abs(tops()[idx] - scrollY) > 4 && go(idx), 350),
);
addEventListener('hashchange', () => {
  const t = location.hash && document.querySelector(location.hash);
  if (mode === 'step' && t) go(secs.indexOf(t));
});
if (!calm) root.classList.add('anim');
// Direct links and short screens need the real heights at once
if (location.hash || innerHeight < 500) secs.forEach((e) => e.classList.add('drawn'));
fit();
active(near());
// Sections below the first screen are laid out one at a time while the page is idle (.rest in home.css), then measured
const idleRun = window.requestIdleCallback ? (f) => requestIdleCallback(f, { timeout: 600 }) : (f) => setTimeout(f, 60);
const rest = secs.filter((e) => e !== top0 && !e.classList.contains('drawn'));
const ready = new Promise((done) => {
  const next = () => {
    const s = rest.shift();
    if (!s) return done();
    s.classList.add('drawn');
    requestAnimationFrame(() => setTimeout(() => idleRun(next)));
  };
  const start = () => idleRun(next);
  document.readyState === 'complete' ? start() : addEventListener('load', start);
});
Promise.all([ready, document.fonts.ready]).then(() => {
  fit();
  if (mode === 'step' && !busy && !typing() && Math.abs(tops()[idx] - scrollY) > 4) scrollTo({ top: tops()[idx], behavior: 'instant' });
  if (location.hash && mode === 'step') {
    const t = document.querySelector(location.hash);
    t && go(secs.indexOf(t));
  }
});
const menu = (o) => {
  hd.classList.toggle('open', o);
  root.classList.toggle('menu-open', o);
  mb.setAttribute('aria-expanded', o);
};
mb.addEventListener('click', () => menu(!hd.classList.contains('open')));
const v = (n) =>
    n == 'need'
      ? $('input[name=need]:checked')
          .map((x) => x.value)
          .join('، ')
      : (fm.elements[n].value || '').trim(),
  HN = {
    'شركات ومجموعات': 'الاعتمادات تتأخر بين الأقسام',
    'شركات السياحة والحج والعمرة': 'ملفات المعتمرين موزعة على أكثر من شيت',
    'سلاسل الصيدليات': 'لا نعرف مخزون كل فرع لحظيًا',
    'إدارة العقارات': 'نتابع الإيجارات والعقود يدويًا',
    'مراكز طبية ومستشفيات': 'المواعيد تتعارض بين العيادات',
  },
  cx = document.querySelector('.cx'),
  ok = document.getElementById('ok'),
  nx = document.getElementById('nx'),
  bk = document.getElementById('bk'),
  PS = [...cx.querySelector('.ps').children];
const qk = $('.qk button', cx);
let sp = 0;
function paint() {
  qk[0].textContent = HN[v('biz')] || 'خطوة تتكرر يدويًا كل يوم';
  const said = v('note').split('، ');
  qk.forEach((b) => b.setAttribute('aria-pressed', said.includes(b.textContent)));
  fm.elements.note.placeholder = 'مثال: ' + (HN[v('biz')] || 'خطوة تتكرر يدويًا كل يوم');
  const L = [v('need'), v('biz'), v('note') || (sp === last ? 'نحددها معًا' : '')];
  L.forEach((x, k) => {
    document.getElementById('b' + (k + 1)).textContent = x;
    cx.classList.toggle('a' + k, !!x);
  });
  cx.style.setProperty('--n', L.filter(Boolean).length);
}
const wa = document.getElementById('wa'),
  ml = document.getElementById('ml'),
  WA = wa.getAttribute('href'),
  ML = ml.getAttribute('href');
function send() {
  const t =
      'مرحبًا چونيكس تك، هذا ملخص مشروعي:\nالاحتياج: ' + v('need') + '\nالقطاع: ' + v('biz') + (v('note') ? '\nالتفاصيل: ' + v('note') : ''),
    e = encodeURIComponent;
  wa.href = WA + '?text=' + e(t);
  ml.href = ML + '?subject=' + e('مشروع جديد: ' + v('biz')) + '&body=' + e(t.replace(/\n/g, '\r\n'));
}
wa.addEventListener('click', () => (ok.textContent = 'اضغط «إرسال» داخل واتساب.'));
ml.addEventListener('click', () => (ok.textContent = 'أرسل الرسالة من برنامج الإيميل.'));
const api = fm.dataset.api,
  last = PS.length - 1;
let sending = false,
  reqId = '';
function step(n, f) {
  sp = n;
  ok.textContent = '';
  PS.forEach((e, k) => {
    e.classList.toggle('on', k === n);
    e.inert = k !== n;
  });
  const end = n === last;
  cx.classList.toggle('ready', end);
  document.getElementById('pn').textContent = !end
    ? 'السؤال ' + '١٢٣٤'[n] + ' من ' + '١٢٣٤'[last - 1]
    : api
      ? 'وصلنا طلبك، وسنتواصل معك.'
      : 'أرسل الملخص إلينا عبر:';
  cx.style.setProperty('--p', Math.min(1, (n + 1) / last));
  nx.textContent = n < last - 1 ? 'التالي' : api ? 'أرسل الطلب' : 'جهّز الملخص';
  nx.hidden = end;
  wa.hidden = ml.hidden = !end || !!api;
  if (end) send();
  bk.textContent = !end ? 'رجوع' : api ? 'أرسل طلبًا آخر' : 'عدّل';
  bk.hidden = !n;
  paint();
  if (f) PS[n].querySelector('[tabindex]').focus({ preventScroll: true });
}
const latin = (t) => t.replace(/[٠-٩]/g, (d) => d.charCodeAt(0) - 1632).replace(/[۰-۹]/g, (d) => d.charCodeAt(0) - 1776);
async function deliver() {
  const name = v('name'),
    phone = latin(v('phone')).replace(/[^\d+]/g, ''),
    bad = name.length < 2 ? 'name' : /^\+?\d{8,15}$/.test(phone) ? '' : 'phone';
  ['name', 'phone'].forEach((k) => fm.elements[k].setAttribute('aria-invalid', k === bad));
  if (bad) {
    ok.textContent = bad === 'name' ? 'اكتب اسمك.' : 'اكتب رقم هاتف صحيحًا.';
    return fm.elements[bad].focus({ preventScroll: true });
  }
  if (v('website')) return step(last, 1); // only bots fill the hidden field
  sending = true;
  nx.setAttribute('aria-busy', true);
  nx.textContent = 'جارٍ الإرسال…';
  // One id per request, so sending again after a lost answer cannot save it twice
  reqId ||= [...crypto.getRandomValues(new Uint8Array(15))].map((b) => b.toString(36).padStart(2, '0')).join('');
  const data = { need: v('need'), sector: v('biz'), problem: v('note'), name, phone, status: 'new' };
  let sent = false;
  try {
    const r = await fetch(api, {
      method: 'POST',
      signal: AbortSignal.timeout(15000),
      body: JSON.stringify({
        writes: [
          {
            update: {
              name: fm.dataset.path + reqId,
              fields: Object.fromEntries(Object.entries(data).map(([k, x]) => [k, { stringValue: x }])),
            },
            updateTransforms: [{ fieldPath: 'createdAt', setToServerValue: 'REQUEST_TIME' }],
            currentDocument: { exists: false },
          },
        ],
      }),
    });
    sent = r.ok || r.status === 409;
  } catch {}
  sending = false;
  nx.removeAttribute('aria-busy');
  if (sent) {
    reqId = '';
    return step(last, 1);
  }
  nx.textContent = 'أعد المحاولة';
  send();
  wa.hidden = false;
  ok.textContent = 'لم يصل الطلب. أعد المحاولة أو أرسله عبر واتساب.';
}
fm.addEventListener('input', () => {
  ok.textContent = '';
  paint();
});
qk.forEach((b) =>
  b.addEventListener('click', () => {
    const l = v('note').split('، ').filter(Boolean),
      t = b.textContent;
    fm.elements.note.value = (l.includes(t) ? l.filter((x) => x !== t) : [...l, t]).join('، ');
    paint();
  }),
);
bk.addEventListener('click', () => {
  if (sending) return;
  if (sp === last && api) {
    fm.reset();
    paint();
  }
  step(sp === last ? 0 : sp - 1, 1);
});
step(0);
fm.addEventListener('submit', (e) => {
  e.preventDefault();
  if (sending || sp === last) return;
  if (sp < 2 && !v(['need', 'biz'][sp])) return void (ok.textContent = 'اختر إجابة واحدة على الأقل.');
  if (api && sp === last - 1) deliver();
  else step(sp + 1, 1);
});
const ow = document.getElementById('work'),
  views = $('.ov button', ow);
const o3 = ow.querySelector('.o3');
const view = (v) => {
  v = (v + views.length) % views.length;
  views.forEach((x) => x.setAttribute('aria-pressed', +x.dataset.v === v));
  $('.oi img', ow).forEach((x) => x.classList.toggle('on', +x.dataset.v === v));
  $('.o3-p', o3).forEach((x) => (x.dataset.p = (+x.dataset.v - v + views.length) % views.length));
  o3.dataset.v = v;
};
view(0);
views.forEach((b) => b.addEventListener('click', () => view(+b.dataset.v)));
$('.o3-p', o3).forEach((x) => x.addEventListener('click', () => view(+x.dataset.v)));
let ox = 0,
  oy = 0;
o3.addEventListener(
  'touchstart',
  (e) => {
    ox = e.touches[0].clientX;
    oy = e.touches[0].clientY;
  },
  { passive: true },
);
o3.addEventListener(
  'touchend',
  (e) => {
    const d = e.changedTouches[0].clientX - ox;
    if (Math.abs(d) > 40 && Math.abs(d) > Math.abs(e.changedTouches[0].clientY - oy) * 1.5) view(+o3.dataset.v + (d > 0 ? 1 : -1));
  },
  { passive: true },
);
