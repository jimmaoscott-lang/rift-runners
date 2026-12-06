// Lab speed review: a Web Worker that runs either a whole Power Plan run or one seed of it.
// __ROOT__ is replaced by run_browser.sh with the path of the Studio copy to test.
import { runPowerPlan, computePowerPlanSeedPart } from '__ROOT__/src/balance/powerPlanRunner.ts';
self.onmessage = (e: MessageEvent<any>) => {
  const job = e.data;
  const t0 = performance.now();
  const out = job.kind === 'pp' ? runPowerPlan({ config: job.config }) : (computePowerPlanSeedPart as any)(job.args);
  (self as any).postMessage({ id: job.id, out, ms: performance.now() - t0 });
};
