"""S-530 (Claude, Dec 29, ON HOLD): Heart of the Rift Hard health 0.42 to 0.40. Only if Mr. Scott finds Hard too hard. Usage: python3 s530_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
rep(sys.argv[1], 'src/data/level1.ts', "  balance: { easy: 0.22, normal: 0.32, hard: 0.42, expert: 0.45 },\n", "  balance: { easy: 0.22, normal: 0.32, hard: 0.4, expert: 0.45 }, // S-530: Hard was 0.42\n")
print('S-530 applied')
