# The two name badges on the Rift Edge map (run by s453_patch.py): the first rift's sits to the right of the road that leaves it; the
# Anchor's sits up and to the left of the lamp, over plain rock, clear of the Warden, both roads and the locks bar.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    const riftOnWall = this.level.id === 'w7-l5';\n", "    const riftOnWall = this.level.id === 'w7-l5';\n    // S-453: on Rift Edge it sits to the right of the road that leaves the first rift.\n    const riftRightOfRoad = this.level.id === 'w8-l1';\n")
rep(R, E, "riftOnWall ? this.riftPos.x + 360 : this.riftPos.x + 28,", "riftOnWall ? this.riftPos.x + 360 : riftRightOfRoad ? this.riftPos.x + 206 : this.riftPos.x + 28,")
rep(R, E, "    const anchorRightOfLamp = this.level.id === 'w7-l5';\n", "    const anchorRightOfLamp = this.level.id === 'w7-l5';\n    // S-453: Rift Edge's roads come in from the right and the Warden stands on the left, so the badge sits up and to the left of both.\n    const anchorLeftOfWarden = this.level.id === 'w8-l1';\n")
rep(R, E, "anchorRightOfLamp ? this.campPos.x + 200 : this.campPos.x,", "anchorRightOfLamp ? this.campPos.x + 200 : anchorLeftOfWarden ? this.campPos.x - 226 : this.campPos.x,")
rep(R, E, "      anchorRightOfLamp ? this.campPos.y - 54 : anchorBesideLamp", "      anchorRightOfLamp ? this.campPos.y - 54 : anchorLeftOfWarden ? this.campPos.y - 76 : anchorBesideLamp")
rep(R, E, "riftOnWall ? this.riftPos.y + 42 : riftLabelY,", "riftOnWall ? this.riftPos.y + 42 : riftRightOfRoad ? riftLabelY + 20 : riftLabelY,")
