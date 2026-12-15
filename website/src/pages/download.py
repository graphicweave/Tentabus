FILE = 'download.html'
TITLE = 'Download Tentabus'
DESC = 'Download the Tentabus release package, check its SHA-256 checksum, and install or update it on your Linux server.'
ACTIVE = 'download.html'
R = f'{REPO}/releases/download/v{VERSION}'
BODY = page_head('Download', f'Tentabus {VERSION}',
    'Pilot release for test and pilot servers. One source package with a SHA-256 checksum; the installer builds and starts everything on your server.') + f'''

  <div class="band" style="padding-top: clamp(36px, 5vw, 56px)">
    <div class="wrap gallery">
      <section aria-labelledby="h-files">
        <h2 id="h-files">Release files</h2>
        <div class="spec-wrap">
          <table class="files">
            <thead><tr><th scope="col">File</th><th scope="col">What it is</th></tr></thead>
            <tbody>
              <tr><td><a href="{R}/tentabus-{VERSION}.tar.gz"><code>tentabus-{VERSION}.tar.gz</code></a></td><td>Complete source package with the installer</td></tr>
              <tr><td><a href="{R}/tentabus-{VERSION}.tar.gz.sha256"><code>tentabus-{VERSION}.tar.gz.sha256</code></a></td><td>SHA-256 checksum of the package</td></tr>
              <tr><td><a href="{REPO}/releases/tag/v{VERSION}">Release notes</a></td><td>Changes in this version and the checksum value</td></tr>
            </tbody>
          </table>
        </div>
        <div class="cta-row">
          <a class="btn btn-primary" href="{R}/tentabus-{VERSION}.tar.gz">Download tentabus-{VERSION}.tar.gz</a>
          <a class="btn btn-ghost" href="{REPO}/releases">All releases</a>
        </div>
      </section>

      <section aria-labelledby="h-install">
        <h2 id="h-install">Install</h2>
        <p>On a Linux server with Docker and two DNS names pointing at it (see the <a href="about.html#requirements">server requirements</a>):</p>
        <div class="term">
          <div class="term-head"><span>Install Tentabus {VERSION}</span><button class="copy" type="button" data-copy="install-cmd">Copy</button></div>
<pre id="install-cmd"><span class="p">$ </span>sudo mkdir -p /opt/tentabus &amp;&amp; sudo chown "$USER" /opt/tentabus
<span class="p">$ </span>cd /opt/tentabus &amp;&amp; V={VERSION}
<span class="p">$ </span>R={REPO}/releases/download/v$V
<span class="p">$ </span>curl -fL -O $R/tentabus-$V.tar.gz -O $R/tentabus-$V.tar.gz.sha256
<span class="p">$ </span>sha256sum -c tentabus-$V.tar.gz.sha256
<span class="p">$ </span>tar xzf tentabus-$V.tar.gz --strip-components=1
<span class="p">$ </span>./deploy/install.sh webmail.yourcompany.com --letsencrypt</pre>
        </div>
        <p><code>sha256sum -c</code> must print <code>tentabus-{VERSION}.tar.gz: OK</code>. If it does not, delete the files and download them again. The installer then prints a private link to the setup page in your browser.</p>
      </section>

      <section aria-labelledby="h-update">
        <h2 id="h-update">Update an existing install</h2>
        <ol class="prose" style="padding-left: 20px">
          <li>Back up <code>deploy/.env</code> and the database.</li>
          <li>Download and check the new package in <code>/opt/tentabus</code> as above.</li>
          <li>Unpack it over the old files and run the installer again. Secrets, certificates and data are kept, and database updates run on start.</li>
        </ol>
        <div class="term">
          <div class="term-head"><span>Update</span><button class="copy" type="button" data-copy="update-cmd">Copy</button></div>
<pre id="update-cmd"><span class="p">$ </span>tar xzf tentabus-&lt;version&gt;.tar.gz --strip-components=1
<span class="p">$ </span>./deploy/install.sh webmail.yourcompany.com</pre>
        </div>
      </section>

      <section aria-labelledby="h-other">
        <h2 id="h-other">Other ways to get Tentabus</h2>
        <div class="cards2">
          <div class="card"><h3>Development version</h3><p>For testers: <code>git clone --branch dev {REPO}.git</code>. It has the newest changes and has not been released yet.</p></div>
          <div class="card"><h3>Source code</h3><p>Browse, fork or report issues on <a href="{REPO}">GitHub</a>. Every release is built from a tagged commit that passed the automated tests.</p></div>
        </div>
      </section>
    </div>
  </div>
''' + """
<script>
(function () {
  document.querySelectorAll('button[data-copy]').forEach(function (btn) {
    var pre = document.getElementById(btn.getAttribute('data-copy'));
    var text = Array.prototype.map.call(pre.childNodes, function (n) { return n.nodeType === 1 && n.classList.contains('p') ? '' : n.textContent; }).join('');
    function done(label) { btn.textContent = label; setTimeout(function () { btn.textContent = 'Copy'; }, 1800); }
    function selectPre() { var r = document.createRange(); r.selectNodeContents(pre); var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r); done('Press Ctrl+C'); }
    btn.addEventListener('click', function () { try { navigator.clipboard.writeText(text).then(function () { done('Copied'); }, selectPre); } catch (e) { selectPre(); } });
  });
})();
</script>"""
