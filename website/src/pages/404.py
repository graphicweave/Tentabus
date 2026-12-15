FILE = '404.html'
TITLE = 'Page not found'
DESC = 'This page does not exist on the Tentabus website.'
ACTIVE = ''
BODY = page_head('Error 404', 'Page not found',
    'The page you asked for does not exist or has moved.') + '''
  <div class="band" style="padding-top: 32px">
    <div class="wrap cta-row">
      <a class="btn btn-primary" href="index.html">Go to the home page</a>
      <a class="btn btn-ghost" href="download.html">Download Tentabus</a>
    </div>
  </div>'''
