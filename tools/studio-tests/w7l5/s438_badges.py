# The two name badges on the Keeper Throne map (run by s438_patch.py): the rift's on the wall to the right of the door, clear of the
# road and the Keeper's name bar; the Anchor's to the right of the lamp post, over the crates, clear of the road.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    const riftBesideGate = this.level.id === 'w6-l5';\n", "    const riftBesideGate = this.level.id === 'w6-l5';\n    // S-438: on Keeper Throne it sits on the wall to the right of the door, clear of the steps, the road and the boss's name bar.\n    const riftOnWall = this.level.id === 'w7-l5';\n")
rep(R, E, "      riftBesideGate ? this.riftPos.x + 400 : this.riftPos.x + 28,\n      riftBesideGate ? this.riftPos.y + 20 : riftLabelY,\n", "      riftBesideGate ? this.riftPos.x + 400 : riftOnWall ? this.riftPos.x + 360 : this.riftPos.x + 28,\n      riftBesideGate ? this.riftPos.y + 20 : riftOnWall ? this.riftPos.y + 42 : riftLabelY,\n")
s = open(f'{R}/{E}', encoding='utf8').read()
i = s.index("    const anchorBesideLamp = "); j = s.index("      anchorLabel,\n", i)
b = s[i:j]
b2 = b.replace("|| this.level.id === 'w7-l4';\n", "|| this.level.id === 'w7-l4';\n    // S-438: Keeper Throne's road comes in from the left, so there the badge sits to the right of the lamp, over the crates.\n    const anchorRightOfLamp = this.level.id === 'w7-l5';\n", 1)
b2 = b2.replace("      anchorBesideLamp ? this.campPos.x - 140 : this.campPos.x,\n      anchorBesideLamp ?", "      anchorBesideLamp ? this.campPos.x - 140 : anchorRightOfLamp ? this.campPos.x + 200 : this.campPos.x,\n      anchorRightOfLamp ? this.campPos.y - 54 : anchorBesideLamp ?", 1)
assert b2.count('anchorRightOfLamp') == 3
open(f'{R}/{E}', 'w', encoding='utf8').write(s[:i] + b2 + s[j:])
