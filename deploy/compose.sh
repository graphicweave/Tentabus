#!/usr/bin/env bash
# docker compose with the right files for this install. Use it for every manual command:
#   ./deploy/compose.sh ps | logs -f api | down | ...
# Add-ons, switched on by flags in deploy/.env:
#   TENTABUS_GATE=1     password gate (testing/gate.sh enable)
#   TENTABUS_TESTING=1  test mail server + Mailpit, always with the gate (testing/enable.sh)
#   TENTABUS_SITE=1     public website from deploy/site/www at SITE_DOMAIN (site/docker-compose.site.yml)
set -euo pipefail
cd "$(dirname "$0")"
[ -f .env ] || { echo "deploy/.env not found: run deploy/install.sh first." >&2; exit 1; }
FILES=(-f docker-compose.prod.yml)
if grep -qxE 'TENTABUS_(GATE|TESTING)=1' .env; then FILES+=(-f testing/docker-compose.gate.yml); fi
if grep -qx 'TENTABUS_TESTING=1' .env; then FILES+=(-f testing/docker-compose.testing.yml); fi
if grep -qx 'TENTABUS_SITE=1' .env; then FILES+=(-f site/docker-compose.site.yml); fi
exec docker compose "${FILES[@]}" --env-file .env "$@"
