# Tentabus

Free and open-source webmail that hosting companies install on their own server and connect to
the IMAP and SMTP servers they already run. Website: https://tentabus.com

> Status: pilot release 0.9.2, for test and pilot servers. Version 1.0 is in progress.

## Quick start (Node 22, Docker)

```bash
dev/up.sh
```

One command starts everything for development and keeps it in the foreground (Ctrl+C stops
the API and web app):

- **Postfix + Dovecot** (docker-mailserver) with real TLS from a private test CA: IMAP 993,
  SMTP 587 with STARTTLS. This is the setup most hosting companies run, so development uses it.
- PostgreSQL 18 (port 55432) and Valkey (6379); migrations, the development tenant and
  sample messages are applied automatically and only once.
- API on http://localhost:3000/api/v1 and the web app on http://localhost:5173.

Sign in as `carol@dovecot.test` / `carol-pass-1` or `dave@dovecot.test` / `dave-pass-1`.
Carol's inbox has sample messages: formatting and a table, attachments with an inline image,
a hostile newsletter (tracking pixel, CSS background, deceptive link), plain text and Arabic RTL.

| Command | What it does |
|---|---|
| `dev/up.sh --services-only` | services and seed data only (run the API or tests yourself) |
| `dev/up.sh --with-greenmail` | also start GreenMail (`alice@example.com` / `alice123`) |
| `. dev/env.sh` | database, Valkey, vault key and test CA variables for manual commands and tests |
| `dev/down.sh` | stop the containers, keep data; `--purge` also deletes the dev database and mailboxes |
| `dev/mailservers/exim.sh` | swap in the Exim + Dovecot server (`erin@exim.test` / `erin-pass-1`) |
| `node backend/dist/cli.js seed:mail --force` | add the sample messages again |

GreenMail stays in `docker-compose.yml` (profile `greenmail`) for fast automated tests; it
does not use TLS and behaves differently from production servers.
The API trusts the test CA through `NODE_EXTRA_CA_CERTS`; certificate verification stays on.
The test servers never deliver to the internet: mail to outside addresses (gmail.com and so on)
is caught by Mailpit, a local web inbox at http://localhost:8025 (`dev/mailservers/postfix-main.cf`). Ports 143, 993, 587 and 465 must be free on the machine.

New developers: start with `CONTRIBUTING.md`.

Mail servers and domains are managed with the operator CLI: `node dist/cli.js help`.

## What is implemented (PRD mapping)

