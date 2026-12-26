# S-457 (Build C, look only): the first rift's label off the first road, and an edge color for Worlds 6, 7 and 8. Usage: s457_patch.py STUDIO_COPY
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rep import rep
R, E = sys.argv[1], 'src/game/CanvasBattleEngine.ts'
rep(R, E, "        ? '#1f1614'\n        : '#1b3a22';", "        ? '#1f1614'\n        : this.level.worldId === 'w6'\n        ? '#141c2b'\n        : this.level.worldId === 'w7'\n        ? '#1a1512'\n        : this.level.worldId === 'w8'\n        ? '#1c0a26'\n        : '#1b3a22';")
rep(R, E, "    // S-453: on Rift Edge it sits to the right of the road that leaves the first rift.\n    const riftRightOfRoad = this.level.id === 'w8-l1';", "    // S-457: on Rift Edge it sits on the bare rock to the left of the first rift, above the second road, so it covers no creature.\n    const riftOnRock = this.level.id === 'w8-l1';")
rep(R, E, "riftRightOfRoad ? this.riftPos.x + 206 :", "riftOnRock ? this.riftPos.x - 189 :")
rep(R, E, "riftRightOfRoad ? riftLabelY + 20 :", "riftOnRock ? riftLabelY - 19 :")
print('S-457 applied')
