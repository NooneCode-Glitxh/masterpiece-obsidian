---
description: 'GitHub repos for static sites and web work: Astro, Eleventy, Vite, Biome, Lighthouse CI, axe-core, sharp, SVGO, Squoosh, Lucide and Tabler icons, Fontsource, three.js, with license and freshness. Read when starting a site or adding an image, icon, font or audit step.'
tags: [toolbox, web, static-sites]
updated: 2026-12-03
---
# Toolbox: web

Stars and last push from the GitHub API on 2026-12-03.

## How-to / examples

| Repo | What it gives you | License | Stars / last push | Use when |
|---|---|---|---|---|
| [withastro/astro](https://github.com/withastro/astro) | Static-first site framework, ships almost no JS | see repo (not checked) | 64458 / 2026-12-03 | A multi-page client site with some components |
| [11ty/eleventy](https://github.com/11ty/eleventy) | Simple static generator (repo now shows as 11ty/buildawesome) | MIT | 20068 / 2026-12-03 | Plain HTML and templates, no framework |
| [vitejs/vite](https://github.com/vitejs/vite) | Dev server and bundler | MIT | 84342 / 2026-12-03 | Any JS-built page or Tauri/Electron front end |
| [biomejs/biome](https://github.com/biomejs/biome) | One fast binary for lint and format | Apache-2.0 | 26326 / 2026-12-03 | Replacing ESLint + Prettier |
| [GoogleChrome/lighthouse-ci](https://github.com/GoogleChrome/lighthouse-ci) | Score budgets in CI | Apache-2.0 | 7173 / 2026-11-17 | Keeping a site inside a performance budget |
| [dequelabs/axe-core](https://github.com/dequelabs/axe-core) | Accessibility rules engine | MPL-2.0 | 7965 / 2026-12-03 | Contrast and label checks before delivery |
| [lovell/sharp](https://github.com/lovell/sharp) | Fast image resize and convert (WebP, AVIF) in Node | Apache-2.0 | 32895 / 2026-12-03 | Build step for client photos |
| [svg/svgo](https://github.com/svg/svgo) | SVG minifier | MIT | 22858 / 2026-11-08 | Logos and icons |
| [GoogleChromeLabs/squoosh](https://github.com/GoogleChromeLabs/squoosh) | In-browser image compressor | Apache-2.0 | 26259 / 2026-12-02 | One-off image checks |
| [lucide-icons/lucide](https://github.com/lucide-icons/lucide) | Clean icon set, tree-shaken | see repo (ISC plus MIT parts) | 26248 / 2026-12-03 | Consistent icons on a site or app |
| [tabler/tabler-icons](https://github.com/tabler/tabler-icons) | 5000+ outline icons | MIT | 22927 / 2026-12-01 | A wider choice than Lucide |
| [phosphor-icons/core](https://github.com/phosphor-icons/core) | Icons in six weights | MIT | 416 / 2026-01-06 | When weight variety helps identity |
| [fontsource/fontsource](https://github.com/fontsource/fontsource) | Self-host open fonts through npm | MIT | 6318 / 2026-12-03 | No Google Fonts request (faster, private) |
| [rsms/inter](https://github.com/rsms/inter) | Inter typeface | OFL-1.1 | 20150 / 2024-11-19 | Safe body font; common, so avoid if identity matters |
| [motiondivision/motion](https://github.com/motiondivision/motion) | Small animation library (formerly Framer Motion) | MIT | 36050 / 2026-12-03 | Animation with little weight |
| [mrdoob/three.js](https://github.com/mrdoob/three.js) | 3D in the browser | MIT | 120180 / 2026-12-03 | 3D hero scenes |
| [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber) | three.js in React | MIT | 34124 / 2026-10-21 | Only if the site already uses React |
| [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) | Utility CSS | MIT | 99117 / 2026-11-27 | When speed beats custom CSS |
| [cloudflare/workers-sdk](https://github.com/cloudflare/workers-sdk) | Wrangler CLI for Cloudflare Pages and Workers | Apache-2.0 | 4777 / 2026-12-03 | Free hosting and edge forms |
| [netlify/cli](https://github.com/netlify/cli) | Netlify CLI for preview deploys | MIT | 1938 / 2026-12-03 | Preview links for client pitches |

Note: `greensock/GSAP` lists no license in the API (its own free license is not open source); `animate-css/animate.css` last push 2024-07-29. Check both licenses before client delivery.

## Gotchas
- Each framework adds a build and an update burden. For a small one-time client job, plain HTML + a little CSS is usually the simplest.
- Default look of Tailwind, daisyUI or a template shows. Keep each site\'s own identity.
- Check an icon or font license before shipping a client site; keep the license file in the repo.
- Run `npm audit` and read install scripts of unfamiliar packages before running `npm install` on them.

## Related
- [[performance-and-a11y]] — budget numbers these tools check
- [[distinctive-design]] — avoiding template looks
- [[client-site-security-basics]] — site safety
- [[icon-systems]] — icon choices
- [[color-and-type]] — fonts

## Sources
- https://github.com/withastro/astro
- https://github.com/GoogleChrome/lighthouse-ci
- https://github.com/fontsource/fontsource
- GitHub API per repo, read 2026-12-03
