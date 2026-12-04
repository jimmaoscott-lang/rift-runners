# Test plan draft runs (December 4, 2026, Studio cb9f99c)

Tool: tools/studio-tests/testPlans_proto.ts. Levels W1-L1, W2-L3, W3-L3. 8 report rolls.

## Plans 1 to 16

```
w1-l1 #1 Kill box: not available
w1-l1 #2 Golem trap: not available
w1-l1 easy #3 Frost ambush: 8/8 wins 100A, 14 towers, unspent 101, tall/set [W] PASS
w1-l1 #4 Gravity cluster: not available
w1-l1 #5 Rail sniper: not available
w1-l1 easy #6 Two lines: 8/8 wins 100A, 14 towers, unspent 107, tall/set [-] info
w1-l1 easy #7 Last stand: 8/8 wins 100A, 14 towers, unspent 107, tall/set [-] info
w1-l1 easy #8 Air heavy: 8/8 wins 100A, 14 towers, unspent 107, tall/set [-] info
w1-l1 #9 Ground heavy: not available
w1-l1 easy #10 Counter plan: 8/8 wins 100A, 14 towers, unspent 107, tall/set [W] PASS
w1-l1 easy #11 Intel cards: 8/8 wins 100A, 14 towers, unspent 155, tall/set [W] PASS
w1-l1 easy #12 One of each: 3/8 wins 25A, 4 towers, unspent 1308, tall/set [W] FAIL
w1-l1 easy #13 Build only: 8/8 wins 100A, 24 towers, unspent 1379, wide/set [-] info
w1-l1 easy #15 Strong and weak pairs: 8/8 wins 100A, 14 towers, unspent 112, tall/set [W] PASS
w1-l1 easy #16 Rift max stack: 8/8 wins 100A, 20 towers, unspent 107, tall/set [W] PASS
w1-l1 easy #10 Counter plan, 60% reader: 8/8 wins PASS
w1-l1 easy #11 Intel cards, 60% reader: 8/8 wins PASS
w1-l1 easy strongest test plan, powers off: 8/8 wins 100A (with powers 8/8 100A)
w1-l1 easy #14 Random: 29/40 wins PASS
w1-l1 normal #3 Frost ambush: 8/8 wins 100A, 14 towers, unspent 81, tall/set [W] PASS
w1-l1 normal #6 Two lines: 8/8 wins 100A, 14 towers, unspent 82, tall/set [-] info
w1-l1 normal #7 Last stand: 8/8 wins 100A, 14 towers, unspent 82, tall/set [-] info
w1-l1 normal #8 Air heavy: 8/8 wins 100A, 14 towers, unspent 82, tall/varied [-] info
w1-l1 normal #10 Counter plan: 8/8 wins 100A, 14 towers, unspent 82, tall/varied [W] PASS
w1-l1 normal #11 Intel cards: 8/8 wins 97A, 14 towers, unspent 91, tall/set [W] PASS
w1-l1 normal #12 One of each: 2/8 wins 2A, 4 towers, unspent 195, tall/set [-] info
w1-l1 normal #13 Build only: 8/8 wins 100A, 24 towers, unspent 410, wide/varied [-] info
w1-l1 normal #15 Strong and weak pairs: 8/8 wins 100A, 14 towers, unspent 122, tall/set [W] PASS
w1-l1 normal #16 Rift max stack: 8/8 wins 100A, 20 towers, unspent 82, tall/set [W] PASS
w1-l1 normal #10 Counter plan, 60% reader: 8/8 wins PASS
w1-l1 normal #11 Intel cards, 60% reader: 8/8 wins PASS
w1-l1 normal strongest test plan, powers off: 8/8 wins 100A (with powers 8/8 100A)
w1-l1 normal #14 Random: 7/40 wins FAIL
w1-l1 hard #3 Frost ambush: 8/8 wins 87A, 14 towers, unspent 76, tall/set [W] PASS
w1-l1 hard #6 Two lines: 8/8 wins 92A, 14 towers, unspent 93, tall/set [B] PASS
w1-l1 hard #7 Last stand: 8/8 wins 89A, 14 towers, unspent 88, wide/varied [-] info
w1-l1 hard #8 Air heavy: 8/8 wins 96A, 14 towers, unspent 90, wide/set [L] FAIL
w1-l1 hard #10 Counter plan: 8/8 wins 96A, 14 towers, unspent 90, wide/set [W] PASS
w1-l1 hard #11 Intel cards: 8/8 wins 89A, 14 towers, unspent 88, tall/set [C] FAIL (easy)
w1-l1 hard #12 One of each: 0/8 wins 0A, 4 towers, unspent 80, tall/set [L] PASS
w1-l1 hard #13 Build only: 8/8 wins 96A, 24 towers, unspent 330, wide/set [-] info
w1-l1 hard #15 Strong and weak pairs: 8/8 wins 64A, 14 towers, unspent 83, tall/set [C] FAIL (easy)
w1-l1 hard #16 Rift max stack: 8/8 wins 92A, 20 towers, unspent 93, tall/set [-] info
w1-l1 hard strongest test plan, powers off: 8/8 wins 96A (with powers 8/8 96A)
w1-l1 hard #14 Random: 5/40 wins FAIL
w1-l1 expert #3 Frost ambush: 8/8 wins 48A, 14 towers, unspent 98, tall/set [C] PASS
w1-l1 expert #6 Two lines: 8/8 wins 60A, 14 towers, unspent 66, tall/set [B] PASS
w1-l1 expert #7 Last stand: 1/8 wins 3A, 14 towers, unspent 111, tall/varied [L] PASS
w1-l1 expert #8 Air heavy: 8/8 wins 74A, 14 towers, unspent 70, tall/varied [L] FAIL
w1-l1 expert #10 Counter plan: 8/8 wins 74A, 14 towers, unspent 70, tall/varied [C] FAIL (easy)
w1-l1 expert #11 Intel cards: 2/8 wins 4A, 14 towers, unspent 50, tall/set [-] info
w1-l1 expert #12 One of each: 0/8 wins 0A, 4 towers, unspent 35, tall/set [L] PASS
w1-l1 expert #13 Build only: 0/8 wins 0A, 24 towers, unspent 554, wide/set [-] info
w1-l1 expert #15 Strong and weak pairs: 0/8 wins 0A, 14 towers, unspent 44, tall/set [-] info
w1-l1 expert #16 Rift max stack: 8/8 wins 60A, 20 towers, unspent 66, tall/set [L] FAIL
w1-l1 expert strongest test plan, powers off: 8/8 wins 66A (with powers 8/8 74A)
w1-l1 expert #14 Random: 0/40 wins PASS
w1-l1 time 18s
w2-l3 easy #1 Kill box: 8/8 wins 100A, 14 towers, unspent 144, tall/set [W] PASS
w2-l3 #2 Golem trap: not available
w2-l3 easy #3 Frost ambush: 8/8 wins 96A, 13 towers, unspent 210, wide/set [W] PASS
w2-l3 #4 Gravity cluster: not available
w2-l3 easy #5 Rail sniper: 8/8 wins 100A, 14 towers, unspent 198, wide/varied [W] PASS
w2-l3 easy #6 Two lines: 8/8 wins 99A, 13 towers, unspent 206, wide/set [-] info
w2-l3 easy #7 Last stand: 8/8 wins 100A, 13 towers, unspent 205, wide/set [-] info
w2-l3 easy #8 Air heavy: 8/8 wins 100A, 14 towers, unspent 173, tall/set [-] info
w2-l3 easy #9 Ground heavy: 0/8 wins 0A, 8 towers, unspent 56, tall/set [-] info
w2-l3 easy #10 Counter plan: 8/8 wins 100A, 14 towers, unspent 180, wide/set [W] PASS
w2-l3 easy #11 Intel cards: 8/8 wins 97A, 14 towers, unspent 261, wide/set [W] PASS
w2-l3 easy #12 One of each: 8/8 wins 100A, 7 towers, unspent 2678, tall/set [W] PASS
w2-l3 easy #13 Build only: 4/8 wins 36A, 21 towers, unspent 3317, wide/set [L] FAIL
w2-l3 easy #15 Strong and weak pairs: 8/8 wins 100A, 14 towers, unspent 217, tall/set [W] PASS
w2-l3 easy #16 Rift max stack: 8/8 wins 99A, 18 towers, unspent 153, wide/set [W] PASS
w2-l3 easy #10 Counter plan, 60% reader: 8/8 wins PASS
w2-l3 easy #11 Intel cards, 60% reader: 8/8 wins PASS
w2-l3 easy strongest test plan, powers off: 8/8 wins 100A (with powers 8/8 100A)
w2-l3 easy #14 Random: 26/40 wins PASS
w2-l3 normal #1 Kill box: 8/8 wins 93A, 14 towers, unspent 143, tall/set [W] PASS
w2-l3 normal #3 Frost ambush: 8/8 wins 89A, 13 towers, unspent 130, wide/set [W] PASS
w2-l3 normal #5 Rail sniper: 8/8 wins 97A, 14 towers, unspent 113, wide/varied [W] PASS
w2-l3 normal #6 Two lines: 8/8 wins 96A, 13 towers, unspent 121, wide/set [-] info
w2-l3 normal #7 Last stand: 8/8 wins 97A, 13 towers, unspent 142, wide/set [-] info
w2-l3 normal #8 Air heavy: 8/8 wins 83A, 14 towers, unspent 145, wide/set [-] info
w2-l3 normal #9 Ground heavy: 0/8 wins 0A, 8 towers, unspent 75, tall/set [-] info
w2-l3 normal #10 Counter plan: 8/8 wins 93A, 14 towers, unspent 104, wide/varied [W] PASS
w2-l3 normal #11 Intel cards: 5/8 wins 44A, 14 towers, unspent 118, wide/varied [W] FAIL
w2-l3 normal #12 One of each: 5/8 wins 46A, 7 towers, unspent 356, tall/set [-] info
w2-l3 normal #13 Build only: 2/8 wins 21A, 21 towers, unspent 1089, wide/set [L] PASS
w2-l3 normal #15 Strong and weak pairs: 8/8 wins 98A, 14 towers, unspent 107, tall/set [W] PASS
w2-l3 normal #16 Rift max stack: 8/8 wins 96A, 18 towers, unspent 116, wide/set [W] PASS
w2-l3 normal #10 Counter plan, 60% reader: 8/8 wins PASS
w2-l3 normal #11 Intel cards, 60% reader: 5/8 wins FAIL
w2-l3 normal strongest test plan, powers off: 8/8 wins 78A (with powers 8/8 98A)
w2-l3 normal #14 Random: 11/40 wins FAIL
w2-l3 hard #1 Kill box: 3/8 wins 23A, 14 towers, unspent 79, tall/set [W] FAIL
w2-l3 hard #3 Frost ambush: 1/8 wins 3A, 13 towers, unspent 47, wide/set [W] FAIL
w2-l3 hard #5 Rail sniper: 0/8 wins 0A, 14 towers, unspent 59, wide/varied [-] info
w2-l3 hard #6 Two lines: 1/8 wins 6A, 13 towers, unspent 90, tall/set [B] PASS
w2-l3 hard #7 Last stand: 3/8 wins 6A, 13 towers, unspent 94, wide/set [-] info
w2-l3 hard #8 Air heavy: 1/8 wins 6A, 14 towers, unspent 52, wide/set [L] PASS
w2-l3 hard #9 Ground heavy: 0/8 wins 0A, 8 towers, unspent 97, tall/set [L] PASS
w2-l3 hard #10 Counter plan: 1/8 wins 1A, 14 towers, unspent 77, wide/set [W] FAIL
w2-l3 hard #11 Intel cards: 0/8 wins 0A, 14 towers, unspent 55, tall/set [C] FAIL (hopeless)
w2-l3 hard #12 One of each: 0/8 wins 0A, 7 towers, unspent 37, tall/set [L] PASS
w2-l3 hard #13 Build only: 0/8 wins 0A, 21 towers, unspent 782, wide/set [L] PASS
w2-l3 hard #15 Strong and weak pairs: 4/8 wins 34A, 14 towers, unspent 110, tall/set [C] PASS
w2-l3 hard #16 Rift max stack: 1/8 wins 6A, 18 towers, unspent 58, wide/set [-] info
w2-l3 hard strongest test plan, powers off: 3/8 wins 17A (with powers 4/8 34A)
w2-l3 hard #14 Random: 1/40 wins PASS
w2-l3 expert #1 Kill box: 0/8 wins 0A, 14 towers, unspent 79, tall/set [-] info
w2-l3 expert #3 Frost ambush: 0/8 wins 0A, 13 towers, unspent 91, tall/set [C] FAIL (hopeless)
w2-l3 expert #5 Rail sniper: 0/8 wins 0A, 14 towers, unspent 73, tall/set [N] PASS
w2-l3 expert #6 Two lines: 0/8 wins 0A, 13 towers, unspent 83, tall/set [B] FAIL
w2-l3 expert #7 Last stand: 0/8 wins 0A, 13 towers, unspent 85, tall/set [L] PASS
w2-l3 expert #8 Air heavy: 0/8 wins 0A, 14 towers, unspent 140, tall/set [L] PASS
w2-l3 expert #9 Ground heavy: 0/8 wins 0A, 8 towers, unspent 32, tall/set [L] PASS
w2-l3 expert #10 Counter plan: 0/8 wins 0A, 14 towers, unspent 83, tall/set [C] FAIL (hopeless)
w2-l3 expert #11 Intel cards: 0/8 wins 0A, 14 towers, unspent 36, tall/set [-] info
w2-l3 expert #12 One of each: 0/8 wins 0A, 7 towers, unspent 128, tall/set [L] PASS
w2-l3 expert #13 Build only: 0/8 wins 0A, 21 towers, unspent 53, wide/set [L] PASS
w2-l3 expert #15 Strong and weak pairs: 0/8 wins 0A, 14 towers, unspent 52, tall/set [-] info
w2-l3 expert #16 Rift max stack: 0/8 wins 0A, 18 towers, unspent 83, tall/set [L] PASS
w2-l3 expert strongest test plan, powers off: 0/8 wins 0A (with powers 0/8 0A)
w2-l3 expert #14 Random: 0/40 wins PASS
w2-l3 time 24s
w3-l3 easy #1 Kill box: 8/8 wins 99A, 14 towers, unspent 123, tall/set [W] PASS
w3-l3 easy #2 Golem trap: 8/8 wins 100A, 14 towers, unspent 122, tall/set [W] PASS
w3-l3 easy #3 Frost ambush: 8/8 wins 100A, 14 towers, unspent 155, wide/set [W] PASS
w3-l3 easy #4 Gravity cluster: 8/8 wins 100A, 14 towers, unspent 123, tall/set [W] PASS
w3-l3 easy #5 Rail sniper: 8/8 wins 98A, 14 towers, unspent 159, wide/varied [W] PASS
w3-l3 easy #6 Two lines: 8/8 wins 100A, 13 towers, unspent 138, wide/set [-] info
w3-l3 easy #7 Last stand: 8/8 wins 100A, 14 towers, unspent 166, wide/set [-] info
w3-l3 easy #8 Air heavy: 8/8 wins 100A, 14 towers, unspent 153, tall/set [-] info
w3-l3 easy #9 Ground heavy: 0/8 wins 0A, 12 towers, unspent 39, tall/set [-] info
w3-l3 easy #10 Counter plan: 8/8 wins 39A, 14 towers, unspent 124, wide/varied [W] PASS
w3-l3 easy #11 Intel cards: 8/8 wins 100A, 14 towers, unspent 156, wide/set [W] PASS
w3-l3 easy #12 One of each: 6/8 wins 70A, 10 towers, unspent 629, tall/varied [W] PASS
w3-l3 easy #13 Build only: 1/8 wins 9A, 22 towers, unspent 1859, wide/set [L] PASS
w3-l3 easy #15 Strong and weak pairs: 8/8 wins 100A, 14 towers, unspent 144, tall/set [W] PASS
w3-l3 easy #16 Rift max stack: 8/8 wins 100A, 19 towers, unspent 124, wide/set [W] PASS
w3-l3 easy #10 Counter plan, 60% reader: 8/8 wins PASS
w3-l3 easy #11 Intel cards, 60% reader: 8/8 wins PASS
w3-l3 easy strongest test plan, powers off: 8/8 wins 79A (with powers 8/8 100A)
w3-l3 easy #14 Random: 11/40 wins PASS
w3-l3 normal #1 Kill box: 3/8 wins 20A, 14 towers, unspent 116, tall/set [W] FAIL
w3-l3 normal #2 Golem trap: 4/8 wins 31A, 14 towers, unspent 80, wide/set [W] FAIL
w3-l3 normal #3 Frost ambush: 5/8 wins 36A, 14 towers, unspent 90, tall/set [W] FAIL
w3-l3 normal #4 Gravity cluster: 8/8 wins 91A, 14 towers, unspent 122, tall/set [W] PASS
w3-l3 normal #5 Rail sniper: 1/8 wins 1A, 14 towers, unspent 51, tall/set [W] FAIL
w3-l3 normal #6 Two lines: 1/8 wins 13A, 13 towers, unspent 73, tall/set [-] info
w3-l3 normal #7 Last stand: 5/8 wins 36A, 14 towers, unspent 73, wide/set [-] info
w3-l3 normal #8 Air heavy: 2/8 wins 21A, 14 towers, unspent 115, tall/set [-] info
w3-l3 normal #9 Ground heavy: 0/8 wins 0A, 12 towers, unspent 73, tall/set [-] info
w3-l3 normal #10 Counter plan: 0/8 wins 0A, 14 towers, unspent 120, tall/set [W] FAIL
w3-l3 normal #11 Intel cards: 6/8 wins 38A, 14 towers, unspent 104, tall/varied [W] PASS
w3-l3 normal #12 One of each: 0/8 wins 0A, 10 towers, unspent 74, tall/set [-] info
w3-l3 normal #13 Build only: 0/8 wins 0A, 22 towers, unspent 315, wide/set [L] PASS
w3-l3 normal #15 Strong and weak pairs: 3/8 wins 22A, 14 towers, unspent 74, tall/set [W] FAIL
w3-l3 normal #16 Rift max stack: 1/8 wins 13A, 19 towers, unspent 73, tall/set [W] FAIL
w3-l3 normal #10 Counter plan, 60% reader: 0/8 wins FAIL
w3-l3 normal #11 Intel cards, 60% reader: 6/8 wins PASS
w3-l3 normal strongest test plan, powers off: 8/8 wins 76A (with powers 8/8 91A)
w3-l3 normal #14 Random: 0/40 wins PASS
w3-l3 hard #1 Kill box: 0/8 wins 0A, 14 towers, unspent 67, tall/set [W] FAIL
w3-l3 hard #2 Golem trap: 1/8 wins 3A, 14 towers, unspent 68, tall/set [W] FAIL
w3-l3 hard #3 Frost ambush: 0/8 wins 0A, 14 towers, unspent 62, tall/set [W] FAIL
w3-l3 hard #4 Gravity cluster: 5/8 wins 37A, 14 towers, unspent 104, tall/set [C] PASS
w3-l3 hard #5 Rail sniper: 0/8 wins 0A, 14 towers, unspent 78, tall/set [-] info
w3-l3 hard #6 Two lines: 0/8 wins 0A, 13 towers, unspent 74, tall/set [B] FAIL
w3-l3 hard #7 Last stand: 0/8 wins 0A, 14 towers, unspent 65, tall/set [-] info
w3-l3 hard #8 Air heavy: 0/8 wins 0A, 14 towers, unspent 75, tall/set [L] PASS
w3-l3 hard #9 Ground heavy: 0/8 wins 0A, 12 towers, unspent 83, tall/set [L] PASS
w3-l3 hard #10 Counter plan: 0/8 wins 0A, 14 towers, unspent 68, tall/set [W] FAIL
w3-l3 hard #11 Intel cards: 2/8 wins 8A, 14 towers, unspent 64, tall/varied [C] PASS
w3-l3 hard #12 One of each: 0/8 wins 0A, 10 towers, unspent 38, tall/set [L] PASS
w3-l3 hard #13 Build only: 0/8 wins 0A, 22 towers, unspent 305, wide/set [L] PASS
w3-l3 hard #15 Strong and weak pairs: 0/8 wins 0A, 14 towers, unspent 64, tall/set [C] FAIL (hopeless)
w3-l3 hard #16 Rift max stack: 0/8 wins 0A, 19 towers, unspent 63, tall/set [-] info
w3-l3 hard strongest test plan, powers off: 2/8 wins 17A (with powers 5/8 37A)
w3-l3 hard #14 Random: 0/40 wins PASS
w3-l3 expert #1 Kill box: 0/8 wins 0A, 14 towers, unspent 106, tall/set [-] info
w3-l3 expert #2 Golem trap: 0/8 wins 0A, 14 towers, unspent 57, tall/set [C] FAIL (hopeless)
w3-l3 expert #3 Frost ambush: 0/8 wins 0A, 14 towers, unspent 49, tall/set [C] FAIL (hopeless)
w3-l3 expert #4 Gravity cluster: 0/8 wins 0A, 14 towers, unspent 50, tall/set [-] info
w3-l3 expert #5 Rail sniper: 0/8 wins 0A, 14 towers, unspent 60, tall/set [N] PASS
w3-l3 expert #6 Two lines: 0/8 wins 0A, 13 towers, unspent 59, tall/set [B] FAIL
w3-l3 expert #7 Last stand: 0/8 wins 0A, 14 towers, unspent 114, tall/set [L] PASS
w3-l3 expert #8 Air heavy: 0/8 wins 0A, 14 towers, unspent 41, tall/set [L] PASS
w3-l3 expert #9 Ground heavy: 0/8 wins 0A, 12 towers, unspent 72, tall/set [L] PASS
w3-l3 expert #10 Counter plan: 0/8 wins 0A, 14 towers, unspent 93, tall/set [C] FAIL (hopeless)
w3-l3 expert #11 Intel cards: 0/8 wins 0A, 14 towers, unspent 73, tall/set [-] info
w3-l3 expert #12 One of each: 0/8 wins 0A, 10 towers, unspent 36, tall/set [L] PASS
w3-l3 expert #13 Build only: 0/8 wins 0A, 22 towers, unspent 48, wide/set [L] PASS
w3-l3 expert #15 Strong and weak pairs: 0/8 wins 0A, 14 towers, unspent 90, tall/set [-] info
w3-l3 expert #16 Rift max stack: 0/8 wins 0A, 19 towers, unspent 59, tall/set [L] PASS
w3-l3 expert strongest test plan, powers off: 0/8 wins 0A (with powers 0/8 0A)
w3-l3 expert #14 Random: 0/40 wins PASS
w3-l3 time 35s
```

