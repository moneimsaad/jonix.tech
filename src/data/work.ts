// «أعمالنا». Screens are real captures of the product.
// To add a dashboard: put its images in public/img and add a line to views (phone may be left out).
export const mafatih = {
  site: 'https://mafatih.sa/',
  does: ['العقارات والوحدات', 'المستأجرون والعقود', 'متابعة دفعات الإيجار', 'طلبات الصيانة'],
  views: [
    { name: 'الرئيسية', desk: 'mafatih-d0.webp', phone: 'mafatih-m0.webp' },
    { name: 'المزايا', desk: 'mafatih-d1.webp', phone: 'mafatih-m1.webp' },
    { name: 'كيف يعمل', desk: 'mafatih-d2.webp', phone: 'mafatih-m2.webp' },
  ] as { name: string; desk: string; phone?: string }[],
  // Put the store page address in url and the button becomes a link
  stores: [
    { icon: 'googleplay', name: 'Google Play', url: '' },
    { icon: 'appstore', name: 'App Store', url: '' },
  ] as { icon: 'googleplay' | 'appstore'; name: string; url: string }[],
};
