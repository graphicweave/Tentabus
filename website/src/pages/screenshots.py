FILE = 'screenshots.html'
TITLE = 'Tentabus Screenshots'
DESC = 'Screenshots of Tentabus webmail on desktop and phone, in light and dark mode, and of the admin console.'
ACTIVE = 'screenshots.html'

def shot(img, title, text, cls=''):
    return f'''        <figure class="shot{(' ' + cls) if cls else ''}">
          <a href="img/{img}.webp" title="Open full size"><img src="img/{img}.webp" alt="{title}: {text}" loading="lazy"></a>
          <figcaption><b>{title}.</b> {text}</figcaption>
        </figure>'''

BODY = page_head('Screenshots', 'See Tentabus in use',
    'These are screenshots of the current build, taken in a browser on a desktop and on a phone. Nothing is mocked up: what you see is what your customers get.') + f'''

  <div class="band" style="padding-top: clamp(36px, 5vw, 56px)">
    <div class="wrap gallery">
      <section id="mail" aria-labelledby="h-mail">
        <h2 id="h-mail">Mail</h2>
        <p>A three-pane layout: folders on the left, the message list in the middle and the open message on the right.</p>
        <div class="shot-grid one">
{shot('desk-read', 'Reading a message', 'Formatted email is cleaned on the server and shown in a locked frame from a separate address.')}
        </div>
        <div class="shot-grid">
{shot('desk-compose', 'Replying', 'Rich-text editor with formatting, images, tables and attachments. Drafts save automatically.')}
{shot('desk-search', 'Search with filters', 'Here <code>is:starred</code> finds starred messages. Search one folder or all of them.')}
        </div>
      </section>

      <section id="phone" aria-labelledby="h-phone">
        <h2 id="h-phone">On a phone</h2>
        <p>The same mailbox in a phone layout, with a folder drawer, a back button and the main actions at the bottom. Nothing to install.</p>
        <div class="shot-grid phones">
{shot('phone-list', 'Inbox', 'Starred and unread messages at a glance.', 'phone')}
{shot('phone-read', 'Message', 'Reply, archive, junk, delete and move from the top bar.', 'phone')}
{shot('phone-dark', 'Dark mode', 'Follows the phone setting or the user&#8217;s choice.', 'phone')}
        </div>
      </section>

      <section id="more" aria-labelledby="h-more">
        <h2 id="h-more">Contacts, settings and dark mode</h2>
        <div class="shot-grid">
{shot('desk-contacts', 'Contacts', 'Address book with groups. Import from vCard or CSV, export to vCard, write to a whole group.')}
{shot('desk-settings', 'Settings', 'Display name, time zone, address suggestions, appearance and signatures.')}
{shot('desk-dark', 'Dark mode', 'Every screen has a dark theme. Email content keeps the sender&#8217;s own colours so it stays readable.')}
{shot('login', 'Sign-in', 'Customers sign in with their normal email address and password.')}
        </div>
      </section>

      <section id="admin" aria-labelledby="h-admin">
        <h2 id="h-admin">Admin console</h2>
        <p>A separate sign-in for the hosting company at <code>/admin</code>. Two-step verification is required for every administrator.</p>
        <div class="shot-grid">
{shot('admin-enroll', 'Two-step verification', 'Every administrator sets up an authenticator app at the first sign-in and receives backup codes.')}
{shot('admin-domains', 'Domains', 'Each customer domain is mapped to one of your mail servers.')}
{shot('admin-servers', 'Mail servers', 'IMAP and SMTP servers with separate security settings and a connection test.')}
{shot('admin-audit', 'Audit log', 'Every sign-in and change, filterable and exportable as CSV. No passwords or email content.')}
        </div>
      </section>

      <p class="fineprint">The screenshots use sample mailboxes and example domains (<code>.example</code>), not real customer data.</p>
    </div>
  </div>'''
