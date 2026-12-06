// Lab speed review: page side. window.runTest(config, workers) runs one Power Plan run.
// workers = 0: the whole run in one Web Worker, as the Lab does today.
// workers > 0: each seed in its own Web Worker, combined in seed order on the page.
import * as PP from '__ROOT__/src/balance/powerPlanRunner.ts';
async function sha(text: string): Promise<string> {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return Array.from(new Uint8Array(buf)).map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
}
(window as any).runTest = async (config: any, workers: number) => {
  const t0 = performance.now();
  const mk = () => new Worker('./worker.js');
  let r: any;
  if (!workers) {
    const w = mk();
    r = await new Promise((res) => { w.onmessage = (e) => res(e.data.out); w.postMessage({ kind: 'pp', id: 1, config }); });
    w.terminate();
  } else {
    const pool = Array.from({ length: workers }, mk);
    const idle = [...pool]; const queue: any[] = []; const waiting = new Map<number, (v: any) => void>(); let nextId = 1;
    const pump = () => { while (idle.length && queue.length) idle.pop()!.postMessage(queue.shift()); };
    for (const w of pool) w.onmessage = (e) => { waiting.get(e.data.id)!(e.data.out); waiting.delete(e.data.id); idle.push(w); pump(); };
    const submit = (job: any) => new Promise<any>((res) => { job.id = nextId++; waiting.set(job.id, res); queue.push(job); pump(); });
    const getParts = (levelId: string, difficulty: string, balanceScale: number, excludedTypes: string[], seeds: number[]) =>
      Promise.all(seeds.map((baseSeed) => submit({ kind: 'seed', args: { levelId, difficulty, balanceScale, excludedTypes, baseSeed } })));
    r = await (PP as any).runPowerPlanParallel({ config }, getParts);
    pool.forEach((w) => w.terminate());
  }
  const ms = Math.round(performance.now() - t0);
  delete r.id; delete r.createdAt; delete r.elapsedMs;
  return { ms, sha: await sha(JSON.stringify(r)), scale: r.balanceScale, lab: [r.labWinRate, r.labAnchorPct], cores: navigator.hardwareConcurrency };
};
