import type { Dict } from './ar';

export const en: Dict = {
  meta: {
    title: 'Jonix Tech | Custom software engineering for business',
    description: 'Jonix Tech is a software engineering company building websites, apps, factory and business systems and dashboards, connected to run as one.',
    siteName: 'Jonix Tech',
  },
  a11y: { skip: 'Skip to content', home: 'Jonix Tech, home', nav: 'Main navigation', menu: 'Menu', close: 'Close', footer: 'Page links' },
  nav: { solutions: 'Solutions', industries: 'Industries', approach: 'Approach', start: 'Start a project' },
  lang: { label: 'العربية', aria: 'التبديل إلى العربية', short: 'ع' },
  story: {
    title: 'Engineering software that moves your business forward.',
    lead: 'Websites, apps and systems for companies and factories, working together as one.',
    primary: 'Start a project',
    secondary: 'See what is inside',
    alt: 'The Jonix core: a five-layer device under a glass cover that carries the logo, with layers for interfaces, operations, data and integration.',
    layers: [
      { title: 'What your customers and team touch.', text: 'Fast, clear interfaces on every screen.', items: ['Websites and web platforms', 'Mobile apps', 'Desktop applications'], alt: 'Interface layer: a window, a phone and a keyboard in relief on a white plate' },
      { title: 'What keeps the work moving.', text: 'From work order to delivery, each step hands over to the next.', items: ['Business systems', 'Factory systems', 'Process automation'], alt: 'Operations layer: gears and a line carrying units on a blue plate' },
      { title: 'What shows you the picture.', text: 'Your numbers in one place, as they happen.', items: ['Dashboards', 'Reports and analytics', 'Alerts'], alt: 'Data layer: columns of different heights forming a landscape of values' },
      { title: 'What connects it all.', text: 'We join your systems together and upgrade what you have instead of starting over.', items: ['System integration', 'Upgrades to existing systems', 'Custom solutions'], alt: 'Integration layer: metal rings around a glowing core, with ports along the sides' },
    ],
    end: { title: 'Every layer, one system.', text: 'We build only the layers you need, and add the rest as you grow.' },
  },
  industries: {
    title: 'It starts with how you work.',
    lead: 'Every industry needs a different mix of systems.',
    list: 'Industries',
    items: [
      { id: 'factory', name: 'Factories', need: 'A production line leaves no time to guess. Information has to arrive before the stoppage.', modules: ['Production and stock planning', 'Operator station screens', 'Downtime and quality metrics', 'Supervisor alerts'] },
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
    fors: ['a company', 'a factory', 'a shop', 'an education provider', 'a service business', 'a startup'],
    stages: ['it is still an idea', 'my requirements are clear', 'I have a system to upgrade'],
    note: 'Add anything we should know (optional)',
    placeholder: 'For example: we track orders in separate spreadsheets and want them in one place.',
    copy: 'Copy the brief', copied: 'Brief copied', failed: 'Could not copy, use download', download: 'Download as a file', send: 'Send by email',
    pending: 'The official contact channel will be added before launch. Keep your brief for now.',
    briefTitle: 'Project brief | Jonix Tech', file: 'jonix-brief-en.txt',
  },
  footer: { line: 'Custom software for business.', rights: 'All rights reserved', top: 'Back to top' },
};
