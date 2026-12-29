import type { Dict } from './ar';

export const en: Dict = {
  meta: {
    title: 'Jonix Tech | Custom software engineering for business',
    description: 'Jonix Tech is a software engineering company building websites, apps, business systems and dashboards, connected to run as one.',
    siteName: 'Jonix Tech',
  },
  a11y: { skip: 'Skip to content', home: 'Jonix Tech, home', nav: 'Main navigation', menu: 'Menu', close: 'Close', footer: 'Page links' },
  nav: { solutions: 'Solutions', industries: 'Industries', approach: 'Approach', start: 'Start a project' },
  lang: { label: 'العربية', aria: 'التبديل إلى العربية', short: 'ع' },
  story: {
    title: 'Engineering software that moves your business forward.',
    lead: 'Websites, apps and systems for running your business, working together as one.',
    primary: 'Start a project',
    secondary: 'See it work together',
    alt: 'An online store on a laptop, an app on a phone, and glass boards for orders and sales, floating around a tile with the Jonix logo.',
    layers: [
      { title: 'What your customers and team touch.', text: 'Fast, clear interfaces on every screen.', items: ['Websites and web platforms', 'Mobile apps', 'Desktop applications'], alt: 'An online store on a laptop, beside an order-tracking app on a phone and a piece of code' },
      { title: 'What keeps the work moving.', text: 'From first order to delivery, each step hands over to the next.', items: ['Business management systems', 'Sales and stock', 'Process automation'], alt: 'A glass order board where cards move from New to Packing to Done' },
      { title: 'What shows you the picture.', text: 'Your numbers in one place, as they happen.', items: ['Dashboards', 'Reports and analytics', 'Alerts'], alt: 'A glass sales dashboard with bars and a ring chart standing out from it' },
      { title: 'What\u00a0connects it all.', text: 'We join your systems together and upgrade what you have instead of starting over.', items: ['System integration', 'Upgrades to existing systems', 'Custom solutions'], alt: 'A tile with the Jonix logo, wired to reports, mail, payments and code' },
    ],
    end: { title: 'Every screen, one system.', text: 'We build only the parts you need, and add the rest as you grow.' },
  },
  industries: {
    title: 'It starts with how you work.',
    lead: 'Every industry needs a different mix of systems.',
    list: 'Industries',
    items: [
      { id: 'company', name: 'Companies', need: 'Many departments, one trusted version of every fact.', modules: ['HR and approvals', 'Employee portal', 'Management reports', 'Approvals by phone'] },
      { id: 'retail', name: 'Trade and retail', need: 'Sales in store and online draw on the same stock.', modules: ['Stock and suppliers', 'Online store', 'Point of sale', 'Sales analysis', 'Customer app'] },
      { id: 'education', name: 'Education', need: 'Students, teachers and parents each see what concerns them.', modules: ['Admissions and enrolment', 'Learning platform', 'Student and parent app', 'Progress tracking'] },
      { id: 'services', name: 'Services', need: 'From booking to invoice without typing anything twice.', modules: ['Contracts and invoicing', 'Online booking', 'Field team tracking'] },
      { id: 'startup', name: 'Startups', need: 'A first version in front of users quickly, on foundations that can take growth.', modules: ['First product release', 'Launch app', 'Usage measurement'] },
    ],
  },
  approach: {
    title: 'From idea to working system.',
    steps: [
      { title: 'Understand', text: 'We sit with the people who will use the system and map how work runs today.' },
      { title: 'Design', text: 'We define the architecture and screens, and you try an interactive prototype before we build.' },
      { title: 'Build and test', text: 'We build in short stages and test each part before connecting it to the rest.' },
      { title: 'Launch and improve', text: 'We watch the system after launch and develop it as your business grows.' },
    ],
  },
  start: {
    title: 'Have an idea? Let’s turn it into working software.',
    lead: 'Finish the sentence and we’ll prepare a brief to start the conversation.',
    s1: 'I need', s2: 'for', sep: ',', s3: 'and ', end: '.',
    needLabel: 'Type of solution', forLabel: 'Type of business', stageLabel: 'Current stage',
    needs: ['a website or web app', 'a mobile app', 'a business system', 'a desktop application', 'a dashboard with automation', 'existing systems connected', 'something different'],
    fors: ['a company', 'a shop', 'an education provider', 'a service business', 'a startup'],
    stages: ['it is still an idea', 'my requirements are clear', 'I have a system to upgrade'],
    note: 'Add anything we should know (optional)',
    placeholder: 'For example: we track orders in separate spreadsheets and want them in one place.',
    copy: 'Copy the brief', copied: 'Brief copied', failed: 'Could not copy, use download', download: 'Download as a file', send: 'Send by email',
    pending: 'The official contact channel will be added before launch. Keep your brief for now.',
    briefTitle: 'Project brief | Jonix Tech', file: 'jonix-brief-en.txt',
  },
  footer: { line: 'Custom software for business.', rights: 'All rights reserved', top: 'Back to top' },
};
