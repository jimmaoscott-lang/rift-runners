"""New S-103 check, step 1: reads AI Studio's start-blend benchmark tables (Studio docs/SESSION-LOG.md, S-103 entry,
Dec 6) and writes them as made-up Azure results to /home/claude/tests/s103/rows.json for s103_table.mts.
Usage: python3 -I s103_table.py [LOG.md] [OUT.json]
The newest S-103 entry in the log is read. For the table from before the fix, pass a copy of the log from Studio 74bf4c4
(git show 74bf4c4:docs/SESSION-LOG.md) as LOG.md."""
import json, re, sys
STUDIO = "/home/claude/jimmaoscott-lang/rift-runners-studio"
LOG = sys.argv[1] if len(sys.argv) > 1 else f"{STUDIO}/docs/SESSION-LOG.md"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/home/claude/tests/s103/rows.json"
IPA = {"blank": "b l æ ŋ k", "blink": "b l ɪ ŋ k", "cling": "k l ɪ ŋ", "class": "k l æ s", "clutch": "k l ʌ tʃ",
       "black": "b l æ k", "clap": "k l æ p", "frog": "f ɹ ɑ g", "grab": "g ɹ æ b", "freng": "f ɹ ɛ ŋ",
       "frung": "f ɹ ʌ ŋ", "fraff": "f ɹ æ f", "grank": "g ɹ æ ŋ k", "grong": "g ɹ ɑ ŋ", "clitch": "k l ɪ tʃ",
       "block": "b l ɑ k"}
log = open(LOG, encoding="utf-8").read()
sec = log.split("## 2026-12-06 (S-103)")[1].split("\n## ")[0]
rows = []
for line in sec.splitlines():
    m = re.match(r"\| ([a-z]+)(?: -> ([a-z]+))? \| (\w+) \| (\d+) \| (\S+) \| (\d+) \| (\S+) \| (\d+) \| (\w+) \| (\w+) \|", line)
    if not m:
        continue
    said, target, prof, lead, ltop, liq, qtop, acc, heard, outcome = m.groups()
    target = target or said
    rows.append(dict(said=said, target=target, profile=prof, lead=int(lead), leadTop=ltop, liq=int(liq), liqTop=qtop,
                     acc=int(acc), heard=heard, base=outcome, kind="dropped" if said != target else "correct",
                     ipa=IPA[target].split()))
json.dump(rows, open(OUT, "w"), ensure_ascii=False, indent=0)
print(len(rows), "rows", sum(r["kind"] == "correct" for r in rows), "correct")
