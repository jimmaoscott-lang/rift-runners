# The Rift label on the Hydra Pools map (run by s484_patch.py): on the bare rock to the left of the rift, as on Rift Edge and Null Field, so it
# covers no creature. The Rift Anchor badge stays in the game's usual place, under the lamp, clear of the road and the Warden.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    // S-470: Null Field the same.\n    const riftOnRock = this.level.id === 'w8-l1' || this.level.id === 'w8-l2';\n", "    // S-470: Null Field the same. S-484: Hydra Pools too.\n    const riftOnRock = this.level.id === 'w8-l1' || this.level.id === 'w8-l2' || this.level.id === 'w8-l3';\n")
