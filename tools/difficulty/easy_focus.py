# S-195 model (Claude, Dec 13 2026): words a flat reader needs to close every Rift Lock,
# today's Forge picking against the S-195 picking. Usage: python3 -I easy_focus.py
# Today: 75% of words go to open locks, but only after one lock has closed; otherwise picks spread over the level.
# S-195: from the first word, FOCUS of words go to open locks; among open locks the pick leans to the lock with the
# most misses in its window (weight 1 + misses). The rest are review (closed locks or no-lock words; no lock moves).
# A missed word comes back 3 words later once (it counts like any read; the flat reader does not learn from it).
import random, statistics
REVIEW = 0.1  # share of a level's words with no lock (review words)
def run(p, k, w, n, mode, focus, rng, cap=600):
    reads = [[] for _ in range(k)]; done = [False]*k; back = []
    for t in range(1, cap+1):
        if back and back[0][0] <= t:
            _, j = back.pop(0)
        else:
            openl = [i for i in range(k) if not done[i]]
            if mode == 'today':
                useFocus = len(openl) < k and rng.random() < 0.75
                if useFocus: j = rng.choice(openl)
                else: j = rng.randrange(k) if rng.random() > REVIEW else None
            else:
                if rng.random() < focus:
                    wts = [1 + sum(1 for x in reads[i][-w:] if not x) for i in openl]
                    j = rng.choices(openl, wts)[0]
                else:
                    j = rng.randrange(k) if rng.random() > REVIEW else None
        ok = rng.random() < p
        if j is None or done[j]: continue
        reads[j].append(ok)
        if not ok and mode != 'today': back.append((t+3, j))
        if len(reads[j]) >= w and sum(reads[j][-w:]) >= n: done[j] = True
        if all(done): return t
    return cap
def table(rules, readers, ks, mode, focus, trials=1500):
    rng = random.Random(7)
    for (w, n) in rules:
        for k in ks:
            row = []
            for p in readers:
                xs = sorted(run(p, k, w, n, mode, focus, rng) for _ in range(trials))
                row.append(f"{int(p*100)}%: {xs[len(xs)//2]:3}/{xs[int(len(xs)*.9)]:3}")
            print(f"  {mode:5} f={focus:.2f} rule {n}/{w} locks {k}:  " + "   ".join(row))
if __name__ == '__main__':
    readers = [0.5, 0.6, 0.7, 0.8]
    print("words to close every lock, median/90th percentile (600 = cap)")
    print("today's picking, today's rules")
    table([(10, 9), (7, 6), (6, 5)], readers, [2, 4, 5], 'today', 0.75)
    print("S-195 picking")
    for f in (0.85, 0.9):
        table([(10, 9), (6, 5), (8, 6), (7, 5), (6, 4)], readers, [2, 4, 5], 's195', f)
