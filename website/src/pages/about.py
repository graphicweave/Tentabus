FILE = 'about.html'
TITLE = 'About Tentabus'
DESC = 'What Tentabus does, its security design, server requirements, licence and the open-source components it is built on.'
ACTIVE = 'about.html'
BODY = r'''  <section class="page-head">
    <div class="wrap">
      <span class="eyebrow">About</span>
      <h1>About the Tentabus webmail project</h1>
      <p class="lead">Tentabus is a free and open-source webmail client for hosting companies. It runs on the company's own Linux server with Docker and connects to the IMAP and SMTP servers the company already operates. It does not host mailboxes, filter spam or manage DNS, and it keeps no copy of messages in its database: mail stays on the mail servers. Customers sign in with their normal email address and password, from a browser on a computer or a phone.</p>
    </div>
  </section>

  <div class="band" style="padding-top: clamp(36px, 5vw, 56px)">
    <div class="wrap about-layout">
      <nav class="toc" aria-label="On this page">
        <strong>On this page</strong>
        <a href="#main-features">Main features</a>
        <a href="#security">Security</a>
        <a href="#interface">User interface</a>
        <a href="#administration">Administration</a>
        <a href="#not-yet">Not in this version</a>
        <a href="#requirements">Server requirements</a>
        <a href="#licence">Licence</a>
        <a href="#built-with">Built with</a>
      </nav>

      <div class="about-body">
        <section id="main-features" aria-labelledby="h-main">
          <h2 id="h-main">Main features</h2>
          <ul class="checklist">
            <li><span>Sign-in with the normal email address and password</span></li>
            <li><span>Mail server chosen automatically from the email domain</span></li>
            <li><span>Folder tree with subfolders, Archive and Junk</span></li>
            <li><span>Folder roles read from the server (IMAP SPECIAL-USE)</span></li>
            <li><span>Move messages by menu or drag and drop</span></li>
            <li><span>Bulk actions on many selected messages</span></li>
            <li><span>Paged message list that loads headers only</span></li>
            <li><span>Formatted (HTML) and plain-text messages</span></li>
            <li><span>Inline images in received mail</span></li>
            <li><span>Attachment download and message download as .eml</span></li>
            <li><span>Rich-text composer with pasted and inline images</span></li>
            <li><span>File attachments by button or drag and drop</span></li>
            <li><span>Reply, reply all and forward</span></li>
            <li><span>Drafts saved on close and every 30 seconds</span></li>
            <li><span>Sent mail saved to the Sent folder</span></li>
            <li><span>Mark read or unread, star, archive</span></li>
            <li><span>Delete with Undo, and restore from Trash</span></li>
            <li><span>Quick search by subject, sender or recipient</span></li>
            <li><span>Search filters: <code>from:</code> <code>to:</code> <code>subject:</code> <code>is:</code> <code>before:</code> <code>after:</code></span></li>
            <li><span>Search across all folders, with time limits</span></li>
            <li><span>Address book with groups and write-to-group</span></li>
            <li><span>Recipient suggestions from contacts and history</span></li>
            <li><span>vCard import and export, CSV import with column mapping</span></li>
            <li><span>Rich-text signatures with up to 3 images</span></li>
            <li><span>Storage use shown for the mailbox</span></li>
            <li><span>Multiple hosting tenants on one install</span></li>
          </ul>
        </section>

        <section id="security" aria-labelledby="h-security">
          <h2 id="h-security">Security</h2>
          <p>Tentabus treats every mailbox password as a secret to protect and every incoming email as hostile. It has been penetration tested against a live install, and the findings were fixed.</p>
          <ul class="checklist">
            <li><span>Mailbox passwords never stored: held encrypted (AES-256-GCM) only while signed in</span></li>
            <li><span>Sessions end after idle time and at a fixed maximum, and at sign-out</span></li>
            <li><span>Incoming HTML cleaned on the server before display</span></li>
            <li><span>Messages shown in a sandboxed frame with no scripts and no network access</span></li>
            <li><span>Email content served from a separate address through one-time links</span></li>
            <li><span>Remote images blocked to stop tracking pixels</span></li>
            <li><span>Users cannot choose a mail server; internal network addresses refused</span></li>
            <li><span>TLS 1.2 or newer with certificate and host name checks, no silent downgrade</span></li>
            <li><span>The same message for every failed sign-in, and attempt limits</span></li>
            <li><span>Tenant data separated by PostgreSQL row-level security</span></li>
            <li><span>Secure, HttpOnly, SameSite=Strict cookies and request forgery protection</span></li>
            <li><span>Uploads checked for size, file type and content; executables refused</span></li>
            <li><span>Downloads never open or run in the browser</span></li>
            <li><span>Stored secrets encrypted with rotatable keys</span></li>
            <li><span>No passwords, message content or mail protocol traffic in logs</span></li>
            <li><span>Administrators need two-step verification; every change is audited</span></li>
          </ul>
        </section>

        <section id="interface" aria-labelledby="h-interface">
          <h2 id="h-interface">User interface</h2>
          <ul class="checklist">
            <li><span>Three-pane layout: folders, message list, reading pane</span></li>
            <li><span>Phone layout with folder drawer and back button</span></li>
            <li><span>Light and dark themes</span></li>
            <li><span>Display density setting</span></li>
            <li><span>Time zone setting for dates and times</span></li>
            <li><span>Spell checking in the composer and signature editor</span></li>
            <li><span>First-run guide and tooltips for new users</span></li>
            <li><span>Confirmation before deleting, with Undo afterwards</span></li>
            <li><span>English interface</span></li>
          </ul>
        </section>

        <section id="administration" aria-labelledby="h-admin">
          <h2 id="h-admin">Administration and hosting</h2>
          <ul class="checklist">
            <li><span>One-command installer with free Let's Encrypt certificates</span></li>
            <li><span>Browser setup page that locks itself after setup</span></li>
            <li><span>Admin console with a separate sign-in at <code>/admin</code></span></li>
            <li><span>Add, edit, delete and test mail servers</span></li>
            <li><span>Separate IMAP and SMTP security settings (TLS or STARTTLS)</span></li>
            <li><span>Option for servers that keep their own copy of sent mail</span></li>
            <li><span>Email domains mapped to mail servers</span></li>
            <li><span>Audit log with filters and CSV export</span></li>
            <li><span>Command-line tools for operators, including password and two-step resets</span></li>
            <li><span>Versioned releases with SHA-256 checksums</span></li>
          </ul>
        </section>

        <section id="not-yet" aria-labelledby="h-later">
          <h2 id="h-later">Not in this version</h2>
          <p>These are planned and listed on the <a href="index.html#roadmap">roadmap</a>. They are not part of version 0.9.</p>
          <ul class="checklist later">
            <li><span>Single sign-on from cPanel, Plesk and DirectAdmin</span></li>
            <li><span>Logo, colours and login page set from the admin console</span></li>
            <li><span>Conversation threads</span></li>
            <li><span>Instant new-mail updates (IMAP IDLE)</span></li>
            <li><span>Loading remote images on request, per message</span></li>
            <li><span>Languages other than English, right-to-left layout</span></li>
            <li><span>Health checks and metrics</span></li>
          </ul>
        </section>

        <section id="requirements" aria-labelledby="h-req">
          <h2 id="h-req">Server requirements</h2>
          <div class="spec-wrap">
            <table class="spec">
              <tbody>
                <tr><th scope="row">Operating system</th><td>Linux; Ubuntu 24.04 tested</td></tr>
                <tr><th scope="row">Software</th><td>Docker Engine with Docker Compose v2. The installer runs Nginx, the Tentabus API, PostgreSQL and Valkey as containers, so nothing else needs installing.</td></tr>
                <tr><th scope="row">Hardware</th><td>1 vCPU and 4 GB RAM to start, SSD or NVMe disk</td></tr>
                <tr><th scope="row">Network</th><td>Ports 80 and 443 reachable from the internet</td></tr>
                <tr><th scope="row">DNS</th><td>Two host names pointing at the server: one for the webmail and one for email content, for example <code>webmail.example.com</code> and <code>content.webmail.example.com</code></td></tr>
                <tr><th scope="row">IMAP server</th><td>IMAP4rev1 with TLS on port 993, or STARTTLS on port 143</td></tr>
                <tr><th scope="row">SMTP server</th><td>Submission with STARTTLS on port 587, or TLS on port 465</td></tr>
                <tr><th scope="row">Certificate</th><td>Let's Encrypt (automatic), or your own certificate covering both host names</td></tr>
              </tbody>
            </table>
          </div>
          <p>Full instructions are in the <a href="https://github.com/graphicweave/Tentabus/blob/dev/docs/runbooks/install.md">install guide</a>.</p>
        </section>

        <section id="licence" aria-labelledby="h-licence">
          <h2 id="h-licence">Licence</h2>
          <div class="licence">
            <p>Tentabus is released under the GNU General Public License, version 3 or any later version (GPL-3.0-or-later), with an exception for skins and plugins: skins and plugins that only call Tentabus's documented interfaces are not considered modifications of Tentabus and may be licensed separately.</p>
            <p>The software is provided as is, without warranty of any kind. The licence text is in <a href="https://github.com/graphicweave/Tentabus/blob/dev/LICENSE.md">LICENSE.md</a> and the exception in the <a href="https://github.com/graphicweave/Tentabus/blob/dev/README.md#licence">README</a>.</p>
          </div>
        </section>

        <section id="built-with" aria-labelledby="h-built">
          <h2 id="h-built">Built with</h2>
          <p>Tentabus is built on well-known open-source projects.</p>
          <div class="chips">
            <span>NestJS</span><span>React</span><span>Vite</span><span>Tiptap</span><span>ImapFlow</span><span>Nodemailer</span><span>mailparser</span><span>DOMPurify</span><span>PostgreSQL</span><span>Kysely</span><span>Valkey</span><span>Nginx</span><span>Docker</span>
          </div>
        </section>
      </div>
    </div>
  </div>'''
