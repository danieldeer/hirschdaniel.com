# hirschdaniel.com

This is the personal website of Daniel Hirsch. It uses plain HTML, CSS and a little JavaScript. There is no build step. GitHub Pages serves the files as they are.

| Path | Content |
|---|---|
| `index.html` | Home page: intro and man page, principles, projects, course, contact |
| `imprint/index.html` | Impressum / Imprint |
| `privacy/index.html` | Datenschutzerklärung / privacy policy (DE + EN) |
| `gpg/index.html`, `gpg/hirschdaniel.asc` | Public GPG key |
| `404.html` | Page for missing paths (GitHub Pages uses it automatically) |
| `style.css`, `site.js` | Shared style and script (tmux clock, active section, copy button) |
| `fonts/` | JetBrains Mono and Inter (SIL OFL 1.1, licences included), self-hosted so no request goes to Google |
| `img/v/<video-id>.webp` | Project video thumbnails, 320x180 |
| `img/course-600.webp`, `img/course-1000.webp` | Course cover, two sizes for phones and laptops |
| `img/og.jpg` | Preview image for shared links, 1200x630 |
| `CNAME` | Custom domain for GitHub Pages. Do not delete. |
| `.github/workflows/update-stats.yml` | Every Monday: reads the YouTube figures and commits them if they changed |

## Preview

    python3 -m http.server 8000

Then open http://localhost:8000.

## Update

- The YouTube figures are elements with `data-stat="subscribers|views|videos"` in `index.html`. The workflow
  `update-stats.yml` updates them every Monday (to start it manually, use Actions > Update YouTube figures). If YouTube
  changes its page format, the run fails and GitHub sends an email.
- To add a project: save its video thumbnail as `img/v/<video-id>.webp` (320x180) and copy one `<li>` in the
  `built` list in `index.html`.
