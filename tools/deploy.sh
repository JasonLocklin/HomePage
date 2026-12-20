#!/bin/sh
# Copies the built site (space/_site/) to the web server. Run it by hand, or nightly from cron on the machine that builds:
#   0 3 * * * /opt/silverbullet/spaces/homepage/tools/deploy.sh
# Settings in .env at the top of the checkout (never committed; see .env.example). The server is OpenBSD: its base
# openrsync receives the copy, and its authorized_keys pins the key to that one command (README, Publishing).
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
. "$root/.env"
site="$root/space/_site"
# A build empties _site/ first: copying a half-built site with --delete would empty the live one.
[ -f "$site/index.html" ] && [ -f "$site/feed.xml" ] || { echo "deploy: no complete build in $site" >&2; exit 1; }
rsync -a --delete --rsync-path=openrsync \
  -e "ssh -i '$DEPLOY_KEY' -o IdentitiesOnly=yes -o BatchMode=yes -o StrictHostKeyChecking=yes" \
  "$site/" "$DEPLOY_HOST:$DEPLOY_PATH"