| PRD item | Where |
|---|---|
| AUTH-001/002/003 login + IMAP + SMTP verify | `auth/auth.controller.ts`, `mail/mail.service.ts#verifyLogin` |
| AUTH-004/005 admin-configured hosts/ports (separate IMAP/SMTP TLS) | `registry/`, `database/`, operator CLI `src/cli.ts` |
| AUTH-006 TLS/STARTTLS, no silent fallback | `mail/connections.ts` |
| AUTH-007/008 logout + idle/absolute expiry | `auth/vault.service.ts` (Valkey) |
| AUTH-011/012 throttling + generic errors | `auth/login-throttle.service.ts`, `auth.controller.ts` |
| MAIL-001..008, 010, 012 list/read/flags/delete (to Trash)/paginate | `mail/mail.service.ts` |
| Folder roles via IMAP SPECIAL-USE | `listFolders` |
| UID + UIDVALIDITY in opaque message ids | `mail/message-id.ts` |
| HTML sanitize, remote images blocked | `security/sanitize.ts` |
| Sandboxed iframe + CSP | `frontend/src/components/MessageView.tsx` |
| SSRF: DNS validation + IP pinning + private-range block | `security/ssrf.ts` |
| Password never in DB/logs/localStorage/URL; encrypted vault | `auth/vault.service.ts`, canary test |
| CSRF (SameSite=Strict + custom header) | `auth.guard.ts`, `frontend/src/api.ts` |
| Attachment download, forced download, nosniff | `mail.controller.ts` |
| Folder roles with names and icons, paged list, labelled toolbar, toasts | `frontend/src/components/Mailbox.tsx`, `frontend/src/mail/folders.ts` |
| SRCH quick search (subject, sender, recipient), filters (`from:`, `is:unread`, `before:` ...) and search across all folders, via IMAP SEARCH | `backend/src/mail/search.ts`, `mail.service.ts#listMessages` |
| COMP reply, reply all (without own address), forward | `frontend/src/mail/format.ts`, `Mailbox.tsx` |
| Light and dark themes, phone layout with drawer and back button | `frontend/src/styles.css`, `frontend/src/ui/theme.ts` |
| CONT contacts: create, edit, delete, search, several addresses; groups; vCard import and export, CSV import; suggestions while typing recipients | `backend/src/contacts/`, `frontend/src/components/Contacts.tsx`, `RecipientInput.tsx` |
| PREF display name (used in From), theme, density, time zone, language, spell checking; reset | `backend/src/preferences/`, `frontend/src/components/Settings.tsx` |
| Signatures: rich text and up to 3 images (sent as inline attachments), default per mailbox, cleaned on save | `backend/src/preferences/signature-content.ts`, `frontend/src/components/SignatureEditor.tsx` |
| COMP drafts: saved on close and every 30 s, continue, discard with confirmation, removed after send | `backend/src/mail/outgoing.ts`, `mail.service.ts#saveDraft`, `frontend/src/components/Compose.tsx` |
| Delete with confirmation and Undo; Restore from Trash (to the original folder or Inbox); confirmation dialogs | `frontend/src/ui/ConfirmProvider.tsx`, `Mailbox.tsx`, `mail/folders.ts#restoreTarget` |
| Recipient suggestions from contacts and address history (opt-out, clear) | `backend/src/contacts/recipients.service.ts`, `RecipientInput.tsx` |
| First-run guide, tooltips on hover and focus, skip link, visual-only feedback | `frontend/src/components/Guide.tsx`, `frontend/src/ui/TooltipLayer.tsx` |
| MAIL folders inside folders (create, rename, delete), Archive, Junk, Move menu and drag and drop, bulk actions, storage (IMAP QUOTA) | `backend/src/mail/folder-ops.ts`, `mail.service.ts#bulk`, `frontend/src/components/Mailbox.tsx`, `mail/folders.ts#folderRows` |
| COMP sent mail saved to Sent through IMAP (same message, Bcc kept), skipped for servers that save it themselves | `backend/src/mail/outgoing.ts#buildSendMime`, `mail/sent-copy.ts` |
| Attachments on send: size, type and content checks, executables refused | `backend/src/mail/attachments.ts` |
| Email content served from a separate address through one-time links | `backend/src/render/` |
| Setup wizard in the browser | `backend/src/setup/`, `frontend/src/setup/` |
| Admin console at `/admin`: two-step verification, mail servers, domains, audit log with CSV export | `backend/src/admin/`, `frontend/src/admin/` |
| Six interface languages (English, Arabic, Urdu, Hindi, French, Spanish), right-to-left for Arabic and Urdu | `frontend/src/i18n/` |

## Not in this version

Conversation threads, instant new-mail updates (IMAP IDLE), connection pooling, loading remote images on
request, branding from the admin console, health checks and metrics, and single sign-on from cPanel, Plesk
and DirectAdmin. All are planned.

## Installing on a server (test and pilot only)

`./deploy/install.sh webmail.yourdomain.com --letsencrypt you@yourdomain.com` builds and starts
Nginx, the API, PostgreSQL and Valkey with generated secrets. Full guide, including a free
server option and how to keep a test install private: `docs/runbooks/install.md`.

When another web server already uses ports 80 and 443 (an Opalstack app, a cPanel or Plesk
server, your own nginx), `./deploy/proxy/install.sh webmail.yourdomain.com PORT` runs Tentabus
behind it on one local port, with Docker or podman. See "Behind another web server" in the guide.

## Known gaps

1. One IMAP connection per request: slow on big mailboxes. Needs pooling.

## Licence

Tentabus is free software: you can redistribute it and/or modify it under the
terms of the GNU General Public License (**with an exception for skins and plugins**)
as published by the Free Software Foundation, either version 3 of the License, or
(at your option) any later version. See [LICENSE.md](LICENSE.md).

This program is distributed in the hope that it will be useful, but WITHOUT ANY
WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
PARTICULAR PURPOSE. See the GNU General Public License for more details.

Exception: skins and plugins that only call Tentabus's documented interfaces,
and include it by reference for that purpose, are not considered modifications of
Tentabus and may be licensed separately.
