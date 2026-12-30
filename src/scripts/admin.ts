import { initializeApp } from 'firebase/app';
import {
  connectAuthEmulator,
  getAuth,
  onAuthStateChanged,
  sendPasswordResetEmail,
  signInWithEmailAndPassword,
  signOut,
} from 'firebase/auth';
import {
  collection,
  connectFirestoreEmulator,
  deleteDoc,
  doc,
  getFirestore,
  limit,
  onSnapshot,
  orderBy,
  query,
  updateDoc,
} from 'firebase/firestore';
import type { Timestamp } from 'firebase/firestore';
import { emulator, firebase } from '../config';

const app = initializeApp({ ...firebase, authDomain: `${firebase.projectId}.firebaseapp.com` });
const auth = getAuth(app);
const db = getFirestore(app);
if (emulator) {
  connectAuthEmulator(auth, 'http://127.0.0.1:9099', { disableWarnings: true });
  connectFirestoreEmulator(db, '127.0.0.1', 8080);
}

type Status = 'new' | 'contacted' | 'quoted' | 'won' | 'closed';
interface Request {
  id: string;
  need: string;
  sector: string;
  problem: string;
  name: string;
  phone: string;
  status: Status;
  note?: string;
  createdAt: Timestamp | null;
}
const statuses: Record<Status, string> = { new: 'جديد', contacted: 'تم التواصل', quoted: 'عرض سعر', won: 'تم الاتفاق', closed: 'مغلق' };

const $ = <T extends HTMLElement = HTMLElement>(id: string) => document.getElementById(id) as T;
const login = $<HTMLFormElement>('login');
const find = $<HTMLInputElement>('find');
const one = $('one');
const page = 100;
let all: Request[] = [];
let tab: Status | 'all' = 'all';
let open = '';
let size = page;
let stop: (() => void) | undefined;

function el<K extends keyof HTMLElementTagNameMap>(tag: K, props: Record<string, unknown> = {}, ...kids: (Node | string)[]) {
  const e = document.createElement(tag);
  for (const [k, x] of Object.entries(props)) k in e ? Object.assign(e, { [k]: x }) : e.setAttribute(k, String(x));
  e.append(...kids);
  return e;
}
const date = (r: Request, long = false) =>
  r.createdAt
    ? new Intl.DateTimeFormat(
        'ar-EG',
        long ? { dateStyle: 'full', timeStyle: 'short' } : { dateStyle: 'medium', timeStyle: 'short' },
      ).format(r.createdAt.toDate())
    : '';
const number = (n: number) => n.toLocaleString('ar-EG');

// 01… is an Egyptian mobile and 05… a Saudi one; anything else is taken as written with its country code
function international(phone: string) {
  const d = phone.replace(/^\+|^00/, '');
  if (/^01\d{9}$/.test(d)) return `2${d}`;
  if (/^05\d{8}$/.test(d)) return `966${d.slice(1)}`;
  return d;
}
function fail(text = '') {
  $('err').textContent = text;
  $('err').hidden = !text;
}

function drawList() {
  const count = (s: Status) => all.filter((r) => r.status === s).length;
  const fresh = count('new');
  document.title = `${fresh ? `(${number(fresh)}) ` : ''}طلبات المشاريع | چونيكس تك`;
  $('tabs').replaceChildren(
    ...(['all', ...Object.keys(statuses)] as (Status | 'all')[]).map((s) => {
      const b = el(
        'button',
        { type: 'button', 'aria-pressed': tab === s, 'data-s': s },
        s === 'all' ? 'الكل' : statuses[s],
        el('b', {}, number(s === 'all' ? all.length : count(s))),
      );
      b.onclick = () => {
        tab = s;
        drawList();
        $('tabs').querySelector<HTMLElement>(`[data-s=${s}]`)?.focus();
      };
      return b;
    }),
  );
  const q = find.value.trim().toLowerCase();
  const shown = all.filter(
    (r) =>
      (tab === 'all' || r.status === tab) && (!q || [r.name, r.phone, r.sector, r.need, r.problem].join(' ').toLowerCase().includes(q)),
  );
  $('list').replaceChildren(
    ...shown.map((r) => {
      const b = el(
        'button',
        { type: 'button', 'aria-current': open === r.id },
        el('strong', {}, r.name),
        el('span', { className: `st ${r.status}` }, statuses[r.status]),
        el('span', { className: 'what' }, `${r.need}، ${r.sector}`),
        el('time', {}, date(r)),
      );
      b.onclick = () => show(r.id, true);
      return el('li', {}, b);
    }),
  );
  $('none').hidden = shown.length > 0;
  $('none').textContent = all.length ? 'لا توجد طلبات مطابقة.' : 'لم تصل طلبات بعد. أول طلب من الموقع سيظهر هنا مباشرة.';
  $('more').hidden = all.length < size;
}

