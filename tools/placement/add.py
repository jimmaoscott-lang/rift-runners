"""Adds or replaces one map's traced ground in areas.json. Usage: python3 -I add.py ID '<json>'"""
import json, sys
A = json.load(open('areas.json')); A[sys.argv[1]] = json.loads(sys.argv[2]); json.dump(A, open('areas.json', 'w'), indent=1)
