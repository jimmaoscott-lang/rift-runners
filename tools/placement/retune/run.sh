#!/bin/bash
cd $RT
BASE=$BASE NEW=/home/claude/rift-runners-studio LABSEEDS=101,202,303,404 node_modules/.bin/tsx retune_cell.mts $1 $2 >> retune.jsonl 2>> retune.err
