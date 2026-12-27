"""S-509 (Claude, Dec 27, ON HOLD): Blackout Hollow Hard health 0.56 to 0.54. Only if Mr. Scott finds Hard too hard. Usage: python3 s509_patch.py ROOT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
rep(sys.argv[1], 'src/data/level1.ts', "  balance: { easy: 0.3, normal: 0.4, hard: 0.56, expert: 0.58 },\n", "  balance: { easy: 0.3, normal: 0.4, hard: 0.54, expert: 0.58 }, // S-509: Hard was 0.56\n")
print('S-509 applied')
