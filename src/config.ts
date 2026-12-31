// The one place for contact details and social pages
export const phone = '01017184545';
export const email = 'info@jonix.tech';
const international = `2${phone}`;

export const phoneUrl = `tel:+${international}`;
export const whatsappUrl = `https://wa.me/${international}`;
export const emailUrl = `mailto:${email}`;

export const contacts = [
  { icon: 'tel', name: 'اتصل بنا', value: phone, url: phoneUrl },
  { icon: 'whatsapp', name: 'واتساب', value: phone, url: whatsappUrl },
  { icon: 'mail', name: 'الإيميل', value: email, url: emailUrl },
] as const;

// Put the page address in url and the icon becomes a link; until then it says «قريبًا»
export const socials: { icon: 'facebook' | 'instagram' | 'tiktok'; name: string; url: string }[] = [
  { icon: 'facebook', name: 'فيسبوك', url: '' },
  { icon: 'instagram', name: 'إنستجرام', url: '' },
  { icon: 'tiktok', name: 'تيك توك', url: '' },
];

export const sections = [
  { id: 'services', name: 'خدماتنا', hint: 'ERP وCRM ومواقع وتطبيقات' },
  { id: 'industries', name: 'القطاعات', hint: 'شركات وسياحة وصيدليات وعقارات ومراكز طبية' },
  { id: 'work', name: 'أعمالنا', hint: 'منصة مفاتيح لإدارة العقارات' },
  { id: 'approach', name: 'طريقة العمل', hint: 'من الفكرة إلى التشغيل' },
];

// Project requests: Firestore keeps them and /admin/ shows them. Setup steps: docs/REQUESTS.md
// These two values are public by design; firestore.rules is what protects the data.
// If they were empty, the form would hand the summary to WhatsApp or email instead.
export const firebase = {
  projectId: import.meta.env.PUBLIC_FIREBASE_PROJECT || 'jonixtech-744ca',
  apiKey: import.meta.env.PUBLIC_FIREBASE_KEY || 'AIzaSyCLO1QMd3GjvrYVQ6D_fYBVpPIkhdxUm2s',
};
// Only for tests on a local emulator
export const emulator: boolean = import.meta.env.PUBLIC_FIREBASE_EMULATOR === '1';
// The one account that opens /admin/; firestore.rules names the same address
export const adminEmail = 'admin@jonix.tech';
export const requestsOn = Boolean(firebase.projectId && firebase.apiKey);
