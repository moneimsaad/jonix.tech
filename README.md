# Jonix Tech website

Phase 01: the homepage, in Arabic (`/`, default, RTL) and English (`/en/`, LTR).
Static site built with Astro. No UI framework, no third-party requests at runtime.

```bash
npm install
npm run dev       # development, http://localhost:4321
npm run build     # static output in dist/
npm run preview   # serve dist/ on http://localhost:4321
npm run check     # type check
npm run qa        # layout, accessibility and interaction checks (needs preview running and Playwright installed)
npm run capture   # share images and screenshots (same needs)
```

| Where | What |
| --- | --- |
| `src/styles/tokens.css` | All colours, type, spacing, shape and motion values |
| `src/i18n/ar.ts`, `en.ts` | All copy and metadata. `en` is typed against `ar`, so a missing string fails the check |
| `src/lib/site.ts` | Contact email. While `null`, the page offers copy and download only |
| `src/components/sections` | One file per homepage section |
| `src/scripts/story.ts` | Plays the scene: scrolling moves the camera, a short clip runs at each stop, and only nearby frames load |
| `public/core` | The rendered scene (AVIF): `tall` for upright phones and tablets, `wide` for everything else, `still` for finished pictures |
| `scripts/render` | The screen interfaces (`ui.html`, `ui.cjs`), the Blender scene (`screens.py`) and the encoder (`encode.py`) that produce `public/core` and `src/data/frames.json` |
| `src/scripts` | Browser behaviour, one module per feature |
| `docs/` | Delivery report, screenshots, test output |

## Publishing

`.github/workflows/pages.yml` builds and deploys to GitHub Pages on every push to `main`. Enable it once under
Settings > Pages > Source: GitHub Actions. Paths and metadata follow whatever address Pages reports, including a custom domain.

The identity (logo, colours, type) is a proposal and is not approved yet. See `docs/REPORT.md`.
