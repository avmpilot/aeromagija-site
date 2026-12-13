# aeromagija.com

Static site for Aeromagija™ (Lithuania). EN at `/`, LT at `/lt/`.

- Source copy: `src/strings.py` (EN + LT). Template: `src/page.html.j2`. Build: `python3 src/build.py` (needs `jinja2`) → writes `docs/index.html`, `docs/lt/index.html`.
- Styles and the wind-tunnel canvas: `docs/assets/site.css`, `docs/assets/tunnel.js`.
- Hosting: GitHub Pages from `main` / `docs`, custom domain in `docs/CNAME`.
- V2 (13.12.2026): premium scroll layout. Styles and scripts: `docs/assets/v2/v2.css`, `docs/assets/v2/v2.js`; media in `docs/assets/v2/`. The old `site.css`, `tunnel.js`, `film.js` are kept only for `404.html`.
