#!/usr/bin/env bash
# Start local PHP server with router (clean URLs). Run from anywhere:
#   ./dev-server.sh        → port 8080
#   ./dev-server.sh 8081   → port 8081
set -euo pipefail
ROOT="$(cd "$(dirname "$0")" && pwd)"
SITE="$ROOT/@sintmaartenmagazine.com : Copy"
PORT="${1:-8080}"
if [[ ! -f "$SITE/router.php" ]]; then
  echo "Cannot find: $SITE/router.php" >&2
  exit 1
fi
cd "$SITE"
exec php -S "127.0.0.1:$PORT" router.php
