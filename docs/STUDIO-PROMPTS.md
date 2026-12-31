# AI Studio Prompts

Claude writes each prompt. Mr. Scott copies everything inside the prompt box into Google AI Studio (the `rift-runners-studio` app), lets it build, plays the change, and syncs to GitHub after the last prompt of the batch (or right away when a prompt says "Sync now"). The next Claude chat tests it against the "Done when" list. Rules for writing prompts are in `CLAUDE.md` ("Writing AI Studio prompts").

Newest at the top.

**Ready:** S-596 (Batch 3 into the shop). S-588 to S-595 are built and tested. S-93, S-118, S-132, S-133, S-185, S-535 to S-537 and S-570 are cancelled; never run them.

S-478 to S-508, S-510, S-511, S-515 to S-529, S-531 to S-534, S-538 to S-541, S-550 to S-569, S-571 to S-587 are built and tested (S-487, S-509, S-512 to S-514, S-530 and S-535 to S-537 are cancelled). Do not run them again.

S-447 to S-477 are built and tested. Do not run them again. Finished prompts are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md).

---

## Template

```
S-##: <title>
Status: ready | sent | built | tested
Goes with: CHECKLIST step, test report problem number

PASTE INTO AI STUDIO:
<the prompt>

CLAUDE TESTS AFTER:
<what Claude checks in the next session>
```

---

# Ready: Batch 3 into the shop, the last skin prompt

S-593, S-594 and S-595 pass ([Test 278](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md), [skins sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)) and are in the [archive](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/archive/STUDIO-PROMPTS-ARCHIVE.md). All 24 new skin pictures are made, and Batches 1 and 2 are in the shop.

**Order:**
1. "Run S-596" (no pictures, so it uses no picture quota). Check the shop, sync.
2. Tell Claude "S-596 is synced".

## S-596: Skin Batch 3 goes in the shop

Status: ready
Prewritten code: yes ([studio-code/S-596](https://github.com/jimmaoscott-lang/rift-runners/tree/main/studio-code/S-596); tested on Studio 0488033)
Goes with: [shop design](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SHOP-DESIGN.md), section 10; [Test 278](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/STUDIO-TESTS.md)

PASTE INTO AI STUDIO:

```
Task S-596: put the eight Batch 3 skin pictures in the Skins shop. Looks only: no battle number changes. Do only this task. Files: src/data/skins.ts, src/game/sprites.ts, BUILD.md, docs/SESSION-LOG.md.

This is prewritten code in the director's repo (jimmaoscott-lang/rift-runners, main): studio-code/S-596/. Read its README.md first.

1. Apply skins.ts.edits.txt to src/data/skins.ts (2 edits) and sprites.ts.edits.txt to src/game/sprites.ts (1 edit). Copy them exactly, in order. Each FIND text appears once. If a FIND text is not there, stop and tell Mr. Scott.
   What they do: eight new skins for sale (Cryo Cannon: Polar Night 60 cogs; Rocket Launcher: Race Day 60; Prism Tower: Stained Glass 100; Shock Trap: Arcade 60; Plasma Cannon: Solar Flare 60; Sonic Cannon: Boom Box 60; Missile Silo: Retro Rocket 60; Nova Bomb: Eight Ball 60), and more closed white gaps on the SKIN_HOLES list so the map shows through four skin pictures in battle.
2. In BUILD.md, after the Skin Batch 2 sentence, add: "Skin Batch 3 is in the shop (S-596, Dec 31): eight more for sale. The shop has 30 skins: 27 for sale (1,640 cogs in all) and 3 rare. Mr. Scott, Dec 31: all the skins stay."

Leave alone: src/lib/shop.ts, src/components/SkinShopModal.tsx and the look of the shop, every price and feat already in skins.ts, the SKIN_HOLES entries already there, SPRITE_HOLES, the battle, the Balance Lab, every picture file. Do not add any other skin.

Then run npm run lint and npm run build, and add a docs/SESSION-LOG.md entry: "S-596: skin Batch 3 in the shop (studio-code/S-596)."
```

Done when (Mr. Scott checks):
1. Lint and build pass.
2. Open Skins on the title screen. Eight more towers have a new skin: Polar Night, Race Day, Arcade, Solar Flare, Boom Box, Retro Rocket and Eight Ball at 60 cogs, and Stained Glass at 100.
3. Buy one, press Use, and start a level that has that tower. The tower on the map wears the skin.
4. With Boom Box on a Sonic Cannon, the map shows through its sound rings, with no white disc.
5. Sync.

CLAUDE TESTS AFTER:
`apply_edits_check.py`; `s596_shop.py` 35 of 35 at both sizes; `s593_shop.py` 36 of 36; the shop on a short screen with all 30 skins (scrolling, no sideways scroll).
