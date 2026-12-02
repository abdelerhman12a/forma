#!/usr/bin/env bash
# usage: tools/hybrid/render.sh scene.forma out.png [WxH] ["cam=x,y,z&look=x,y,z"]
# forma (Forma-Pipe -> GLB) then headless Chrome + three.js (needs: node, google-chrome, `npm i three` in this dir)
set -e; D="$(cd "$(dirname "$0")" && pwd)"; SRC="$1"; OUT="$2"; SZ="${3:-1920x1080}"; EXTRA="${4:-}"
node "$D/../../bin/forma.mjs" eval --strict --out "$D/scene.glb" < "$SRC" | tail -1
(cd "$D" && python3 -m http.server 8766 >/dev/null 2>&1 & echo $! > /tmp/hy.pid); sleep 1
google-chrome --headless=new --no-sandbox --use-gl=swiftshader --enable-unsafe-swiftshader --virtual-time-budget=15000 \
 --window-size=${SZ/x/,} --screenshot="$OUT" "http://localhost:8766/${VIEWER:-viewer.html}?w=${SZ%x*}&h=${SZ#*x}&${EXTRA}" >/dev/null 2>&1
kill $(cat /tmp/hy.pid) 2>/dev/null || true
