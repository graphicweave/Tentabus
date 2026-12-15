#!/usr/bin/env bash
# Stops the Tentabus dev containers. Data (database, mailboxes) is kept.
# Usage: dev/down.sh [--purge]
#   --purge  also delete the containers and the dev database and mailbox volumes
set -euo pipefail
NAMES=(tentabus-mailserver tentabus-mailpit tentabus-postgres tentabus-valkey tentabus-greenmail tentabus-exim)
for n in "${NAMES[@]}"; do
  docker inspect "$n" >/dev/null 2>&1 || continue
  if [ "${1:-}" = "--purge" ]; then docker rm -f "$n" >/dev/null && echo "removed $n"
  else docker stop "$n" >/dev/null && echo "stopped $n"; fi
done
if [ "${1:-}" = "--purge" ]; then
  docker network rm tentabus-devmail >/dev/null 2>&1 && echo "removed network tentabus-devmail" || true
  for v in tentabus-pgdata-dev tentabus-maildata-dev; do
    docker volume rm "$v" >/dev/null 2>&1 && echo "deleted volume $v" || true
  done
fi
