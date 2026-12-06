// File: src/lib/audio.ts
// PART 1. Add this constant (with its comment) directly above the function normalizeTileSound, which comes right after TILE_START_BLENDS.
// Words where the s before a final silent e says z (the s tile plays the z sound).
const VOICED_S_E_WORDS = new Set(['use', 'fuse', 'these', 'chose', 'rise', 'rose']);

// PART 2. Replace the whole function tileSoundKey with this one. Only the block that returns 'z' is new.
export function tileSoundKey(
  tiles: string[],
  idx: number,
  opts?: {
    pattern?: string;
    vowelSound?: string;
    targetTileIdx?: number;
  }
): string {
  const rawTile = (tiles[idx] || '').toLowerCase();
  const pat = String(opts?.pattern || '');
  const vowelSound = opts?.vowelSound;
  const targetIdx = opts?.targetTileIdx;

  // 1. Existing silent-e patterns (a_e, i_e, o_e, u_e, e_e): keep exact existing behavior.
  if (/^[aeiou]_e$/.test(pat)) {
    const isSilentE = idx === tiles.length - 1 && rawTile === 'e';
    const isTarget = idx === (targetIdx ?? (hasSilentEShape(tiles) ? tiles.length - 3 : 1));
    if (isTarget || isSilentE) {
      return vowelSound || pat;
    }
    if (
      rawTile === 's' &&
      idx === tiles.length - 2 &&
      VOICED_S_E_WORDS.has(tiles.join('').toLowerCase())
    ) {
      return 'z';
    }
    return normalizeTileSound(rawTile);
  }

  // 2. Silent-e shape detection for non-VCe patterns.
  const silentEShape = hasSilentEShape(tiles);
  const vceVowelIdx = silentEShape ? tiles.length - 3 : -1;
  const isFinalE = silentEShape && idx === tiles.length - 1;

  // 3. soft_c / soft_g: target tile c/g plays vowelSound (s/j), while ce/ge/dge stay unchanged;
  // in a silent-e shape word, the vowel tile (and final e tap) plays the long vowel by its letter.
  if (pat === 'soft_c' || pat === 'soft_g') {
    if (targetIdx !== undefined && idx === targetIdx && (rawTile === 'c' || rawTile === 'g')) {
      return vowelSound || (pat === 'soft_c' ? 's' : 'j');
    }
    if (silentEShape && (idx === vceVowelIdx || isFinalE)) {
      return `${tiles[vceVowelIdx].toLowerCase()}_e`;
    }
    return normalizeTileSound(rawTile);
  }

  // 4. long_closed: target vowel tile plays vowelSound (i_e or o_e).
  if (pat === 'long_closed') {
    if (targetIdx !== undefined && idx === targetIdx && vowelSound) {
      return vowelSound;
    }
    return normalizeTileSound(rawTile);
  }

  // 5. blend3 or start blends with a silent-e shape: vowel tile (and final e tap) plays long vowel.
  if ((pat === 'blend3' || TILE_START_BLENDS.has(pat)) && silentEShape) {
    if (idx === vceVowelIdx || isFinalE) {
      return `${tiles[vceVowelIdx].toLowerCase()}_e`;
    }
    return normalizeTileSound(rawTile);
  }

  // 6. Everything else: tile plays its own sound (with ll/ss/ff/zz normalized).
  return normalizeTileSound(rawTile);
}