## Tower checks 17 to 20

```
w1-l1 easy #17 all one tower: archer 8/8, spike 1/8, golem 0/8, frost 0/8
w1-l1 easy #18 robot best without archer: 1/8 (with 8/8)
w1-l1 easy #18 robot best without spike: 0/8 (with 8/8)
w1-l1 easy #18 leave one out (#3,#6,#7,#8,#10,#11,#15,#16): archer 4/8, spike 8/8, golem 8/8, frost 8/8
w1-l1 normal #17 all one tower: archer 8/8, spike 0/8, golem 0/8, frost 0/8
w1-l1 normal #18 robot best without archer: 0/8 (with 8/8)
w1-l1 normal #18 robot best without spike: 5/8 (with 8/8)
w1-l1 normal #18 leave one out (#3,#6,#7,#8,#10,#11,#15,#16): archer 0/8, spike 8/8, golem 8/8, frost 8/8
w1-l1 hard #17 all one tower: archer 8/8, spike 0/8, golem 0/8, frost 0/8
w1-l1 hard #18 robot best without archer: 0/8 (with 8/8)
w1-l1 hard #18 robot best without spike: 0/8 (with 8/8)
w1-l1 hard #18 robot best without golem: 0/8 (with 8/8)
w1-l1 hard #18 leave one out (#3,#6,#7,#8,#10,#11,#15,#16): archer 0/8, spike 8/8, golem 8/8, frost 8/8
w1-l1 expert #17 all one tower: archer 8/8, spike 0/8, golem 0/8, frost 0/8
w1-l1 expert #18 robot best without archer: 0/8 (with 8/8)
w1-l1 expert #18 robot best without spike: 8/8 (with 8/8)
w1-l1 expert #18 robot best without golem: 0/8 (with 8/8)
w1-l1 expert #18 robot best without frost: 8/8 (with 8/8)
w1-l1 expert #18 leave one out (#3,#6,#8,#10,#16): archer 0/8, spike 8/8, golem 8/8, frost 8/8
w1-l1 checks time 73s
w2-l3 easy #17 all one tower: archer 7/8, spike 0/8, golem 0/8, frost 0/8, ember 8/8, tesla 8/8, rail 0/8
w2-l3 easy #20 old favorites: 8/8
w2-l3 easy #18 robot best without archer: 7/8 (with 8/8)
w2-l3 easy #18 robot best without frost: 8/8 (with 8/8)
w2-l3 easy #18 robot best without ember: 6/8 (with 8/8)
w2-l3 easy #18 robot best without rail: 4/8 (with 8/8)
w2-l3 easy #18 leave one out (#1,#3,#5,#6,#7,#8,#10,#11,#12,#15,#16): archer 8/8, spike 8/8, golem 8/8, frost 8/8, ember 8/8, tesla 8/8, rail 8/8
w2-l3 normal #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 8/8, tesla 8/8, rail 0/8
w2-l3 normal #20 old favorites: 8/8
w2-l3 normal #18 robot best without archer: 8/8 (with 8/8)
w2-l3 normal #18 robot best without rail: 2/8 (with 8/8)
w2-l3 normal #18 leave one out (#1,#3,#5,#6,#7,#8,#10,#15,#16): archer 8/8, spike 8/8, golem 8/8, frost 8/8, ember 8/8, tesla 8/8, rail 8/8
w2-l3 hard #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 0/8, tesla 4/8, rail 0/8
w2-l3 hard #20 old favorites: 0/8
w2-l3 hard #18 robot best without archer: 8/8 (with 8/8)
w2-l3 hard #18 robot best without tesla: 8/8 (with 8/8)
w2-l3 hard #18 robot best without rail: 0/8 (with 8/8)
w2-l3 hard #18 leave one out (): archer no winner to test, spike no winner to test, golem no winner to test, frost no winner to test, ember no winner to test, tesla no winner to test, rail no winner to test
w2-l3 expert #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 0/8, tesla 0/8, rail 0/8
w2-l3 expert #20 old favorites: 0/8
w2-l3 expert #18 robot best without archer: 8/8 (with 8/8)
w2-l3 expert #18 robot best without golem: 8/8 (with 8/8)
w2-l3 expert #18 robot best without tesla: 8/8 (with 8/8)
w2-l3 expert #18 robot best without rail: 0/8 (with 8/8)
w2-l3 expert #18 leave one out (): archer no winner to test, spike no winner to test, golem no winner to test, frost no winner to test, ember no winner to test, tesla no winner to test, rail no winner to test
w2-l3 checks time 72s
w3-l3 easy #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 8/8, tesla 8/8, rail 0/8, gravity 0/8, acid 0/8, foam 0/8
w3-l3 easy #19 newest only (foam): 0/8
w3-l3 easy #20 old favorites: 8/8
w3-l3 easy #18 robot best without archer: 8/8 (with 8/8)
w3-l3 easy #18 robot best without frost: 6/8 (with 8/8)
w3-l3 easy #18 robot best without ember: 8/8 (with 8/8)
w3-l3 easy #18 robot best without tesla: 8/8 (with 8/8)
w3-l3 easy #18 robot best without rail: 8/8 (with 8/8)
w3-l3 easy #18 robot best without acid: 8/8 (with 8/8)
w3-l3 easy #18 leave one out (#1,#2,#3,#4,#5,#6,#7,#8,#10,#11,#12,#15,#16): archer 8/8, spike 8/8, golem 8/8, frost 8/8, ember 8/8, tesla 8/8, rail 8/8, gravity 8/8, acid 8/8, foam 8/8
w3-l3 normal #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 0/8, tesla 2/8, rail 0/8, gravity 0/8, acid 0/8, foam 0/8
w3-l3 normal #19 newest only (foam): 0/8
w3-l3 normal #20 old favorites: 5/8
w3-l3 normal #18 robot best without tesla: 5/8 (with 6/8)
w3-l3 normal #18 robot best without rail: 0/8 (with 6/8)
w3-l3 normal #18 robot best without gravity: 5/8 (with 6/8)
w3-l3 normal #18 robot best without acid: 6/8 (with 6/8)
w3-l3 normal #18 leave one out (#4,#11): archer 8/8, spike 8/8, golem 8/8, frost 8/8, ember 8/8, tesla 6/8, rail 8/8, gravity 7/8, acid 8/8, foam 8/8
w3-l3 hard #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 0/8, tesla 0/8, rail 0/8, gravity 0/8, acid 0/8, foam 0/8
w3-l3 hard #19 newest only (foam): 0/8
w3-l3 hard #20 old favorites: 3/8
w3-l3 hard #18 robot best without archer: 8/8 (with 8/8)
w3-l3 hard #18 robot best without tesla: 8/8 (with 8/8)
w3-l3 hard #18 robot best without rail: 0/8 (with 8/8)
w3-l3 hard #18 robot best without gravity: 8/8 (with 8/8)
w3-l3 hard #18 leave one out (): archer no winner to test, spike no winner to test, golem no winner to test, frost no winner to test, ember no winner to test, tesla no winner to test, rail no winner to test, gravity no winner to test, acid no winner to test, foam no winner to test
w3-l3 expert #17 all one tower: archer 0/8, spike 0/8, golem 0/8, frost 0/8, ember 0/8, tesla 0/8, rail 0/8, gravity 0/8, acid 0/8, foam 0/8
w3-l3 expert #19 newest only (foam): 0/8
w3-l3 expert #20 old favorites: 0/8
w3-l3 expert #18 robot best without archer: 8/8 (with 8/8)
w3-l3 expert #18 robot best without golem: 8/8 (with 8/8)
w3-l3 expert #18 robot best without ember: 8/8 (with 8/8)
w3-l3 expert #18 robot best without rail: 0/8 (with 8/8)
w3-l3 expert #18 robot best without gravity: 8/8 (with 8/8)
w3-l3 expert #18 robot best without acid: 8/8 (with 8/8)
w3-l3 expert #18 leave one out (): archer no winner to test, spike no winner to test, golem no winner to test, frost no winner to test, ember no winner to test, tesla no winner to test, rail no winner to test, gravity no winner to test, acid no winner to test, foam no winner to test
w3-l3 checks time 117s
```
