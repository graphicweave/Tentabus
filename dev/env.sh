# Development environment for Tentabus. Source it:  . dev/env.sh
# Dev-only values: production uses generated secrets (deploy/install.sh), never these.
DEV_DIR="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)"

export NODE_ENV=development
export DATABASE_OWNER_URL="postgres://tentabus:${TENTABUS_DB_PASSWORD:-tentabus-dev-owner}@127.0.0.1:${TENTABUS_PG_PORT:-55432}/tentabus"
export DATABASE_URL="postgres://tentabus_app:${TENTABUS_APP_DB_PASSWORD:-tentabus-dev-app}@127.0.0.1:${TENTABUS_PG_PORT:-55432}/tentabus"
export VALKEY_URL="redis://:${TENTABUS_VALKEY_PASSWORD:-tentabus-dev-valkey}@127.0.0.1:${TENTABUS_VALKEY_PORT:-6379}"

# Vault key: generated once per machine and kept (git-ignored), so sessions survive restarts.
if [ ! -s "$DEV_DIR/.vault-key" ]; then
  (umask 077 && openssl rand -base64 32 > "$DEV_DIR/.vault-key")
fi
export TENTABUS_VAULT_KEYS="dev1:$(cat "$DEV_DIR/.vault-key")"
# Envelope key for stored secrets (admin two-step keys), kept per machine like the vault key.
if [ ! -s "$DEV_DIR/.master-key" ]; then
  (umask 077 && openssl rand -base64 32 > "$DEV_DIR/.master-key")
fi
export TENTABUS_MASTER_KEYS="devm1:$(cat "$DEV_DIR/.master-key")"

# Trust the private test CA of the local mail servers; certificate checks stay on.
export NODE_EXTRA_CA_CERTS="$DEV_DIR/mailservers/certs/ca.pem"

# Integration tests use the same services.
export TENTABUS_TEST_PG_OWNER_URL="$DATABASE_OWNER_URL"
export TENTABUS_TEST_VALKEY_URL="$VALKEY_URL"
