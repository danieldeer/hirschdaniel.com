# hirschdaniel.com

Personal website of Daniel Hirsch. Plain HTML, CSS and a little JavaScript. There is no build step: GitHub Pages serves the files as they are.

| Path | Content |
|---|---|
| `index.html` | Home page: intro, figures, videos, course, Patreon, contact |
| `imprint/index.html` | Impressum / Imprint |
| `gpg/index.html`, `gpg/hirschdaniel.asc` | Public GPG key |
| `404.html` | Page for missing paths (GitHub Pages uses it automatically) |
| `style.css`, `site.js` | Shared style and script (tmux clock, active section, copy button) |
| `fonts/` | JetBrains Mono and Inter (SIL OFL 1.1, licences included), self-hosted so no request goes to Google |
| `img/v/<video-id>.webp` | Video thumbnails, 800x450 |
| `img/og.jpg` | Preview image for shared links, 1200x630 |
| `CNAME` | Custom domain for GitHub Pages. Do not delete. |

## Preview

    python3 -m http.server 8000

Then open http://localhost:8000.

## Update

- The figures (subscribers, views, videos) and the view counts are static text in `index.html`.
- To add a video: save its thumbnail as `img/v/<video-id>.webp` (800x450) and copy one `<li>` in `index.html`.
