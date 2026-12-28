"""S-510: the Rift Seal and the Rift Scan keep the first and last words of a sentence. Usage: python3 s511_patch.py STUDIO_COPY [OUT_DIR for the edits files]"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '../s463_464'))
from edits import apply
R = sys.argv[1]; OUT = sys.argv[2] if len(sys.argv) > 2 else None
READ = [
("""  tailMs: 400, // audio kept after the last voice
""", """  tailMs: 400, // audio kept after the last voice
  nextTailMs: 450, // S-510: after the tap on Next the mic keeps this much more for the same sentence, so its last word is whole
"""),
("""  const floor = new NoiseFloor();
  const reads: Array<""", """  const floor = new NoiseFloor();
  // S-510: a sentence whose Next was tapped while the voice was still going. It gets a little more sound before it is sent.
  let ending: { idx: number; chunks: Float32Array[]; first: number; last: number; voiceMs: number; need: number; isLast: boolean } | null = null;
  const reads: Array<"""),
("""    if (done || !listening) return;
    cb.onLevel?.(rms);
    if (settleLeft > 0) {
      floor.update(rms);
      segChunks.push(copy);""", """    if (done || !listening) return;
    if (endingFrame(copy, rms)) return;
    cb.onLevel?.(rms);
    if (settleLeft > 0) {
      floor.update(rms);
      segChunks.push(copy);"""),
("""  const endSentence = () => {
    if (done || !listening) return;
    if (settleLeft > 0) closeSettle();
    const idx = si;
    if (segFirst >= 0) {
      const lead = Math.ceil(c.leadMs / chunkMs);
      const tail = Math.ceil(c.tailMs / chunkMs);
      const maxChunks = Math.max(1, Math.floor(c.clipMaxMs / chunkMs));
      const a = Math.max(0, segFirst - lead);
      const b = Math.min(segChunks.length, segLast + 1 + tail, a + maxChunks);
      const voiceMs = Math.round((Math.min(segLast, b - 1) - segFirst + 1) * chunkMs);
      const wav = encodeSealWav(to16k(segChunks.slice(a, b), rate), 16000);
      sendSentence(idx, wav, voiceMs);
    } else {
      reads[idx] = { marks: unreadSentence(refs[idx]), voiceMs: 0 };
    }
    segChunks = [];
    segFirst = -1;
    segLast = -1;
    si++;
    if (si < refs.length) {
      cb.onSentence?.(si);
      return;
    }
    // Last sentence: release the mic now, then wait for the checks.
    stopAudio();
    cb.onChecking?.();
    queue.then(() => {""", """  const sendRange = (idx: number, chunks: Float32Array[], first: number, last: number, voiceMs?: number) => {
    const lead = Math.ceil(c.leadMs / chunkMs);
    const tail = Math.ceil(c.tailMs / chunkMs);
    const maxChunks = Math.max(1, Math.floor(c.clipMaxMs / chunkMs));
    const a = Math.max(0, first - lead);
    const b = Math.min(chunks.length, last + 1 + tail, a + maxChunks);
    const ms = voiceMs ?? Math.round((Math.min(last, b - 1) - first + 1) * chunkMs);
    sendSentence(idx, encodeSealWav(to16k(chunks.slice(a, b), rate), 16000), ms);
  };

  // S-510: sends the sentence that was waiting for its last sound. Safe to call more than once.
  const closeEnding = () => {
    const e = ending;
    if (!e || done) return;
    ending = null;
    sendRange(e.idx, e.chunks, e.first, e.last, e.voiceMs);
    if (e.isLast) finishRead();
  };

  // S-510: one more mic frame for the sentence that is ending. The next sentence gets the same frame. True: the last sentence is
  // ending, so nobody else needs the frame.
  const endingFrame = (copy: Float32Array, rms: number): boolean => {
    const e = ending;
    if (!e) return false;
    e.chunks.push(copy);
    if (rms >= floor.voiceThreshold()) e.last = e.chunks.length - 1;
    e.need--;
    if (e.need <= 0) closeEnding();
    return e.isLast;
  };

  const endSentence = () => {
    if (done || !listening || si >= refs.length) return;
    closeEnding();
    if (settleLeft > 0) closeSettle();
    const idx = si;
    const isLast = idx === refs.length - 1;
    if (segFirst >= 0) {
      // S-510: many readers tap Next while they say the last word. The reading time still stops at the tap.
      // A recording already at its longest gets no more.
      const full = segChunks.length - segFirst >= Math.floor(c.clipMaxMs / chunkMs);
      const need = full ? 0 : Math.ceil(c.nextTailMs / chunkMs) - (segChunks.length - 1 - segLast);
      if (need > 0) {
        const voiceMs = Math.round((segLast - segFirst + 1) * chunkMs);
        ending = { idx, chunks: segChunks, first: segFirst, last: segLast, voiceMs, need, isLast };
      } else {
        sendRange(idx, segChunks, segFirst, segLast);
      }
    } else {
      reads[idx] = { marks: unreadSentence(refs[idx]), voiceMs: 0 };
    }
    segChunks = [];
    segFirst = -1;
    segLast = -1;
    si++;
    if (!isLast) {
      cb.onSentence?.(si);
      return;
    }
    cb.onChecking?.();
    if (ending) window.setTimeout(closeEnding, 1500); // a mic that went silent must not hold the read
    else finishRead();
  };

  // Last sentence sent: release the mic, then wait for the checks.
  const finishRead = () => {
    stopAudio();
    queue.then(() => {"""),
("""        const rms = Math.sqrt(sumSq / copy.length);
        cb.onLevel?.(rms);
        if (settleLeft > 0) {
          // Before""", """        const rms = Math.sqrt(sumSq / copy.length);
        if (endingFrame(copy, rms)) return;
        cb.onLevel?.(rms);
        if (settleLeft > 0) {
          // Before"""),
("""/** S-463: how a phrase card reads. The Rift Seal and the Rift Scan pass nothing and read as before. */""",
 """/** S-463: how a phrase card reads. S-510: the Rift Seal and the Rift Scan read this way too. */"""),
("""   * A phrase card in the Forge. The read uses""", """   * A phrase card, a Rift Seal or a Rift Scan passage. The read uses"""),
]
T = {'src/lib/sealReading.ts': READ}
T['src/components/RiftSealScreen.tsx'] = [
("""        setStage('aloud-result');
      },
    });
    readerRef.current = reader;""", """        setStage('aloud-result');
      },
    }, { phrase: true }); // S-510: keep the first word, as a phrase card does
    readerRef.current = reader;"""),
("""  const handleStartReadAloud = useCallback(() => {
""", """  // S-510: the mic opens when the passage shows, so it is ready before the tap on Read it aloud.
  useEffect(() => {
    if (stage === 'ready' && canReadSealAloud()) speech.prepareMic();
  }, [stage]);

  const handleStartReadAloud = useCallback(() => {
"""),
]
T['src/components/RiftSealScreen.tsx'].insert(0, ("""import { sound } from '../lib/audio';
""", """import { sound } from '../lib/audio';
import { speech } from '../lib/speech';
"""))
T['src/components/RiftScanScreen.tsx'] = [
("""  const handleStartStoryAloud = () => {
""", """  // S-510: the mic opens when the passage shows, so it is ready before the tap on Start.
  useEffect(() => {
    if (started && useAloudStory && storyStage === 'ready') speech.prepareMic();
  }, [started, scan.passageIndex, useAloudStory, storyStage]);

  const handleStartStoryAloud = () => {
"""),
("""        setStoryMicFailed(true);
        setStoryForceTap(true);
      },
    });
""", """        setStoryMicFailed(true);
        setStoryForceTap(true);
      },
    }, { phrase: true }); // S-510: keep the first word, as a phrase card does
"""),
]
for rel, pairs in T.items(): apply(R, rel, pairs, OUT, 'b586a85')
