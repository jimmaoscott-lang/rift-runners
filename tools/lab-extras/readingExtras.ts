// Balance Lab only (S-LAB-1). Battle orders, scout reports and Rift Seals counted as word reads.
// The live game never imports this file. Crystals only: nothing here touches the battle, the
// Mega Forge streak, the Rift Locks, hero power charge or the count of words read.
//
// One word-equivalent pays like one clean real word: FORGE_CONFIG.speak (18) in speak mode,
// FORGE_CONFIG.real (12) in tap mode, times the world reading pay scale under Power Plan rules.
// The numbers come from reading time: a Forge word card takes about 10 seconds, and connected
// text runs about 60 words a minute in World 3, rising 8 a world to 100 in World 8.

import type { LevelConfig } from '../data/level1';

/** Master switch. false = the Lab behaves exactly as before S-LAB-1 (used for the same-numbers check). */
export const LAB_READING_EXTRAS_ON = true;

/** Battle order (from W3-L5): one sentence of 4 to 8 words plus picking the action. */
export const ORDER_WORD_EQ = 1.5;
/** Scout report (from W5-L2): reading part, by world number. */
export const SCOUT_READ_WORD_EQ: Record<number, number> = { 5: 2, 6: 2, 7: 3, 8: 3 };
/** Scout report question: paid like one word (first try right) or the help share (missed). */
export const SCOUT_QUESTION_WORD_EQ = 1;
/** Rift Seal (boss levels from the World 3 boss), by world number. Same at every Teacher length. */
export const SEAL_WORD_EQ: Record<number, number> = { 3: 5, 4: 6, 5: 7, 6: 8, 7: 9, 8: 10 };
/** Boss levels that end with a Rift Seal. Add the World 3 boss level id when it is built. */
export const SEAL_LEVEL_IDS: readonly string[] = ['w4-l5', 'w5-l5', 'w6-l5', 'w7-l5', 'w8-l5'];

export interface ReadingExtrasRule {
  worldNum: number;
  orders: boolean;
  scouts: boolean;
  seal: boolean;
}

/** Returns null for every level with no extras (all of Worlds 1 and 2, W3-L1 to W3-L4), or when the switch is off. */
export function getReadingExtrasRule(level: LevelConfig): ReadingExtrasRule | null {
  if (!LAB_READING_EXTRAS_ON) return null;
  const worldNum = Number(String(level.worldId).replace('w', '')) || 1;
  const num = Number(level.num) || 0;
  const orders = worldNum >= 4 || (worldNum === 3 && num >= 5);
  const scouts = worldNum >= 6 || (worldNum === 5 && num >= 2);
  const seal = SEAL_LEVEL_IDS.includes(String(level.id));
  if (!orders && !scouts && !seal) return null;
  return { worldNum, orders, scouts, seal };
}

/**
 * Which extra card the gap before wave `waveNum` gets (one card a gap at most, never before Wave 1).
 * Levels with scout reports: scout report before even waves (2, 4, 6, ...), battle order before odd
 * waves (3, 5, 7, ...). Levels with battle orders only: a battle order before every wave from Wave 2.
 */
export function getGapExtra(rule: ReadingExtrasRule, waveNum: number): 'order' | 'scout' | null {
  if (waveNum < 2) return null;
  if (rule.scouts) return waveNum % 2 === 0 ? 'scout' : rule.orders ? 'order' : null;
  return rule.orders ? 'order' : null;
}
