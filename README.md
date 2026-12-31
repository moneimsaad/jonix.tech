# Jonix Tech website

The homepage of Jonix Tech (چونيكس تك), a static Astro site in Arabic.

- `npm ci`, then `npm run dev` to work on it
- `npm run check` and `npm run build` before pushing
- `npm run preview`, then `npm run qa` for the browser checks (needs Playwright with Chromium)

Every push to `main` builds the site and deploys it to GitHub Pages.

## Where things are

| What | Where |
| --- | --- |
| Phone, WhatsApp, email, Facebook, Instagram, TikTok | `src/config.ts` |
| Our work: Mafatih screens and store links | `src/data/work.ts` |
| Project requests and the dashboard at `/admin/` | `docs/REQUESTS.md` |
| Page sections, in order | `src/components/`, put together in `src/pages/index.astro` |
| Styles and behaviour | `src/styles/home.css`, `src/scripts/home.js` |
| Rendered scenes | `public/img/` |
| Services on phones | `src/components/ServicesPhone.astro` (the five app screens); the phone is rendered by `scripts/scenes/services-phone.py` |
| Screens in the steps section | drawn by `scripts/scenes/steps-art.cjs`, desk rendered by `steps.py`, joined by `steps-post.py`; the code font in the pictures is JetBrains Mono (OFL) |
| Blender scripts of the scenes | `scripts/scenes/`, kept as a record; the textures they load are not in the repository |

A social icon says «قريبًا» until its page address is added in `src/config.ts`; then it becomes a link.

`/en/` leads to the Arabic page until the English version is ready.

Fonts: Alexandria and IBM Plex Sans Arabic, both under the SIL Open Font License (`docs/`). Social and store icons: Simple Icons (CC0). The phone and envelope on the rendered tiles, and the three symbols on the hero lamp: Bootstrap Icons (MIT).
