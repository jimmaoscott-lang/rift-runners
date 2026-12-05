#!/bin/bash
cp /home/claude/studio/src/balance/bot.ts /home/claude/studio/src/balance/sim.ts /home/claude/tests/scratch/src/balance/
python3 -I /home/claude/tests/step5_patch.py /home/claude/tests/scratch/src/balance
