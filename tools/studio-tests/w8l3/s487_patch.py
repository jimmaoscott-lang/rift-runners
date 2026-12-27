"""S-487 (Claude, Dec 27): Hydra Pools Hard health 0.56 to 0.52. ON HOLD: only if Mr. Scott's play says Hard is too hard. Apply after S-485.
Usage: python3 s487_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R = sys.argv[1]
rep(R, 'src/data/level1.ts', "  balance: { easy: 0.28, normal: 0.42, hard: 0.56, expert: 0.56 },", "  // S-487: Hard 0.56 to 0.52 after Mr. Scott's play.\n  balance: { easy: 0.28, normal: 0.42, hard: 0.52, expert: 0.56 },")
print('S-487 applied')
