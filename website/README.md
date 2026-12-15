# Tentabus website

The public website at https://tentabus.com: plain HTML and CSS, no framework. It runs on the Tentabus
server through the site add-on (`deploy/site/`, with `SITE_ROOT=../website/public` in the server's
`deploy/.env`), so every deploy of `dev` also updates the website. It is not part of release packages.
Moved here from the separate repository mint-mail-website on 2026-12-15.

## Pages

| File | Content |
| --- | --- |
| `index.html` | Home: features, download, install, security, admin console, roadmap, FAQ, support |
| `about.html` | Full feature lists, server requirements, licence, components |
| `screenshots.html` | Screenshots on desktop and phone, light and dark, admin console |
| `download.html` | Release files, install and update commands |
| `contribute.html` | Bug reports, testing, code, documentation |
| `licence.html` | GPL-3.0-or-later and the skins and plugins exception in plain words |
| `404.html` | Page not found |

## Editing

The HTML files in `public/` are **generated**. Edit the sources, then build:

- `src/pages/*.py`: the body of each page
- `src/build.py`: the shared header, footer and page template, the GitHub address and the release version
- `public/site.css`: all styles (colour tokens at the top)
- `public/img/`: screenshots (WebP) and the logo files (`img/brand/`)

```bash
python3 website/src/build.py                      # writes all pages into website/public
python3 -m http.server 8000 -d website/public     # preview at http://localhost:8000
```

Commit the sources and the generated pages together, through a pull request into `dev` like any other change.

## New release

1. Push a `vX.Y.Z` tag on `dev` (the release workflow builds the package and checksum).
2. Set `VERSION` in `src/build.py`, run the build, check the Download links, and merge into `dev`.

## Rules for content

- Only claim what the current release does. Planned work goes in the roadmap and "Not in this version".
- Screenshots come from the real app with sample mailboxes and `.example` domains, never customer data.
