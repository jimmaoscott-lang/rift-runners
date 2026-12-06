#!/bin/bash
# Bundle one of the .mts scripts against a Studio copy into plain JavaScript (no minify), so that
# node --cpu-prof reports real line numbers and timings are free of the tsx loader's overhead.
# Usage: bundle.sh ROOT SCRIPT.mts OUT.mjs   (run from a folder with a node_modules link to the Studio's)
ROOT=$1; IN=$2; OUT=$3
sed "s#\`\${ROOT}/\([^\`]*\)\`#'$ROOT/\1'#g" "$IN" > "${OUT%.mjs}.entry.mts"
node_modules/.bin/esbuild "${OUT%.mjs}.entry.mts" --bundle --format=esm --platform=node --outfile="$OUT" --log-level=warning \
  --loader:.png=empty --loader:.jpg=empty --loader:.webp=empty --loader:.svg=empty --loader:.mp3=empty --loader:.ogg=empty --loader:.css=empty
