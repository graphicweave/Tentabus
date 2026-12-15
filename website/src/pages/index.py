FILE = 'index.html'
TITLE = 'Tentabus Webmail'
DESC = 'Tentabus is free, open-source webmail that hosting companies install on their own server and connect to the mail servers they already run.'
ACTIVE = ''
BODY = r'''  <section class="hero">
    <div class="wrap hero-grid">
      <div class="hero-copy">
        <span class="status"><b>Pilot</b> Version 1.0 in progress · free and open source</span>
        <h1>Webmail your hosting customers <em>will enjoy</em> using.</h1>
        <p class="lead">Tentabus is a modern webmail client that you install on your own server. It connects to the IMAP and SMTP servers you already run, so mail stays where it is and your customers sign in with the address and password they already have.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="#download">Download Tentabus %%VERSION%%</a>
          <a class="btn btn-ghost" href="https://github.com/graphicweave/Tentabus">View the source</a>
        </div>
      </div>

      <figure class="frame">
        <div class="app-bar"><span class="dot"></span><span class="dot"></span><span class="dot"></span><span class="url"><span>https://</span>webmail.yourcompany.com</span></div>
        <img src="img/desk-read.webp" width="1800" height="1125" alt="Tentabus inbox with the message list and an open booking confirmation">
      </figure>
    </div>
  </section>

  <section class="proof" aria-label="Key facts">
    <div class="wrap">
      <div class="item"><strong>6.5 min</strong><span>bare cloud server to setup page, measured</span></div>
      <div class="item"><strong>Any IMAP/SMTP</strong><span>keeps your existing mail servers</span></div>
      <div class="item"><strong>No stored passwords</strong><span>held encrypted only while signed in</span></div>
      <div class="item"><strong>GPL-3.0</strong><span>free, no per-mailbox fees</span></div>
    </div>
  </section>

  <section class="band" id="features">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">For your customers</span>
        <h2>Everything people expect from email, on a laptop or a phone</h2>
        <p class="lead">A clean, fast interface with light and dark themes that customers can use without a manual.</p>
      </div>
      <div class="features">
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7l9 6 9-6"/><rect x="3" y="5" width="18" height="14" rx="2"/></svg>
          <h3>Inbox and folders</h3>
          <p>Inbox, Sent, Drafts, Archive, Junk, Trash and custom subfolders. Move by drag and drop, act on many messages at once, see storage use.</p>
        </div>
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M13.5 6.5l4 4"/></svg>
          <h3>Rich writing</h3>
          <p>Formatted text, pasted and inline images, attachments by drag and drop, reply, reply all and forward. Drafts save every 30 seconds.</p>
        </div>
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>
          <h3>Search that understands filters</h3>
          <p>Type <code>from:</code>, <code>is:unread</code> or <code>before:</code> to narrow results, and search across every folder at once.</p>
        </div>
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c.6-3.5 3.2-5.5 6.5-5.5s5.9 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 010 7M18 14.8c2 .7 3.2 2.5 3.5 5.2"/></svg>
          <h3>Contacts and groups</h3>
          <p>Address book with groups and suggestions while typing. Import from vCard or CSV, export to vCard, write to a whole group.</p>
        </div>
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>
          <h3>Made for phones</h3>
          <p>The same mailbox in a phone layout with a folder drawer and a back button. Nothing to install.</p>
        </div>
        <div class="feature">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M12 2.5v3M12 18.5v3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M2.5 12h3M18.5 12h3M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1"/></svg>
          <h3>Personal settings</h3>
          <p>Display name, signatures with images, light or dark theme, density, time zone and spell checking.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="screens" style="padding-top: 0">
    <div class="wrap teaser">
      <figure class="frame">
        <img src="img/desk-compose.webp" width="1800" height="1125" alt="Replying to a message in the Tentabus rich-text editor" loading="lazy">
      </figure>
      <figure class="phone-frame">
        <img src="img/phone-list.webp" width="780" height="1688" alt="Tentabus inbox on a phone" loading="lazy">
      </figure>
    </div>
    <div class="wrap" style="margin-top: 20px"><a class="btn btn-ghost" href="screenshots.html">See all screenshots</a></div>
  </section>

  <section class="band" id="download">
    <div class="wrap dl-grid">
      <div class="dl-main">
        <span class="eyebrow">Download</span>
        <h2>Tentabus %%VERSION%%</h2>
        <p class="lead">Pilot release for test and pilot servers. Each release comes as one source package with a SHA-256 checksum, and the installer builds everything on your server.</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="https://github.com/graphicweave/Tentabus/releases/download/v%%VERSION%%/tentabus-%%VERSION%%.tar.gz">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 10l5 5 5-5M4 20h16"/></svg>
            tentabus-%%VERSION%%.tar.gz
          </a>
          <a class="btn btn-ghost" href="https://github.com/graphicweave/Tentabus/releases/tag/v%%VERSION%%">Release notes and checksum</a>
        </div>
        <p class="dl-links"><a href="https://github.com/graphicweave/Tentabus/releases">All releases</a><span aria-hidden="true">·</span><a href="https://github.com/graphicweave/Tentabus">Source code on GitHub</a><span aria-hidden="true">·</span><a href="https://github.com/graphicweave/Tentabus/blob/dev/LICENSE.md">GPL-3.0-or-later</a></p>
      </div>
      <div class="req">
        <h3>Server requirements</h3>
        <dl>
          <div><dt>System</dt><dd>Linux server, Ubuntu 24.04 tested</dd></div>
          <div><dt>Software</dt><dd>Docker with Docker Compose v2</dd></div>
          <div><dt>Size</dt><dd>1 vCPU and 4 GB RAM to start, SSD disk</dd></div>
          <div><dt>Network</dt><dd>Ports 80 and 443 open to the internet</dd></div>
          <div><dt>DNS</dt><dd>Two names for the server: <code>webmail.</code> and <code>content.webmail.</code> your domain</dd></div>
          <div><dt>Mail</dt><dd>Your IMAP and SMTP servers, with TLS</dd></div>
        </dl>
      </div>
    </div>
  </section>

  <section class="band install" id="install">
    <div class="wrap install-grid">
      <div>
        <div class="section-head">
          <span class="eyebrow">Install</span>
          <h2>Install in minutes, finish in the browser</h2>
          <p class="lead">From a fresh server to the setup page took about 6.5 minutes on a real cloud server.</p>
        </div>
        <ol class="steps">
          <li><div><h3>Download and check the package</h3><p>Download the release into <code>/opt/tentabus</code> and compare its checksum, so you know the files are exactly the ones published.</p></div></li>
          <li><div><h3>Run the installer</h3><p>It creates random secrets, gets a free Let's Encrypt certificate for both names, and starts the web server, app, database and session store.</p></div></li>
          <li><div><h3>Open the private setup link</h3><p>Enter your company, the first administrator, your IMAP and SMTP server with a live connection test, and your email domains. The setup page then locks itself for good.</p></div></li>
        </ol>
      </div>
      <div class="term-stack">
        <div class="term">
          <div class="term-head"><span>Install Tentabus %%VERSION%%</span><button class="copy" type="button" data-copy="install-cmd">Copy</button></div>
<pre id="install-cmd"><span class="p">$ </span>sudo mkdir -p /opt/tentabus &amp;&amp; sudo chown "$USER" /opt/tentabus
<span class="p">$ </span>cd /opt/tentabus &amp;&amp; V=%%VERSION%%
<span class="p">$ </span>R=https://github.com/graphicweave/Tentabus/releases/download/v$V
<span class="p">$ </span>curl -fL -O $R/tentabus-$V.tar.gz -O $R/tentabus-$V.tar.gz.sha256
<span class="p">$ </span>sha256sum -c tentabus-$V.tar.gz.sha256
<span class="p">$ </span>tar xzf tentabus-$V.tar.gz --strip-components=1
<span class="p">$ </span>./deploy/install.sh webmail.yourcompany.com --letsencrypt</pre>
<pre class="term-out" aria-label="Example installer output"><span class="c">tentabus-%%VERSION%%.tar.gz: </span><span class="ok">OK</span>
<span class="c">==&gt; Secrets</span>
Created deploy/.env with new random secrets.
<span class="c">==&gt; TLS certificate</span>
Let's Encrypt certificate installed.
<span class="c">==&gt; Build and start (the first build takes a few minutes)</span>
Waiting for the API ... <span class="ok">ok</span>

Tentabus %%VERSION%% is running at https://webmail.yourcompany.com
Next: open the setup wizard in your browser:
  https://webmail.yourcompany.com/setup#token=…</pre>
        </div>
        <div class="update">
          <h3>Updating to a new version</h3>
          <p>Back up <code>deploy/.env</code> and the database. Download and check the new package in <code>/opt/tentabus</code> as above, unpack it over the old files, then run the installer again. Secrets, certificates and data are kept, and database updates run on start.</p>
          <div class="term">
            <div class="term-head"><span>Update</span><button class="copy" type="button" data-copy="update-cmd">Copy</button></div>
<pre id="update-cmd"><span class="p">$ </span>tar xzf tentabus-&lt;version&gt;.tar.gz --strip-components=1
<span class="p">$ </span>./deploy/install.sh webmail.yourcompany.com</pre>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="security">
    <div class="wrap sec-grid">
      <div>
        <div class="section-head">
          <span class="eyebrow">Security</span>
          <h2>Every incoming email is treated as hostile</h2>
          <p class="lead">An email can carry scripts, tracking pixels and fake login forms. Tentabus puts three separate walls between a message and your customer's account.</p>
        </div>
        <div class="layers">
          <div class="layer"><span class="n">L1</span><div><h3>Cleaned on the server</h3><p>Message HTML passes through a sanitizer before it reaches the browser. Scripts, forms and event handlers are removed.</p></div></div>
          <div class="layer"><span class="n">L2</span><div><h3>Shown in a locked frame</h3><p>The cleaned message renders in a sandboxed frame that cannot run scripts or load anything from the network. Remote images are blocked, so tracking pixels never report back.</p></div></div>
          <div class="layer"><span class="n">L3</span><div><h3>Served from a separate address</h3><p>The frame loads from <code>content.</code> your domain through a one-time link, so even a message that slipped past the first two walls cannot reach the webmail session.</p></div></div>
        </div>
      </div>
      <div>
        <ul class="facts">
          <li><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><div><b>Mailbox passwords are never stored</b><span>Held encrypted (AES-256-GCM) in the session store while the user is signed in, and deleted at sign-out or expiry.</span></div></li>
          <li><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><div><b>Users cannot pick a mail server</b><span>Servers come only from the administrator's list, matched by email domain. Internal addresses are refused.</span></div></li>
          <li><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><div><b>Encrypted connections only</b><span>TLS 1.2 or newer with certificate checks, to the browser and to the mail servers, with no silent downgrade.</span></div></li>
          <li><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><div><b>Customers kept apart</b><span>Each tenant's data is separated by the database itself with row-level security.</span></div></li>
          <li><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg><div><b>Safe attachments</b><span>Size, file type and content are checked on upload. Executable files are refused.</span></div></li>
        </ul>
        <p class="note">Tentabus has been penetration tested against a live install, and the findings were fixed.</p>
      </div>
    </div>
  </section>

  <section class="band deep" id="admin">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Admin console</span>
        <h2>Run it without touching the command line</h2>
        <p class="lead">A separate sign-in at <code>/admin</code> that mailbox users never see. Two-step verification is required for every administrator.</p>
      </div>
      <div class="admin-grid">
        <div class="admin-card"><h3>Domains</h3><p>Onboard a customer by adding their email domain to one of your mail servers. Remove it and their users can no longer sign in.</p></div>
        <div class="admin-card"><h3>Mail servers</h3><p>Add, edit and test IMAP and SMTP servers with separate TLS settings. Mark servers that keep their own copy of sent mail.</p></div>
        <div class="admin-card"><h3>Audit log</h3><p>See who changed what and when, filter by event or date, and export as CSV. Entries never contain passwords or email content.</p></div>
      </div>
      <figure class="frame admin-shot">
        <div class="app-bar"><span class="dot"></span><span class="dot"></span><span class="dot"></span><span class="url"><span>https://</span>webmail.yourcompany.com/admin</span></div>
        <img src="img/admin-servers.webp" width="1800" height="560" alt="Tentabus admin console showing mail servers with their IMAP and SMTP settings" loading="lazy">
      </figure>
      <div class="servers">
        <span class="label">Tested with</span>
        <span class="chip tested">Postfix + Dovecot</span>
        <span class="chip tested">Exim</span>
        <span class="chip tested">Zoho Mail</span>
        <span class="label">and any standard IMAP and SMTP server</span>
      </div>
    </div>
  </section>

  <section class="band" id="roadmap">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Roadmap</span>
        <h2>What works today and what comes next</h2>
      </div>
      <div class="road">
        <div class="road-col">
          <h3><span class="pill now">Available</span> In the current build</h3>
          <ul>
            <li>Sign-in with email address and password</li>
            <li>Mail, folders, search, contacts, signatures, drafts</li>
            <li>Separate render address for email content</li>
            <li>Setup wizard and one-command installer</li>
            <li>Admin console with two-step verification and audit log</li>
            <li>Versioned releases with SHA-256 checksums</li>
          </ul>
        </div>
        <div class="road-col">
          <h3><span class="pill next">Planned</span> Before and after 1.0</h3>
          <ul>
            <li>Single sign-on from cPanel, then Plesk and DirectAdmin</li>
            <li>Your logo, colours and login page from the admin console</li>
            <li>Conversation threads and instant new-mail updates</li>
            <li>Loading remote images on request, per message</li>
            <li>Arabic and other languages, right-to-left layout</li>
            <li>Health checks, metrics and load testing</li>
          </ul>
        </div>
      </div>
    </div>
  </section>

  <section class="band" id="faq" style="padding-top: 0">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Questions</span>
        <h2>Common questions from hosting companies</h2>
      </div>
      <div class="faq">
        <details open><summary>Does Tentabus store or host email?</summary><p>No. It reads and sends mail through your existing IMAP and SMTP servers. It does not host mailboxes, filter spam or manage DNS, and it keeps no copy of messages in its database.</p></details>
        <details><summary>What does it cost?</summary><p>Nothing. Tentabus is free and open source under GPL-3.0-or-later, with no per-mailbox or per-server fees. An exception in the licence lets you keep your own skins and plugins private.</p></details>
        <details><summary>What do I need to run it?</summary><p>A Linux server with Docker and Docker Compose, ports 80 and 443 open, and two host names: one for the webmail and one for showing email content. Shared hosting without Docker is not supported in version 1.0.</p></details>
        <details><summary>Does it work with cPanel?</summary><p>Yes, as a standard IMAP and SMTP client: customers sign in with their cPanel email address and password. Single sign-on from the cPanel dashboard is planned.</p></details>
        <details><summary>Can I put my own brand on it?</summary><p>You choose the address it runs on today. Logo, colours and login page settings in the admin console are on the roadmap, and the licence exception covers your own skins.</p></details>
        <details><summary>How do I update to a new version?</summary><p>Download and check the new release, unpack it over the old files in <code>/opt/tentabus</code> and run the installer again. Your settings, certificates and data are kept. Back up <code>deploy/.env</code> and the database first.</p></details>
        <details><summary>How do I report a security problem?</summary><p>Follow the security policy in the repository (<code>SECURITY.md</code>). Please report privately rather than in a public issue.</p></details>
      </div>
    </div>
  </section>

  <section class="band" id="support" style="padding-top: 0">
    <div class="wrap">
      <div class="section-head">
        <span class="eyebrow">Support and community</span>
        <h2>Documentation, bug reports and contributions</h2>
        <p class="lead">Tentabus is software you run yourself, not a hosted service. If you use webmail from a hosting company, contact them for help with your account.</p>
      </div>
      <div class="support">
        <a class="support-card" href="https://github.com/graphicweave/Tentabus/blob/dev/docs/runbooks/install.md"><h3>Install guide</h3><p>Full steps for installing, certificates, the setup page, updates and day-to-day commands.</p></a>
        <a class="support-card" href="https://github.com/graphicweave/Tentabus/issues"><h3>Report a bug</h3><p>Open an issue on GitHub with the steps to reproduce it and your Tentabus version.</p></a>
        <a class="support-card" href="https://github.com/graphicweave/Tentabus/blob/dev/SECURITY.md"><h3>Security policy</h3><p>Report vulnerabilities privately, never in a public issue. The policy explains how.</p></a>
        <a class="support-card" href="https://github.com/graphicweave/Tentabus/blob/dev/CONTRIBUTING.md"><h3>Contribute</h3><p>Code, translations and testing on more mail servers are welcome. Start with the contributing guide.</p></a>
      </div>
    </div>
  </section>

  <section class="band closing" style="padding-top: 0">
    <div class="wrap">
      <div class="closing-box">
        <div>
          <h2>Give your customers a better webmail this week</h2>
          <p>Install it on a test server first. It takes minutes, and your mail servers stay as they are.</p>
        </div>
        <div class="cta-row">
          <a class="btn btn-light" href="#download">Download Tentabus %%VERSION%%</a>
          <a class="btn btn-ghost btn-outline-light" href="https://github.com/graphicweave/Tentabus" style="background: transparent">Get the code</a>
        </div>
      </div>
    </div>
  </section>
'''
SCRIPT = r'''<script>
(function () {
  document.querySelectorAll('button[data-copy]').forEach(function (btn) {
    var pre = document.getElementById(btn.getAttribute('data-copy'));
    // Commands without the "$ " prompts.
    var text = Array.prototype.map.call(pre.childNodes, function (n) {
      return n.nodeType === 1 && n.classList.contains('p') ? '' : n.textContent;
    }).join('');
    function done(label) { btn.textContent = label; setTimeout(function () { btn.textContent = 'Copy'; }, 1800); }
    function selectPre() {
      var r = document.createRange(); r.selectNodeContents(pre);
      var sel = window.getSelection(); sel.removeAllRanges(); sel.addRange(r);
      done('Press Ctrl+C');
    }
    btn.addEventListener('click', function () {
      try { navigator.clipboard.writeText(text).then(function () { done('Copied'); }, selectPre); }
      catch (e) { selectPre(); }
    });
  });
})();
</script>'''
