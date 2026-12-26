"""S-464: a word's sound is asked for again when its download fails, a backup voice says it if all tries fail, and a scout report's
clips are fetched when the card opens. Usage: python3 s464_patch.py STUDIO_COPY [OUT_DIR for the edits files]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edits import apply
R = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
A = [
("""/** The byte range to fetch for a clip, and where the clip starts inside the decoded piece.""",
"""// S-464 (Claude, Dec 26): one part of a sound file, asked for up to three times. A download that drops, or a server error,
// is tried again after a short wait. Before this a single dropped download meant a silent word.
export const CLIP_RETRY_WAITS_MS = [300, 900];
export async function fetchRangeRetry(url: string, range: string, waits: number[] = CLIP_RETRY_WAITS_MS): Promise<Response> {
  for (let i = 0; ; i++) {
    try {
      const res = await fetch(url, { headers: { Range: range } });
      if ((res.status < 500 && res.status !== 429 && res.status !== 408) || i >= waits.length) return res;
      res.body?.cancel().catch(() => {});
    } catch (err) {
      if (i >= waits.length) throw err;
    }
    await new Promise((r) => setTimeout(r, waits[i]));
  }
}

/** The byte range to fetch for a clip, and where the clip starts inside the decoded piece."""),
("""        const res = await fetch(assetUrl(spriteUrl), { headers: { Range: 'bytes=0-4095' } });""",
"""        const res = await fetchRangeRetry(assetUrl(spriteUrl), 'bytes=0-4095');"""),
("""        const res = await fetch(assetUrl(spriteUrl), { headers: { Range: `bytes=${r.from}-${r.to}` } });""",
"""        const res = await fetchRangeRetry(assetUrl(spriteUrl), `bytes=${r.from}-${r.to}`);"""),
("""      if (rel) {
        await this.playManifestEntry(this.wordManifest, '/assets/audio/words', rel, myToken);
      } else if (lang === 'en') {
        const spoken = this.wordFallbackText(word);""",
"""      if (rel) {
        const played = await this.playManifestEntry(this.wordManifest, '/assets/audio/words', rel, myToken);
        // S-464: the clip could not be fetched after three tries. The browser's own voice says the word, so no word is silent.
        if (!played && myToken === this.seqToken) {
          await this.speakFallback(lang === 'en' ? this.wordFallbackText(word) : word, lang === 'en' ? 'en-US' : 'es-MX');
        }
      } else if (lang === 'en') {
        const spoken = this.wordFallbackText(word);"""),
("""  private splitBlendTiles(word: string, tiles?: string[]): string[] {""",
"""  /**
   * S-464: fetches the clips of these words ahead of time, four at a time, at most 60 words. A scout report calls it when its card
   * opens, so Hear and a tap do not wait on the network word by word. Plays nothing. A word with no clip is skipped.
   */
  async preloadWords(words: string[]): Promise<void> {
    try {
      await this.init();
      const seen = new Set<string>();
      const jobs: Array<() => Promise<void>> = [];
      for (const w of words) {
        const key = String(w || '').toLowerCase();
        if (!key || seen.has(key)) continue;
        seen.add(key);
        const rel = this.wordManifest.en[key];
        if (!rel || typeof rel === 'string') continue;
        const spriteUrl = rel[2] || this.wordManifest.sprite;
        if (!spriteUrl) continue;
        jobs.push(async () => {
          const layout = await this.loadSpriteLayout(spriteUrl).catch(() => null);
          if (layout) await this.loadSpriteClip(spriteUrl, layout, rel[0], rel[1]);
        });
        if (jobs.length >= 60) break;
      }
      let next = 0;
      const run = async () => {
        while (next < jobs.length) await jobs[next++]();
      };
      await Promise.all([run(), run(), run(), run()]);
    } catch {
      // a preload that fails changes nothing: the word is fetched when it is needed
    }
  }

  private splitBlendTiles(word: string, tiles?: string[]): string[] {"""),
]
apply(R, 'src/lib/audio.ts', A, OUT)
C = [
("""  const choices = useMemo(() => scoutChoices(report), [report]);
""",
"""  const choices = useMemo(() => scoutChoices(report), [report]);

  // S-464: fetch every word's clip when the card opens, so Hear and a tap do not wait on the network word by word.
  useEffect(() => {
    void sound.preloadWords([...tokens, ...questionTokens].map((t) => t.word || '').filter(Boolean));
  }, [tokens, questionTokens]);
"""),
]
apply(R, 'src/components/ScoutReportCard.tsx', C, OUT)
