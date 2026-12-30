# Homepage report

One Arabic page with seven full-screen sections (opening, services, work that goes on overnight, sectors, our work, steps, project brief) and a footer. One scroll or swipe moves exactly one section; phones held sideways scroll normally.

The project brief asks three questions, then opens WhatsApp or the visitor's mail program with the summary filled in. Once the requests database is connected (`REQUESTS.md`), it also asks for a name and phone number and saves the request instead.

Names, figures and screens inside the scenes are illustrations. The Mafatih screens are captures of mafatih.sa.

## Measured on 2026-12-30, on the built site served locally

| Lighthouse | Performance | Accessibility | Best practices | SEO | LCP | CLS | Blocking time |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Desktop, before the work section | 100 | 100 | 100 | 100 | 0.4 s | 0.007 | 0 ms |
| Mobile, with the work section | 90 | 100 | 100 | 100 | 1.6 s | 0.001 | 370 ms |

Checked in Chromium from 320 to 2560 px wide: no sideways overflow, one section per scroll, keyboard, touch, reduced motion.

## Not done

- Safari, Firefox and real phones have not been tested
- The English version
- Facebook, Instagram and TikTok addresses
- Mafatih dashboard screens, app screens and store addresses
- Connecting the requests database; tested on the local emulator only
