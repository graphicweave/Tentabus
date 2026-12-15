"""Builds the Tentabus website: every page in website/src/pages/ gets the shared header and footer
and is written as a complete HTML file into website/public/, which the server serves at tentabus.com.

Run from anywhere: python3 website/src/build.py
"""
import os, re, html

SRC = os.path.dirname(os.path.abspath(__file__))
HERE = os.path.join(os.path.dirname(SRC), 'public')  # built pages go to website/public
REPO = 'https://github.com/graphicweave/Tentabus'
VERSION = '0.9.1'  # the release the Download buttons and commands point to

NAV = [('about.html', 'About'), ('screenshots.html', 'Screenshots'), ('index.html#features', 'Features'),
       ('download.html', 'Download'), ('index.html#security', 'Security'), ('index.html#faq', 'FAQ')]

GH_ICON = '<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="currentColor"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"/></svg>'
LOGO = '<img src="img/brand/tentabus-logo.png" width="150" height="33" alt="Tentabus">'


def header(active):
    links = []
    for href, label in NAV:
        here = href == active
        links.append(f'      <a href="{href}"{" aria-current=\"page\"" if here else ""}>{label}</a>')
    return ('<header class="site-head">\n  <div class="wrap">\n'
            f'    <a class="brand" href="index.html" aria-label="Tentabus home">\n      {LOGO}\n    </a>\n'
            '    <nav class="nav" aria-label="Main">\n' + '\n'.join(links) + '\n    </nav>\n'
            f'    <a class="btn btn-ghost btn-sm" href="{REPO}">\n      {GH_ICON}\n      GitHub\n    </a>\n  </div>\n</header>')


FOOTER = f'''<footer>
  <div class="wrap">
    <span>Tentabus · free and open-source webmail · GPL-3.0-or-later</span>
    <nav aria-label="Footer">
      <a href="about.html">About</a>
      <a href="screenshots.html">Screenshots</a>
      <a href="download.html">Download</a>
      <a href="contribute.html">Contribute</a>
      <a href="licence.html">Licence</a>
      <a href="{REPO}/blob/dev/docs/runbooks/install.md">Install guide</a>
      <a href="{REPO}/blob/dev/SECURITY.md">Security policy</a>
      <a href="{REPO}">Source code</a>
    </nav>
  </div>
</footer>'''


def page(title, desc, active, body):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="claude:viewport-fit-sides" content="cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" type="image/png" href="img/brand/favicon-64.png">
<link rel="apple-touch-icon" href="img/brand/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="site.css">
<style>:root {{ padding-top: env(safe-area-inset-top, 0px); padding-bottom: env(safe-area-inset-bottom, 0px); }} body {{ margin: 0; }} img {{ max-width: 100%; }} [hidden] {{ display: none !important; }}</style>
</head>
<body>
{header(active)}

<main id="top">
{body}
</main>

{FOOTER}
</body>
</html>
'''


def page_head(eyebrow, h1, lead):
    return f'''  <section class="page-head">
    <div class="wrap">
      <span class="eyebrow">{eyebrow}</span>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div>
  </section>'''


PAGES = {}
for name in sorted(os.listdir(os.path.join(SRC, 'pages'))):
    if name.endswith('.py'):
        ns = {'REPO': REPO, 'VERSION': VERSION, 'page_head': page_head}
        exec(open(os.path.join(SRC, 'pages', name)).read(), ns)
        PAGES[ns['FILE']] = (ns['TITLE'], ns['DESC'], ns['ACTIVE'], ns['BODY'] + ns.get('SCRIPT', ''))

for file, (title, desc, active, body) in PAGES.items():
    body = body.replace('%%VERSION%%', VERSION)
    open(os.path.join(HERE, file), 'w').write(page(title, desc, active, body))
    print('wrote', file)

