# Where the Rift Anchor badge sits on Heart of the Rift (run by s527_patch.py): to the left of the lamp and its crates, on open rock. Under the
# lamp the Rift Locks bar covered it in a short window (1093 x 500).
rep(R, E, "    const anchorLabel = `♦ Rift Anchor", "    // S-527: Heart of the Rift: the road comes in from the right and the Warden stands there too, so the badge sits to the left of the crates.\n    const anchorLeftOfCrates = this.level.id === 'w8-l5';\n    const anchorLabel = `♦ Rift Anchor")
rep(R, E, "      anchorBesideLamp ? this.campPos.x - 140 :", "      anchorLeftOfCrates ? this.campPos.x - 182 : anchorBesideLamp ? this.campPos.x - 140 :")
rep(R, E, "      anchorRightOfLamp ? this.campPos.y - 54 :", "      anchorLeftOfCrates ? this.campPos.y - 6 : anchorRightOfLamp ? this.campPos.y - 54 :")
