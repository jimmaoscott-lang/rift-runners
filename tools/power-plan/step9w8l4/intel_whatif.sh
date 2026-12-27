#!/bin/bash
# intel_whatif.sh: the Intel cards plan with other Intel lines for the two new creatures, on a SECOND scratch copy
# (/home/claude/lab-w8l4/scratch2; the first copy keeps the draft lines). For each try: the towers the plan asks for, then
# intel.mts on Hard 0.40 and 0.52 and Normal 0.40 (four versions each, 8 report rolls).
. ./env.sh; S2=/home/claude/lab-w8l4/scratch2
try() { rm -rf $S2; mkdir -p $S2; cp -r $ROOT/src $S2/src; ln -s /home/claude/studio/node_modules $S2/node_modules
  python3 - "$S2" "$2" "$3" <<'P'
import sys, re
f = sys.argv[1] + '/src/balance/testPlans.ts'; t = open(f).read()
t = re.sub(r"  riftleech: \[[^\]]*\],", "  riftleech: %s," % sys.argv[2], t); t = re.sub(r"  prismdrake: \[[^\]]*\],", "  prismdrake: %s," % sys.argv[3], t); open(f, 'w').write(t)
P
  echo "== $1: riftleech $2, prismdrake $3"
  ROOT=$S2 $TSX intel.mts ./waves_draft.json hard 0.40,0.52 | cut -c1-330; ROOT=$S2 $TSX intel.mts ./waves_draft.json normal 0.40 | cut -c1-330; }
try draft "['nova', 'mortar', 'starfall']" "['gammaray', 'arclance', 'phasesniper']"
try chrono_second "['nova', 'chrono', 'mortar']" "['gammaray', 'arclance', 'phasesniper']"
try chrono_first "['chrono', 'nova', 'mortar']" "['gammaray', 'arclance', 'phasesniper']"
try chrono_and_sonic "['nova', 'chrono', 'mortar']" "['gammaray', 'sonic', 'arclance']"
try frost_second "['nova', 'frost', 'mortar']" "['gammaray', 'arclance', 'phasesniper']"
try tesla_first "['tesla', 'chrono', 'nova']" "['gammaray', 'arclance', 'phasesniper']"
