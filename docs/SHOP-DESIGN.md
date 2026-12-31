# Skin Shop Design (one page)

Written December 12, 2026 (Claude, Opus), checked against Studio 68420c7. Mr. Scott answered the open questions the same day (section 9). Builds after World 4 is complete (Mr. Scott, Dec 12). Decided earlier (Mr. Scott, Dec 11): looks only, a shop where every skin and price shows, a separate credit earned by winning levels (more for harder difficulty and for more words read right), rare skins for hard feats, no loot crates, no random draws, credits separate from crystals.

## 1. Earning credits

Paid once, when the Level Report opens after a win. Losses pay nothing (the credit is a win reward; crystals already pay for reading during the battle).

| Win | Credits |
|---|---|
| First win on Easy | 10 |
| First win on Normal | 15 |
| First win on Hard | 20 |
| First win on Expert | 25 |
| Read-right bonus: 90% or more of the battle's words right on the first try | +10 |
| Read-right bonus: 75% to 89% | +5 |
| Any repeat win (that level and difficulty already won) | 3 flat, no bonus |

- "First win" uses the difficulty the win is saved under (the lowest used, S-172), so dropping to Easy in the last wave pays Easy.
- A first win on Hard does not pay the Easy and Normal amounts as well. Each difficulty is its own first win.
- Read right = `firstTry / words` from the battle record (the same counts the teacher note uses). The bonus needs at least 10 words in the battle. A first-try tap, a first-try speak, and a pass through a voice fit or the Spanish voice fit all count the same. Tap only mode earns the same as the mic.
- Reading reason for the bonus sizes: the bonus is at most 10, so pay mostly reflects winning. A student who reads at 70% still earns the full base and is never charged for a miss. The 75% line sits near the instructional level, so most students on the right level get some bonus.
- **Back pay (one time):** when the shop first loads on a device, every level and difficulty already won pays its base amount (no bonus; old saves do not hold reliable per-battle counts). Students who started early are not behind.
- Placement test and Basic Training pay nothing. Teacher Mode opened levels pay the same as any win.

**Pace check:** first wins on Normal with a typical bonus come to about 20 credits a level. Built levels (20) come to about 400 credits on Normal alone, with more from Hard and Expert wins.

## 2. Prices and the starter catalog

| Skin | Tower | Price |
|---|---|---|
| Glacier | Tesla Spire | 60 |
| Molten Core | Flamethrower | 60 |
| Neon Circuit | Rail Turret | 60 |
| Abyssal | Stone Golem | 60 |
| Royal Gold | Rail Turret | 100 |
| Rift Shadow (rare) | Tesla Spire | Not sold |

A steady Normal player buys a first skin after about 3 wins. Later skins: 60 for a set skin, 100 for Royal Gold, set by Claude when each batch of art is wired in.

## 3. Rare skins and their feats

Rare skins are never sold. Each card shows its feat and progress, so the goal is clear.

| Rare skin | Feat | Art |
|---|---|---|
| Rift Shadow (Tesla Spire) | Win every World 4 level, boss included, on Expert | Banked |
| Warden's Iron (Ember Cannon) | Win Furnace Core (W2-L5, the Iron Warden) on Expert | Request ready, SKIN-14 |
| Runeforged (Archer Tower) | Read 1,000 words in battles (any try) | Request ready, SKIN-13 |

Runeforged is an effort feat on purpose: every student who keeps reading earns it, whatever their accuracy or battle skill. Volume of reading is the practice that matters most. The counter uses words read across all battles on the device (it keeps counting after the battle list trims to 20).

## 4. The shop screen

- A **Skins** button on the title screen, beside Settings. The cog count shows at the top right of the shop.
- Skins are grouped by tower. Only towers the student has met are shown, with the line "More skins open as you meet new towers." (No spoilers for towers in later worlds.)
- Each card: the skin picture (128 px), its name, the price or "Rare" with the feat and progress ("World 4 on Expert: 3 of 5"), and one button: **Buy** (dimmed with "Need 12 more cogs" when short), **Use**, or **In use**. Each tower also has a **Standard** card that is always owned.
- Buy asks once: "Buy Glacier for 60 cogs?" Yes / No. No refunds needed; nothing is random.
- Every card has a speaker button that reads its name and price or feat aloud (every word can be heard).
- Lexend, large, high contrast, the same look as the Settings screen. Teen look: armory, not toy store.

## 5. In battle

- Each tower type uses its equipped skin for every placed tower of that type. Same size, outline and spot; upgrade marks, range rings and effects stay as they are.
- Skins change pictures only. The battle engine's numbers, the Balance Lab and the robot never read skins.
- Skins are changed in the shop only, never mid-battle.
- Level Report adds one line: "+20 cogs (15 Normal win, 5 read-right bonus)". A new rare skin shows a banner: "Rare skin earned: Rift Shadow. Use it in the Skins shop."

## 6. Rift Anchor skins

