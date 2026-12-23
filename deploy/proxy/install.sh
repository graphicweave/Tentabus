#!/usr/bin/env bash
# Tentabus installer for servers where another web server is already in front: it handles HTTPS
# and the certificates, and forwards visitors to one local port. Examples: an Opalstack
# "Nginx Proxy Port" app, or a server whose nginx, Apache or Caddy already uses ports 80 and 443.
# Works with podman (no root needed) or Docker. For a server of its own, use deploy/install.sh.
#
# Before running it, make the web server in front:
#   - serve webmail.yourdomain.com and content.webmail.yourdomain.com over HTTPS;
#   - forward both to http://127.0.0.1:PORT, keeping the Host header and adding X-Forwarded-For.
#
# Usage, from the folder where the Tentabus release was unpacked:
#   ./deploy/proxy/install.sh webmail.yourdomain.com PORT
#
# Safe to run again: secrets and data are kept. To update, unpack a new release over the old
# files and run it again. ENGINE=docker or ENGINE=podman chooses the engine when both exist.
set -euo pipefail

usage() { sed -n '11,13p' "$0" >&2; exit 1; }
DOMAIN="${1:-}"
PORT="${2:-}"
[ -n "$DOMAIN" ] && [ -n "$PORT" ] || usage
[[ "$DOMAIN" =~ ^[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?(\.[A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?)+$ ]] \
  || { echo "Not a valid host name: $DOMAIN" >&2; exit 1; }
[[ "$PORT" =~ ^[0-9]+$ ]] && [ "$PORT" -ge 1024 ] && [ "$PORT" -le 65535 ] \
  || { echo "Not a valid port: $PORT (use a port from 1024 to 65535, for example the one your hosting gave the app)" >&2; exit 1; }
RENDER_DOMAIN="${RENDER_DOMAIN:-content.${DOMAIN}}"

HERE="$(cd "$(dirname "$0")" && pwd)"
DEPLOY="$(cd "$HERE/.." && pwd)"
cd "$DEPLOY"
step() { printf '\n== %s\n' "$*"; }
fail() { printf '\nStopped: %s\n' "$*" >&2; exit 1; }

step "Checks"
have_podman() { command -v podman >/dev/null && command -v podman-compose >/dev/null && podman info >/dev/null 2>&1; }
have_docker() { command -v docker >/dev/null && docker compose version >/dev/null 2>&1 && docker info >/dev/null 2>&1; }
ENGINE="${ENGINE:-}"
if [ -z "$ENGINE" ]; then
  if have_podman; then ENGINE=podman; elif have_docker; then ENGINE=docker; fi
fi
case "$ENGINE" in
  podman) have_podman || fail "podman or podman-compose does not work for this user. If podman mentions cgroups or systemd, run the 'loginctl enable-linger' command it shows, then run this again." ;;
  docker) have_docker || fail "Docker with Docker Compose v2 does not work for this user (try sudo, or add the user to the docker group)." ;;
  "") fail "neither podman (with podman-compose) nor Docker (with Docker Compose v2) was found. On Opalstack, podman is on AlmaLinux 9 servers: ask support to move your account." ;;
  *) fail "ENGINE must be podman or docker, not $ENGINE." ;;
esac
command -v openssl >/dev/null || fail "openssl was not found."
command -v curl >/dev/null || fail "curl was not found."
[ -f docker-compose.prod.yml ] && [ -f "$HERE/nginx-proxy.conf.template" ] \
  || fail "run this from an unpacked Tentabus release (deploy/docker-compose.prod.yml is missing)."
if [ "$ENGINE" = podman ]; then
  C=(podman-compose --env-file .env -f compose-proxy.yml)
  echo "Using podman $(podman --version | awk '{print $NF}')."
else
  C=(docker compose --env-file .env -f compose-proxy.yml)
  echo "Using Docker $(docker version --format '{{.Server.Version}}' 2>/dev/null)."
fi

step "Secrets"
if [ ! -f .env ]; then
  (
    umask 077
    cat > .env <<EOF
# Created by deploy/proxy/install.sh on $(date -u +%Y-%m-%d). Keep private and keep a copy
# somewhere safe: without the database passwords and keys, your data can't be read.
DOMAIN=${DOMAIN}
RENDER_DOMAIN=${RENDER_DOMAIN}
POSTGRES_PASSWORD=$(openssl rand -hex 24)
APP_DB_PASSWORD=$(openssl rand -hex 24)
VALKEY_PASSWORD=$(openssl rand -hex 24)
VAULT_KEYS=k1:$(openssl rand -base64 32)
MASTER_KEYS=m1:$(openssl rand -base64 32)
SETUP_TOKEN=$(openssl rand -hex 32)
SESSION_IDLE_MINUTES=30
SESSION_MAX_HOURS=12
EOF
  )
  echo "Created deploy/.env with new random secrets. Keep a copy of it somewhere safe."
else
  CURRENT=$(sed -n 's/^DOMAIN=//p' .env)
  [ "$CURRENT" = "$DOMAIN" ] || fail "deploy/.env is for $CURRENT, not $DOMAIN."
  echo "deploy/.env already exists; keeping it."
