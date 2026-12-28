#!/bin/sh
# Runs the site on the server: Caddy, plus the blog's own timer. /releases (made by tools/blog-publish.mjs --releases when
# the image is built) has one folder per later post, named <unix time>-<slug>, with the files that change when it goes
# live. Every 20 seconds, each folder whose time has come is copied into the site. Nothing outside the server is needed.
SITE=${SITE:-/srv}
RELEASES=${RELEASES:-/releases}

publish_due() {
  now=$(date +%s)
  for dir in "$RELEASES"/[0-9]*-*; do
    [ -d "$dir" ] || continue
    name=${dir##*/}
    [ "${name%%-*}" -le "$now" ] || break   # sorted by time: the rest is later
    # The post's own files first, then the pages that link to it. Each lands whole: copied beside, then moved over.
    slug=${name#*-}
    ok=1
    for f in $(cd "$dir" && find . -type f -path "*/$slug/*"; cd "$dir" && find . -type f ! -path "*/$slug/*"); do
      mkdir -p "$SITE/${f%/*}" && cp "$dir/$f" "$SITE/$f.new" && mv "$SITE/$f.new" "$SITE/$f" || ok=0
    done
    [ "$ok" = 1 ] || { echo "blog: $slug couldn't be copied, trying again"; return; }
    rm -rf "$dir"
    # The last post put up and how many wait, shown at /version.json.
    sed "s/,\"blog\".*/}/; s/}\$/,\"blog\":\"$slug\",\"waiting\":$(ls "$RELEASES" | wc -l)}/" "$SITE/version.json" > "$SITE/version.json.new" \
      && mv "$SITE/version.json.new" "$SITE/version.json"
    echo "blog: $slug is live"
  done
}

[ "$1" = once ] && { publish_due; exit; }
publish_due   # posts that came due while the server was off
(while sleep 20; do publish_due; done) &
exec caddy run --config /etc/caddy/Caddyfile --adapter caddyfile
