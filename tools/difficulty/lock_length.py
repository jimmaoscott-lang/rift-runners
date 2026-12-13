# How many words the Rift Lock rule (last W first tries, N right) takes to close all 5 locks, by reader. Rough model:
# words spread evenly over 5 patterns, a flat reader (no gain across waves). Usage: python3 -I lock_length.py
import random
def reads_to_lock(p, w, n, rng, cap=400):
    hist=[]
    for k in range(1,cap+1):
        hist.append(rng.random()<p)
        if len(hist)>=w and sum(hist[-w:])>=n: return k
    return cap
rng=random.Random(1)
print("rule      reader  words to close all 5 locks (median, 90th pct; 400 = cap per lock)")
for (w,n,name) in [(7,6,'W2-L5 6/7'),(8,7,'W2-L4 7/8'),(10,9,'W3-L1 9/10')]:
    for p in [0.4,0.6,0.7,0.8]:
        tot=[]
        for _ in range(2000):
            # words are spread over 5 patterns, level ends when the slowest lock closes
            tot.append(5*max(reads_to_lock(p,w,n,rng) for _ in range(5)))
        tot.sort()
        print(f"{name:10} {int(p*100):3}%   {tot[1000]:5} {tot[1800]:5}")
