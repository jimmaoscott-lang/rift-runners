"""S-463: phrase reads on the mic. (1) Nothing said after the press is thrown away. (2) The phrase read uses the Forge's own mic, with no
close and reopen, and a stalled mic request is asked again at 4 seconds. (3) Quiet is judged against the reader's own loudness.
Usage: python3 s463_patch.py STUDIO_COPY [OUT_DIR for the edits files]"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from edits import apply
R = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None

SPEECH = [
# one opening at a time
("""  private async ensureWarmPipeline(): Promise<{ sampleRate: number }> {
    if (this.tapOnly) throw new Error('Tap only mode');""",
"""  // S-463: one mic opening at a time. A second caller waits for the first opening and shares its mic.
  private warmOpening: Promise<{ sampleRate: number }> | null = null;

  private ensureWarmPipeline(): Promise<{ sampleRate: number }> {
    if (this.warmOpening) return this.warmOpening;
    const opening: Promise<{ sampleRate: number }> = this.openWarmPipeline().finally(() => {
      if (this.warmOpening === opening) this.warmOpening = null;
    });
    this.warmOpening = opening;
    return opening;
  }

  /**
   * S-463: lends the Forge's mic to a phrase read, so the mic is not closed and opened again between a word and a phrase.
   * Opens the mic first if it is not open. onFrame gets every mic frame until release() is called. lead: the sound just before.
   */
  async lendMic(
    onFrame: (chunk: Float32Array, rms: number) => void
  ): Promise<{ sampleRate: number; lead: Float32Array[]; release: () => void }> {
    const { sampleRate } = await this.ensureWarmPipeline();
    const lead = this.preRollChunks;
    this.preRollChunks = [];
    this.preRollSamples = 0;
    this.busy = true;
    this.activeFrameHandler = onFrame;
    return {
      sampleRate,
      lead,
      release: () => {
        if (this.activeFrameHandler !== onFrame) return;
        this.activeFrameHandler = null;
        this.busy = false;
        this.scheduleMicRelease();
      },
    };
  }

  /** S-463: opens the mic when a phrase card shows, so it is ready before SAY IT is pressed. Does nothing in Tap only mode. */
  prepareMic(): void {
    if (this.tapOnly || this.busy || !this.canRecord) return;
    this.ensureWarmPipeline()
      .then(() => {
        if (!this.busy) this.scheduleMicRelease();
      })
      .catch(() => {});
  }

  private async openWarmPipeline(): Promise<{ sampleRate: number }> {
    if (this.tapOnly) throw new Error('Tap only mode');"""),
# ask again at 4 seconds
("""      let settled = false;
      const openTimer = window.setTimeout(() => {
        if (settled) return;
        settled = true;
        const late = new Error('The microphone did not open in time');
        late.name = 'MicOpenTimeout';
        reject(late);
      }, 10000);
      navigator.mediaDevices
        .getUserMedia({
          audio: {
            echoCancellation: true,
            noiseSuppression: false,
            autoGainControl: false,
          },
        })
        .then(
          (s) => {
            if (settled) {
              s.getTracks().forEach((t) => t.stop());
              return;
            }
            settled = true;
            window.clearTimeout(openTimer);
            resolve(s);
          },
          (err) => {
            if (settled) return;
            settled = true;
            window.clearTimeout(openTimer);
            reject(err);
          }
        );
    });""",
"""      let settled = false;
      let retryTimer = 0;
      const openTimer = window.setTimeout(() => {
        if (settled) return;
        settled = true;
        window.clearTimeout(retryTimer);
        const late = new Error('The microphone did not open in time');
        late.name = 'MicOpenTimeout';
        reject(late);
      }, 10000);
      const ask = () => {
        navigator.mediaDevices
          .getUserMedia({
            audio: {
              echoCancellation: true,
              noiseSuppression: false,
              autoGainControl: false,
            },
          })
          .then(
            (s) => {
              if (settled) {
                s.getTracks().forEach((t) => t.stop());
                return;
              }
              settled = true;
              window.clearTimeout(openTimer);
              window.clearTimeout(retryTimer);
              resolve(s);
            },
            (err) => {
              if (settled) return;
              settled = true;
              window.clearTimeout(openTimer);
              window.clearTimeout(retryTimer);
              reject(err);
            }
          );
      };
      ask();
      // S-463: a request the browser has not answered in 4 seconds is asked once more. The first mic to arrive is used
      // and a late one is let go. (Mr. Scott, Dec 26: twice the mic did not open in 10 seconds, and opened at once on the next press.)
      retryTimer = window.setTimeout(() => {
        if (!settled) ask();
      }, 4000);
    });"""),
]
apply(R, 'src/lib/speech.ts', SPEECH, OUT)

SEAL = [
("""export interface SealReader {""",
"""/** S-463: how a phrase card reads. The Rift Seal and the Rift Scan pass nothing and read as before. */
export interface SealReadOptions {
  /**
   * A phrase card in the Forge. The read uses the Forge's own mic (no close and reopen), listening starts the moment the mic
   * is open, and the first half second is kept, so a reader who starts speaking at the press loses nothing.
   */
  phrase?: boolean;
}

export interface SealReader {"""),
("""export function startSealRead(sentences: string[], cb: SealReaderCallbacks): SealReader {""",
"""export function startSealRead(sentences: string[], cb: SealReaderCallbacks, opts: SealReadOptions = {}): SealReader {"""),
("""  let settleLeft = 0;
  const floor = new NoiseFloor();""",
"""  let settleLeft = 0;
  // S-463 (phrase reads only): the loudness of each frame kept while the room noise is learned, and the borrowed mic's release.
  let settleRms: number[] = [];
  let releaseMic: (() => void) | null = null;
  const floor = new NoiseFloor();"""),
("""      if (stream) stream.getTracks().forEach((t) => t.stop());
      if (ctx) ctx.close().catch(() => {});
    } catch {
      // ignore
    }
    stream = null;""",
"""      if (stream) stream.getTracks().forEach((t) => t.stop());
      if (ctx) ctx.close().catch(() => {});
      if (releaseMic) releaseMic();
    } catch {
      // ignore
    }
    releaseMic = null;
    settleRms = [];
    stream = null;"""),
("""  const endSentence = () => {
    if (done || !listening) return;
    const idx = si;""",
"""  // S-463 (phrase reads only): the room noise is learned. Any voice in the frames kept so far marks where the reading began.
  const closeSettle = () => {
    settleLeft = 0;
    const line = floor.voiceThreshold();
    for (let i = 0; i < settleRms.length; i++) {
      if (settleRms[i] >= line) {
        if (segFirst < 0) segFirst = i;
        segLast = i;
      }
    }
    settleRms = [];
  };

  // S-463 (phrase reads only): one mic frame from the Forge's mic. Nothing is thrown away before the first voice is found.
  const phraseFrame = (copy: Float32Array, rms: number) => {
    if (done || !listening) return;
    cb.onLevel?.(rms);
    if (settleLeft > 0) {
      floor.update(rms);
      segChunks.push(copy);
      settleRms.push(rms);
      settleLeft--;
      if (settleLeft === 0) closeSettle();
      return;
    }
    const leadChunks = Math.ceil(c.leadMs / chunkMs);
    if (segFirst < 0) {
      while (segChunks.length > leadChunks) segChunks.shift();
    } else if (segChunks.length - Math.max(0, segFirst - leadChunks) > Math.ceil((c.clipMaxMs + c.tailMs) / chunkMs)) {
      return;
    }
    segChunks.push(copy);
    if (rms >= floor.voiceThreshold()) {
      if (segFirst < 0) segFirst = segChunks.length - 1;
      segLast = segChunks.length - 1;
    } else {
      floor.update(rms);
    }
  };

  const endSentence = () => {
    if (done || !listening) return;
    if (settleLeft > 0) closeSettle();
    const idx = si;"""),
("""  window.setTimeout(() => {
    if (!done && !stream) fail('no-mic');
  }, 10000);
""",
"""  // S-463: only a mic that never opened ends the read. Before this the check also fired when the mic had opened, the read was
  // over and the checker's answer came after the 10 second mark: a good read ended as "no-mic".
  let micOpened = false;
  window.setTimeout(() => {
    if (!done && !micOpened) fail('no-mic');
  }, 10000);
"""),
("""      stream = s;
      ctx = new AC() as AudioContext;""",
"""      stream = s;
      micOpened = true;
      ctx = new AC() as AudioContext;"""),
("""  // The Forge's warm mic is let go first, so only one mic stream is open at a time.
  speech.stop();
  speech.releaseMicStream();
""",
"""  if (opts.phrase) {
    // S-463: a phrase read borrows the Forge's mic. The mic is not closed and opened again, and listening starts at once.
    speech.stop();
    speech
      .lendMic(phraseFrame)
      .then((mic) => {
        if (done) {
          mic.release();
          return;
        }
        releaseMic = mic.release;
        rate = mic.sampleRate;
        chunkMs = (1024 / rate) * 1000;
        settleLeft = Math.ceil(c.settleMs / chunkMs);
        for (const lead of mic.lead) {
          let sumSq = 0;
          for (let i = 0; i < lead.length; i++) sumSq += lead[i] * lead[i];
          segChunks.push(lead);
          settleRms.push(Math.sqrt(sumSq / Math.max(1, lead.length)));
        }
        listening = true;
        cb.onSentence?.(0);
      })
      .catch((err) => {
        if (speech.isTapOnly()) fail('tap-only');
        else fail(err && err.name === 'MicOpenTimeout' ? 'no-mic' : 'mic-blocked');
      });
    return reader;
  }

  // The Forge's warm mic is let go first, so only one mic stream is open at a time.
  speech.stop();
  speech.releaseMicStream();
"""),
]
apply(R, 'src/lib/sealReading.ts', SEAL, OUT)

LIB = [
("""export const PHRASE_QUIET_MS = 4000;
""",
"""export const PHRASE_QUIET_MS = 4000;
/**
 * S-463: sound softer than this share of the reader's own voice counts as quiet. A TV or a classmate across the room is far
 * softer at the mic than the reader, so the 4 seconds of quiet can still come in a noisy room.
 */
export const PHRASE_VOICE_SHARE = 0.3;
/** S-463: how fast the reader's loudness is learned, per mic frame: up slowly (a knock on the desk barely moves it), down slower. */
export const PHRASE_LOUD_UP = 0.1;
export const PHRASE_LOUD_DOWN = 0.02;
export const PHRASE_LOUD_FADE = 0.002;
"""),
("""  private lastVoice = 0;

  /** rms: the newest loudness. now: the clock in ms. True once: send the recording. */
  hear(rms: number, now: number): boolean {
    if (this.floor.ready() && rms >= this.floor.voiceThreshold()) {
      this.lastVoice = now;
      return false;
    }
    this.floor.update(rms);""",
"""  private lastVoice = 0;
  private loud = 0; // S-463: the reader's own loudness

  /** rms: the newest loudness. now: the clock in ms. True once: send the recording. */
  hear(rms: number, now: number): boolean {
    const line = Math.max(this.floor.voiceThreshold(), this.loud * PHRASE_VOICE_SHARE);
    if (this.floor.ready() && rms >= line) {
      this.lastVoice = now;
      this.loud += (rms - this.loud) * (rms > this.loud ? PHRASE_LOUD_UP : PHRASE_LOUD_DOWN);
      return false;
    }
    this.loud -= this.loud * PHRASE_LOUD_FADE;
    this.floor.update(rms);"""),
]
apply(R, 'src/lib/phraseCard.ts', LIB, OUT)

CARD = [
("""import { canReadSealAloud, startSealRead, type SealReader } from '../lib/sealReading';""",
"""import { canReadSealAloud, startSealRead, type SealReader } from '../lib/sealReading';
import { speech } from '../lib/speech';"""),
("""  useEffect(() => {
    onBusy(listening || tries > 0);
  }, [listening, tries, onBusy]);
""",
"""  useEffect(() => {
    onBusy(listening || tries > 0);
  }, [listening, tries, onBusy]);

  // S-463: the mic is opened when the card shows, so it is ready before SAY IT is pressed and no first word is lost.
  useEffect(() => {
    if (canMic) speech.prepareMic();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [phrase.id, canMic]);
"""),
("""    onFeedback('Opening mic...');""", """    onFeedback('Wait. The mic is opening.');"""),
("""        else showAnswer();
      },
    });
  };

  const pick = (i: number) => {""",
"""        else showAnswer();
      },
    }, { phrase: true });
  };

  const pick = (i: number) => {"""),
("""phase === 'opening' ? 'STARTING MIC...' : 'SAY IT'}""", """phase === 'opening' ? 'WAIT...' : 'SAY IT'}"""),
]
apply(R, 'src/components/PhraseCard.tsx', CARD, OUT)
