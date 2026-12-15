FILE = 'contribute.html'
TITLE = 'Contribute to Tentabus'
DESC = 'How to help Tentabus: report bugs, test with your mail server, contribute code and improve the documentation.'
ACTIVE = ''
BODY = page_head('Contribute', 'Help make Tentabus better',
    'Tentabus is free software built in the open. Bug reports, test results from more mail servers, code and documentation all help hosting companies and their customers.') + f'''

  <div class="band" style="padding-top: clamp(36px, 5vw, 56px)">
    <div class="wrap">
      <div class="cards2">
        <div class="card">
          <h3>Report a bug</h3>
          <p>Open an issue on <a href="{REPO}/issues">GitHub</a>. Please include:</p>
          <ul><li>your Tentabus version (the installer prints it)</li><li>the steps that show the problem</li><li>what you expected and what happened</li><li>the type of mail server, if it matters</li></ul>
          <p>Never post passwords, email content or customer data in an issue.</p>
        </div>
        <div class="card">
          <h3>Report a security problem</h3>
          <p>Do not open a public issue. Follow the <a href="{REPO}/blob/dev/SECURITY.md">security policy</a> to report privately, so the problem can be fixed before it is made public.</p>
        </div>
        <div class="card">
          <h3>Test with your mail server</h3>
          <p>Tentabus is tested with Postfix and Dovecot, Exim and Zoho Mail. If you run another server, such as cPanel, Plesk, Microsoft Exchange or Stalwart, tell us in an issue whether sign-in, reading, sending and folders work.</p>
        </div>
        <div class="card">
          <h3>Contribute code</h3>
          <p>Read the <a href="{REPO}/blob/dev/CONTRIBUTING.md">contributing guide</a>, fork the repository and open a pull request against <code>dev</code>. Every change needs tests, and security-relevant behaviour needs the test first.</p>
          <p>The backend is TypeScript with NestJS, the interface is React.</p>
        </div>
        <div class="card">
          <h3>Improve the documentation</h3>
          <p>Unclear install steps cost hosting companies time. Suggest changes to the <a href="{REPO}/blob/dev/docs/runbooks/install.md">install guide</a> in an issue or a pull request.</p>
        </div>
        <div class="card">
          <h3>Translations</h3>
          <p>Tentabus is in English today. Translations open when language support arrives; Arabic with a right-to-left layout is planned first.</p>
        </div>
      </div>
      <p class="fineprint" style="margin-top: 24px">By contributing you agree that your work is released under the same licence as Tentabus: GPL-3.0-or-later with the skins and plugins exception. See <a href="licence.html">Licence</a>.</p>
    </div>
  </div>'''
