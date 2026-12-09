#!/bin/bash
cd /tmp/s5/t
BASE=/tmp/s5/studio NEW=/tmp/s5/new LABSEEDS=101,202,303,404 node_modules/.bin/tsx retune_cell.mts $1 $2 >> retune4.jsonl 2>> retune4.err