The Anchor is painted into each map, so it cannot be swapped like a tower picture. Decided (Mr. Scott, Dec 12): Anchor skins are a glow ring and drifting sparks drawn around the painted Anchor (colors to match the sets: ice blue, ember, green circuit, gold, violet rift). No new art needed, and the painting stays as it is.

## 7. Saving and teacher tools

- New save key `rift_runners_shop_v1`, separate from progress, so a shop bug can never damage level progress: credits, back pay done, paid first wins (level plus difficulty), owned skins, equipped skin per tower, rare skins earned, words-read counter.
- Device only. Nothing is sent anywhere. No student data in either repo.
- Clearing the site's data clears the shop with progress.
- Teacher Mode: a **Try any skin** switch (preview without buying, for showing the class). No tool to give credits. A Teacher setting **Skin shop** (on by default, behind the teacher lock) hides the Skins button and the Level Report credit line when off; credits still save, so turning it back on loses nothing.

## 8. Code plan (prompts after World 4 is complete)

1. Prewritten logic (Claude tests it first): `src/data/skins.ts` (catalog: id, tower, name, price or feat, picture path) and `src/lib/shop.ts` (load and save, back pay, credit math, buy, equip, feat checks). Unit tests.
2. AI Studio: the shop screen and title button (it owns everything a student sees).
3. AI Studio: equipped skins in battle (sprite lookup in `src/game/sprites.ts` and the engine's tower draw), the Level Report line and rare banner. Sync now.
4. Later: Anchor glow skins and new skin art as it is banked.

## 9. Mr. Scott's answers (Dec 12)

- Repeat wins pay a small 3 credits.
- Anchor skins are a glow ring with sparks around the painted Anchor. Price 40 each (Claude), five sets to start: Glacier, Molten Core, Neon Circuit, Royal Gold (80), Rift Shadow glow (rare, earned with the Rift Shadow tower skin).
- Each student keeps their own Chromebook, so device-only saving is enough.
- A Teacher setting turns the shop off; it is on by default.
- The credit is called **Cogs** (Mr. Scott, Dec 12). "Cog" is a closed syllable students can decode from World 1; it fits towers as machines and stays clearly apart from crystals and battle shards. Code and docs may say "credits"; every student screen says cogs.

## 10. The bigger shop (Mr. Scott, Dec 29: write all three batches)

**Why:** the shop sells 5 skins for 340 cogs in all, and only 4 of the 38 towers have one that shows. A student who wins all 41 levels once on Normal earns 615 cogs, or 1,025 with every read-right bonus, so the shop can run out around World 3 or 4. The Archer Tower, Spike Pit and Frost Totem, met in the first level, have nothing for sale.

**24 new pictures, SKIN-7 to SKIN-30** ([requests](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/ART-LIST-SKINS.md), [picture sheet](https://github.com/jimmaoscott-lang/rift-runners/blob/main/docs/SKINS-towers.jpg)): 22 for sale and the two missing rare ones. Prices (Claude): 40 cogs for Night Watch, Black Ice and Dragon Teeth, so a first purchase comes after about two Normal wins; 60 for the rest; 100 for Stained Glass.

| | Cogs |
|---|---|
| Shop today | 340 |
| Batch 1 (six for sale) | 300 |
| Batch 2 | 480 |
| Batch 3 | 520 |
| Anchor glows (section 9, not built) | 200 |
| **Everything** | **1,840** |

A Normal player can buy a third to a half of it. Winning every level on all four difficulties pays 2,870 or more, enough for everything.

**Batch 1 (Dec 31):** pictures banked (Test 276); S-590 is its shop prompt. Rare skins earned earlier are owned at once with no late banner (Claude).

**Batch 2 (Dec 31):** pictures banked (Test 277); S-593 is its shop prompt.

**Batch 3 (Dec 31):** in the shop (S-596, Test 279). All three batches are done: 30 skins, 27 for sale for 1,640 cogs. Mr. Scott: all the skins stay.

**When a batch is synced, Claude writes its shop prompt.** It must:
1. Add the skins to `src/data/skins.ts` (prewritten). Runeforged and Warden's Iron only need their picture path. Students who already earned them will own them at once, so decide whether they see the banner.
2. Give skin pictures their own list of white gaps. `loadSkinSpriteAsset` cuts out the background with no gap list today, so white shows through any closed gap. Towers in these batches that need it: Stone Golem, Acid Sprayer, Sentinel Lens, Tide Mortar, Rocket Launcher and Sonic Cannon. Measure the spots on the new pictures.
3. Clear the same white gaps on the standard towers if Mr. Scott wants them gone (CHECKLIST).

**Later rare skins (ideas from Claude, no art requests yet):** Rune Ice (Frost Totem, read 2,500 words), Rune Storm (Tesla Spire, read 5,000 words), Rift Breaker (Gravity Snare, win Heart of the Rift on any difficulty), Behemoth (Stone Golem, win Heart of the Rift on Expert). Check the two word counts against real play records first.
