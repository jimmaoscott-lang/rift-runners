#!/bin/bash
# Build the browser test for one Studio copy (it must have par_patch.py applied) and run it in headless Chromium.
# Usage: run_browser.sh ROOT OUTDIR 'CONFIG_JSON' WORKERS [REPEATS]   (run from a folder with a node_modules link)
# Example: run_browser.sh $PWD/fastpar out/web_fast '{"levelId":"w8-l1","difficulty":"hard","balanceScale":0,"mode":"all","seeds":[101,202,303,404]}' 4
HERE=$(cd "$(dirname "$0")" && pwd); ROOT=$1; OUT=$2; mkdir -p "$OUT"
for f in worker page; do
  sed "s#__ROOT__#$ROOT#g" "$HERE/$f.ts" > "$OUT/$f.entry.ts"
  node_modules/.bin/esbuild "$OUT/$f.entry.ts" --bundle --minify --format=iife --platform=browser --target=es2022 --outfile="$OUT/$f.js" --log-level=warning \
    --loader:.png=empty --loader:.jpg=empty --loader:.webp=empty --loader:.svg=empty --loader:.mp3=empty --loader:.ogg=empty --loader:.css=empty
done
echo '<!doctype html><meta charset="utf-8"><script src="./page.js"></script>' > "$OUT/index.html"
node "$HERE/run_browser.mjs" "$OUT" "$3" "$4" "${5:-1}"
