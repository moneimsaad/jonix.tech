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
  { id: 'services', name: 'خدماتنا' },
  { id: 'industries', name: 'القطاعات' },
  { id: 'approach', name: 'طريقة العمل' },
];
