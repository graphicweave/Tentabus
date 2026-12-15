FILE = 'licence.html'
TITLE = 'Tentabus Licence'
DESC = 'Tentabus is free software under GPL-3.0-or-later with an exception for skins and plugins. What that means in plain words.'
ACTIVE = ''
BODY = page_head('Licence', 'Tentabus licence',
    'Tentabus is free software under the GNU General Public License, version 3 or any later version, with an exception for skins and plugins.') + f'''

  <div class="band" style="padding-top: clamp(36px, 5vw, 56px)">
    <div class="wrap">
      <div class="prose">
        <h2>In plain words</h2>
        <ul>
          <li><b>Use it for free:</b> install Tentabus on as many servers as you like and offer it to all your customers. There are no licence fees.</li>
          <li><b>Change it:</b> you may modify the code for your own needs.</li>
          <li><b>Share changes under the same licence:</b> if you distribute Tentabus or a modified version to others, you must offer the source code under GPL-3.0-or-later and keep the copyright and licence notices.</li>
          <li><b>Keep your own skins and plugins:</b> thanks to the exception below, skins and plugins that only use Tentabus's documented interfaces may be licensed as you choose.</li>
          <li><b>No warranty:</b> Tentabus is provided as is, without warranty of any kind.</li>
        </ul>

        <h2>The skins and plugins exception</h2>
        <div class="licence">
          <p>Skins and plugins that only call Tentabus's documented interfaces, and include it by reference for that purpose, are not considered modifications of Tentabus and may be licensed separately.</p>
        </div>
        <p>This is the same approach Roundcube Webmail takes, so hosting companies can keep their own branding and panel integrations private.</p>

        <h2>Full text</h2>
        <ul>
          <li><a href="{REPO}/blob/dev/LICENSE.md">GNU General Public License, version 3</a> (LICENSE.md)</li>
          <li><a href="{REPO}/blob/dev/README.md#licence">Licence notice and exception</a> (README)</li>
          <li><a href="https://www.gnu.org/licenses/quick-guide-gplv3.html">A quick guide to GPLv3</a> (Free Software Foundation)</li>
        </ul>

        <h2>Third-party components</h2>
        <p>Tentabus uses open-source libraries such as NestJS, React, Tiptap, ImapFlow, Nodemailer, mailparser and DOMPurify. Each keeps its own licence; the licences are listed in the packages included with the source.</p>

        <p class="fineprint">This summary helps you understand the licence; it is not legal advice. The licence text is what applies.</p>
      </div>
    </div>
  </div>'''
