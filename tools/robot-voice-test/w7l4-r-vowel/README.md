# Robot voice test: the vowel with r, and the words the mic accepted from Mr. Scott (Dec 24, Test 189, S-431)

Five robot voices read 16 Shifting Sands words: a wrong vowel with r (expert, repart, infirm, partable), the five wrong readings Mr. Scott's voice was accepted on (expert, preform, district, predaction, idventure), "auction" and "frocture", and right readings. 35 readings, 175 clips, about 10 cents. `replies-r-vowel.jsonl` holds the checker's answers.

Replay, from a scratch Studio: `tsx ../w7l4/locate.mts replies-r-vowel.jsonl` (ALL=1 shows every reading, V=1 every voice's note).

With S-425, S-431 and S-432: expert, expart, infirm, district 5 of 5 refused. preform: 2 a miss, 2 a Sound check, 1 passes. Still passing: perfarm 5 of 5, farniture 4, predaction 3, idventure 3. Right readings: 54 of 55 pass or get a Sound check; 1 miss (departure, as before).
