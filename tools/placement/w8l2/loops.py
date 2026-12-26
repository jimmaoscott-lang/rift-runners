"""Checks a fitted road for loops and backtracks: the largest turn summed over any 20 px of road (must stay under 180)."""
import json, sys, numpy as np
sys.path.insert(0, '..'); from geom import catmull
for p in json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'fit_paths.json')):
    c = catmull(p, 40); v = np.diff(c, axis=0); k = np.hypot(*v.T) > 0.01; v = v[k]
    a = np.arctan2(v[:, 1], v[:, 0]); t = np.degrees((np.diff(a) + np.pi) % (2 * np.pi) - np.pi)
    s = np.cumsum(np.hypot(*v.T))[1:]; worst = 0
    for i in range(len(t)):
        j = np.searchsorted(s, s[i] + 20); worst = max(worst, abs(t[i:j].sum()))
    print('length', round(float(s[-1])), 'px; worst turn in 20 px', round(worst), 'deg')
