#!/bin/bash
# Laser skip rule on and off in the Lab, same battle (Claude, S-169). Run from the scratch Studio root with S-169 in.
# Prints the laser's damage with the rule (this copy) and with the two skip lines removed (a temporary copy).
set -e
T=$(mktemp -d)
cp -r src "$T/src"; cp package.json tsconfig.json "$T/"; ln -s "$PWD/node_modules" "$T/node_modules"; mkdir "$T/tools"
cp "$1" "$T/tools/t.ts"
grep -c "isLaser && laserCannotHurt" "$T/src/balance/sim.ts"
sed -i '/!(isLaser \&\& laserCannotHurt(cr.cfg)) \&\&/d' "$T/src/balance/sim.ts"
echo "with the rule:"; mkdir -p tools; cp "$1" tools/t.ts; NOSKIP_SIM=1 node_modules/.bin/tsx tools/t.ts 2>&1 | grep "laser damage"; rm -rf tools
echo "rule removed:"; (cd "$T" && NOSKIP_SIM=1 node_modules/.bin/tsx tools/t.ts 2>&1 | grep "laser damage")
rm -rf "$T"
