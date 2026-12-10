# S-153 prewrite (engine gate for the Rift Seal). Usage: python3 -I s153_engine.py STUDIO_ROOT   (after S-152)
import sys
p = sys.argv[1] + '/src/game/CanvasBattleEngine.ts'; s = open(p).read()
def rep(a, b):
    global s
    assert s.count(a) == 1, (a[:70], s.count(a))
    s = s.replace(a, b)
rep("export interface BattleSnapshot {\n  phase: 'build' | 'wave' | 'between' | 'victory' | 'milestone' | 'done';",
    "export interface BattleSnapshot {\n  /** S-153: the Rift Seal is waiting to be read (no wave can start until it is finished). */\n  sealDue?: boolean;\n  /** S-153: the Rift Seal was finished this battle. */\n  sealDone?: boolean;\n  phase: 'build' | 'wave' | 'between' | 'victory' | 'milestone' | 'done';")
rep("import { sound } from", "import { riftSealDue } from '../data/riftSeal';\nimport { sound } from")
rep("  private finalWave = false;\n", "  private finalWave = false;\n  // S-153: the Rift Seal (boss levels). Finished once a battle; until then the Final Wave cannot start.\n  private sealDone = false;\n")
rep("  public callWave() {\n    if (this.phase === 'victory' || this.phase === 'milestone' || this.phase === 'done') return;\n",
    """  // S-153: true while the Rift Seal waits to be read (locks full, all planned waves but the last done, calm moment).
  private sealWaiting(): boolean {
    return riftSealDue(
      this.level,
      { phase: this.phase, wave: this.wave, locksReady: this.locksReady, bonusActive: this.bonusActive },
      this.sealDone
    );
  }

  /**
   * S-153: call when the student finishes the Rift Seal (read aloud or the tap path). Pay the crystals with
   * grantCrystals; this only opens the way to the Final Wave. If the words for the next wave are already read,
   * the Final Wave starts in 3 seconds, like any wave whose words are banked.
   */
  public completeRiftSeal() {
    if (this.sealDone) return;
    this.sealDone = true;
    if ((this.phase === 'build' || this.phase === 'between') && this.wordsUntilWave === 0 && !this.tutorialFreeze) {
      this.autoWaveTimer = 3;
      this.callbacks.onToast('Rift Seal read! The Final Wave starts in 3 seconds.');
    } else {
      this.callbacks.onToast('Rift Seal read! The next wave is the Final Wave.');
    }
    this.emitSnapshot();
  }

  public callWave() {
    if (this.phase === 'victory' || this.phase === 'milestone' || this.phase === 'done') return;
    if (this.sealWaiting()) {
      this.callbacks.onToast('Read the Rift Seal to bring the Final Wave.');
      return;
    }
""")
rep("  private startNextWave() {\n    this.wave += 1;",
    "  private startNextWave() {\n    // S-153: no wave starts while the Rift Seal waits to be read.\n    if (this.sealWaiting()) {\n      this.autoWaveTimer = 0;\n      this.emitSnapshot();\n      return;\n    }\n    this.wave += 1;")
rep("              ? `Wave ${this.wave} cleared (+${waveBonus} crystals)! All locks filled. Launch the Final Wave when ready.`",
    "              ? this.sealWaiting()\n                ? `Wave ${this.wave} cleared (+${waveBonus} crystals)! All locks filled. Read the Rift Seal to bring the Final Wave.`\n                : `Wave ${this.wave} cleared (+${waveBonus} crystals)! All locks filled. Launch the Final Wave when ready.`")
rep("      finalWave: this.finalWave,\n      locksReady: this.locksReady,", "      sealDue: this.sealWaiting(),\n      sealDone: this.sealDone,\n      finalWave: this.finalWave,\n      locksReady: this.locksReady,")
open(p, 'w').write(s); print('S-153 engine patched')