fi

step "Settings for the web server in front"
cp "$HERE/nginx-proxy.conf.template" nginx-proxy.conf.template
# The normal container file, with the web container on the given port (127.0.0.1 only), plain
# HTTP settings instead of certificates, and full image names (podman needs them).
sed -e "s#- \"80:80\"#- \"127.0.0.1:${PORT}:8080\"#" -e '/- "443:443"/d' \
    -e 's#- ./certs:/certs:ro#- ./nginx-proxy.conf.template:/etc/nginx/templates/default.conf.template:ro#' \
    -e '/- .\/acme:\/var\/www\/acme:ro/d' \
    -e 's#image: postgres:#image: docker.io/library/postgres:#' \
    -e 's#image: valkey/valkey:#image: docker.io/valkey/valkey:#' \
    docker-compose.prod.yml > compose-proxy.yml
[ "$(grep -c "127.0.0.1:${PORT}:8080\|nginx-proxy.conf.template\|image: docker.io/" compose-proxy.yml)" = 4 ] \
  || fail "could not prepare compose-proxy.yml from this release's docker-compose.prod.yml."
echo "Web container on 127.0.0.1:${PORT}; webmail ${DOMAIN}, email content ${RENDER_DOMAIN}."

step "Building (the first time takes several minutes)"
if [ "$ENGINE" = podman ]; then
  # Base images by full name, so podman never has to ask which registry to use.
  podman pull -q docker.io/library/node:24.22.1-alpine >/dev/null
  podman pull -q docker.io/library/nginx:1.30.5-alpine >/dev/null
fi
"${C[@]}" build \
  || fail "the build failed. If the output says 'killed' or 'out of memory', more memory is needed while building."

step "Database and session store"
"${C[@]}" up -d postgres valkey
for _ in $(seq 1 60); do
  "${C[@]}" exec -T postgres pg_isready -q -h 127.0.0.1 -U tentabus -d tentabus >/dev/null 2>&1 && break
  sleep 2
done
"${C[@]}" exec -T postgres pg_isready -q -h 127.0.0.1 -U tentabus -d tentabus >/dev/null 2>&1 \
  || fail "PostgreSQL did not start. See: ${C[*]} logs postgres"

step "Database tables"
"${C[@]}" run --rm migrate || fail "the database update failed. See the output above."

step "Starting Tentabus"
"${C[@]}" up -d api web
for _ in $(seq 1 45); do
  curl -fs -o /dev/null -H "Host: ${DOMAIN}" "http://127.0.0.1:${PORT}/" && break
  sleep 2
done
curl -fs -o /dev/null -H "Host: ${DOMAIN}" "http://127.0.0.1:${PORT}/" \
  || fail "Tentabus does not answer on port ${PORT}. See: ${C[*]} logs web api"
echo "Tentabus answers on port ${PORT}."

step "Start again after a server restart"
if [ "$ENGINE" = docker ]; then
  echo "Docker starts Tentabus again by itself after a restart."
else
  # podman has no service of its own that restarts containers, so a crontab job does it.
  JOB="@reboot cd ${DEPLOY} && $(command -v podman-compose) --env-file .env -f compose-proxy.yml up -d --no-build >> \$HOME/logs/tentabus-start.log 2>&1"
  if crontab -l 2>/dev/null | grep -qF "compose-proxy.yml up -d"; then
    echo "The start job is already in your crontab."
  else
    mkdir -p "$HOME/logs"
    ( crontab -l 2>/dev/null; echo "$JOB" ) | crontab - && echo "Added a start job to your crontab."
  fi
fi

# Run inside the running app container: 'podman-compose run' would restart the stack.
SETUP=$("${C[@]}" exec -T api node dist/cli.js setup:status 2>/dev/null | tail -1 || true)
VERSION=$(cat ../VERSION 2>/dev/null || echo "")
cat <<EOF

Tentabus ${VERSION} is running on 127.0.0.1:${PORT}, for https://${DOMAIN}
Email content is shown from https://${RENDER_DOMAIN}
EOF
if [ "$SETUP" = done ]; then
  echo
  echo "Setup was completed earlier. Sign in to the admin console at https://${DOMAIN}/admin"
else
  cat <<EOF

Next: open your private setup link in the browser and follow the steps. Keep it private:
whoever opens it first sets up Tentabus and becomes its administrator.

  https://${DOMAIN}/setup#token=$(sed -n 's/^SETUP_TOKEN=//p' .env)
EOF
fi
cat <<EOF

In ${DEPLOY}:
  Status : ${C[*]} ps
  Logs   : ${C[*]} logs -f api
  Stop   : ${C[*]} down
  Start  : ${C[*]} up -d
  Forgotten administrator password:
           ${C[*]} exec -T api node dist/cli.js admin:reset-password you@yourdomain.com
  Lost phone for two-step codes:
           ${C[*]} exec -T api node dist/cli.js admin:reset-2fa you@yourdomain.com
Keep a copy of deploy/.env somewhere safe, and back up the database regularly.
EOF