function show(id: string, focus = false) {
  open = id;
  const r = all.find((x) => x.id === id);
  $('desk').classList.toggle('open', !!r);
  drawList();
  if (!r) {
    open = '';
    one.replaceChildren(el('p', { className: 'none' }, 'اختر طلبًا لعرض تفاصيله.'));
    return;
  }
  const title = el('h2', { tabIndex: -1 }, r.name);
  const back = el('button', { type: 'button', className: 'link back' }, 'رجوع إلى الطلبات');
  back.onclick = () => show('');
  const state = el(
    'div',
    { className: 'states', role: 'group', 'aria-label': 'حالة الطلب' },
    ...(Object.keys(statuses) as Status[]).map((s) => {
      const b = el('button', { type: 'button', 'aria-pressed': r.status === s, 'data-s': s }, statuses[s]);
      b.onclick = () => save(id, { status: s });
      return b;
    }),
  );
  const note = el('textarea', { id: 'note', maxLength: 2000, rows: 4, value: r.note ?? '' });
  const said = el('output', { 'aria-live': 'polite' });
  const keep = el('button', { type: 'button', className: 'main' }, 'احفظ الملاحظة');
  keep.onclick = async () => {
    said.textContent = (await save(id, { note: note.value.trim() })) ? 'تم الحفظ.' : '';
  };
  note.oninput = () => {
    said.textContent = '';
  };
  const remove = el('button', { type: 'button', className: 'link red' }, 'حذف الطلب');
  remove.onclick = () => {
    const sure = $<HTMLDialogElement>('sure');
    sure.returnValue = '';
    sure.onclose = async () => {
      if (sure.returnValue !== 'yes') return;
      try {
        fail();
        await deleteDoc(doc(db, 'requests', id));
      } catch {
        fail('لم يُحذف الطلب. تأكد من الاتصال وأعد المحاولة.');
      }
    };
    sure.showModal();
  };
  const row = (k: string, x: string) => [el('dt', {}, k), el('dd', {}, x)];
  one.replaceChildren(
    back,
    title,
    el('time', {}, date(r, true)),
    el(
      'div',
      { className: 'act' },
      el('a', { className: 'main', href: `https://wa.me/${international(r.phone)}`, target: '_blank', rel: 'noopener' }, 'واتساب'),
      el(
        'a',
        {
          href: `tel:${r.phone.startsWith('+') ? '' : '+'}${international(r.phone)}`.replace('tel:+0', 'tel:0').replace('tel:2', 'tel:+2'),
        },
        'اتصال',
      ),
      el('bdi', { dir: 'ltr' }, r.phone),
    ),
    state,
    el('dl', {}, ...row('الاحتياج', r.need), ...row('القطاع', r.sector), ...row('التفاصيل', r.problem || 'لم يكتبها العميل')),
    el('label', { htmlFor: 'note' }, 'ملاحظات داخلية'),
    note,
    el('div', { className: 'act' }, keep, said),
    remove,
  );
  if (focus) title.focus();
}

async function save(id: string, change: Partial<Pick<Request, 'status' | 'note'>>) {
  try {
    fail();
    await updateDoc(doc(db, 'requests', id), change);
    return true;
  } catch {
    fail('لم يُحفظ التعديل. تأكد من الاتصال وأعد المحاولة.');
    return false;
  }
}

function listen() {
  stop?.();
  stop = onSnapshot(
    query(collection(db, 'requests'), orderBy('createdAt', 'desc'), limit(size)),
    (snap) => {
      fail();
      all = snap.docs.map((d) => ({ id: d.id, ...d.data() }) as Request);
      const now = all.find((r) => r.id === open);
      if (!now) return show('');
      // Keep the open request as it is, so a note being written is never replaced
      one
        .querySelectorAll<HTMLElement>('.states button')
        .forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.s === now.status)));
      drawList();
    },
    (e) => fail(e.code === 'permission-denied' ? 'هذا الحساب ليس له صلاحية عرض الطلبات.' : 'تعذر تحميل الطلبات. أعد تحميل الصفحة.'),
  );
}

onAuthStateChanged(auth, (user) => {
  $('gate').hidden = !!user;
  $('desk').hidden = $('out').hidden = !user;
  if (user) return listen();
  stop?.();
  stop = undefined;
  all = [];
  show('');
  fail();
  document.title = 'لوحة التحكم | چونيكس تك';
});
const why = (text: string) => {
  $('why').textContent = text;
};
login.onsubmit = async (e) => {
  e.preventDefault();
  const f = new FormData(login);
  const go = login.querySelector<HTMLButtonElement>('.main')!;
  why('');
  go.disabled = true;
  try {
    await signInWithEmailAndPassword(auth, String(f.get('email')).trim(), String(f.get('password')));
    login.reset();
  } catch (x) {
    const code = (x as { code?: string }).code;
    why(
      code === 'auth/too-many-requests'
        ? 'محاولات كثيرة. انتظر قليلًا ثم أعد المحاولة.'
        : code === 'auth/network-request-failed'
          ? 'لا يوجد اتصال بالإنترنت.'
          : 'الإيميل أو كلمة المرور غير صحيحة.',
    );
  }
  go.disabled = false;
};
$('forgot').onclick = async () => {
  const box = login.elements.namedItem('email') as HTMLInputElement;
  if (!box.reportValidity()) return;
  try {
    await sendPasswordResetEmail(auth, box.value.trim());
    why('إذا كان الإيميل مسجلًا، ستصلك رسالة لتغيير كلمة المرور.');
  } catch {
    why('لم تُرسل الرسالة. أعد المحاولة بعد قليل.');
  }
};
$('out').onclick = () => signOut(auth);
$('more').onclick = () => {
  size += page;
  listen();
};
find.oninput = drawList;
