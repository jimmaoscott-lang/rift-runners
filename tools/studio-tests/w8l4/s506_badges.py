# The Rift label on the Blackout Hollow map (run by s506_patch.py): on the rock to the left of the rift, as on the other World 8 levels.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "S-484: Hydra Pools too.\n", "S-484: Hydra Pools too. S-506: Blackout Hollow too.\n")
rep(R, E, "this.level.id === 'w8-l2' || this.level.id === 'w8-l3';\n", "this.level.id === 'w8-l2' || this.level.id === 'w8-l3' || this.level.id === 'w8-l4';\n")
