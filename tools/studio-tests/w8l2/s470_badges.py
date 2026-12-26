# The two name badges on the Null Field map (run by s470_patch.py): the rift's sits on the bare rock to the left of the rift, as on
# Rift Edge; the Anchor's sits to the left, under the lamp's foot, clear of the Warden and the road.
E = 'src/game/CanvasBattleEngine.ts'
rep(R, E, "    const riftOnRock = this.level.id === 'w8-l1';\n", "    // S-470: Null Field the same.\n    const riftOnRock = this.level.id === 'w8-l1' || this.level.id === 'w8-l2';\n")
rep(R, E, "    const anchorLeftOfWarden = this.level.id === 'w8-l1';\n", "    const anchorLeftOfWarden = this.level.id === 'w8-l1';\n    // S-470: on Null Field the road comes in from above and the Warden stands on the right, so the badge sits under the lamp's foot, a little to the left.\n    const anchorUnderLamp = this.level.id === 'w8-l2';\n")
rep(R, E, "anchorLeftOfWarden ? this.campPos.x - 226 : this.campPos.x,", "anchorLeftOfWarden ? this.campPos.x - 226 : anchorUnderLamp ? this.campPos.x - 60 : this.campPos.x,")
rep(R, E, "anchorLeftOfWarden ? this.campPos.y - 76 : anchorBesideLamp", "anchorLeftOfWarden ? this.campPos.y - 76 : anchorUnderLamp ? this.campPos.y + 90 : anchorBesideLamp")
# A road trap on the crossing: the first pass is inside the first quarter of the road, where no trap may stand, and the second is not.
# When the nearest point is on that first quarter but the same road comes back within 34 px, the trap belongs to the later pass.
# Only a road that crosses itself can meet this, so no older level changes (checked). The game and the Balance Lab do the same.
LATER = '''  // S-470: a road that crosses itself (Null Field). When the nearest point is in the first quarter of the road and the same road comes
  // back within 34 px, a road trap belongs to the later pass. No other level has such a spot. The game and the Balance Lab do the same.
  private laterPass<T extends { x: number; y: number; s: number; dist: number }>(x: number, y: number, near: T): T {
    if (near.s >= TRAIL_MIN_PROGRESS || near.dist > 68) return near;
    const road = this.paths.find((p) => p.nearestPoint(x, y).dist === near.dist) || this.paths[0];
    let best = near;
    let bestDist = 34;
    for (let s = near.s + 0.2; s <= 1; s += 0.002) {
      if (s < TRAIL_MIN_PROGRESS) continue;
      const p = road.pointAt(s);
      const dist = Math.hypot(p.x - x, p.y - y);
      if (dist < bestDist) {
        bestDist = dist;
        best = { ...near, x: p.x, y: p.y, s, dist };
      }
    }
    return best;
  }

'''
for F, fn in ((E, 'nearestRoad'), ('src/balance/sim.ts', 'nearestAny')):
    t = open(f'{R}/{F}', encoding='utf8').read(); k = t.index(f"{'  private ' if fn == 'nearestRoad' else '  '}{fn}("); a = t.rindex("\n\n", 0, k) + 2
    t = t[:a] + LATER + t[a:]; old = f"    const nearest = this.{fn}(wx, wy);\n"; assert t.count(old) == 1, (F, t.count(old))
    t = t.replace(old, f"    const nearest = cfg.kind === 'trail' ? this.laterPass(wx, wy, this.{fn}(wx, wy)) : this.{fn}(wx, wy);\n"); open(f'{R}/{F}', 'w', encoding='utf8').write(t)
