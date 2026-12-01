// Parity check: the browser planner (web/planner.js on Relate WebAssembly) must produce the same
// plans as the Python planner (lockstep/planner.py on the markdown-vault store).
//   node web/test/parity.mjs <python-plans.json>
// where python-plans.json comes from: .venv/bin/python -m lockstep.parity_dump
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { planStack } from "../planner.js";
import { loadGraph } from "../loadgraph.js";

const web = path.join(path.dirname(fileURLToPath(import.meta.url)), "..");
const { default: init, RelateDb } = await import(path.join(web, "vendor/relate-wasm/relate.js"));
await init({ module_or_path: fs.readFileSync(path.join(web, "vendor/relate-wasm/relate_bg.wasm")) });
const db = new RelateDb();
const q = (cypher, params) => {
  const r = JSON.parse(db.execute(cypher, params ? JSON.stringify(params) : null));
  if (r.error) throw new Error(r.error + "\n" + cypher);
  return r.rows;
};
const g = JSON.parse(fs.readFileSync(path.join(web, "graph.json")));
await loadGraph(db, g);
const expected = JSON.parse(fs.readFileSync(process.argv[2]));
let failures = 0;
for (const exp of expected.plans) {
  const t0 = Date.now();
  const plan = planStack(q, exp.stack, expected.until, exp.targets || {}, expected.today);
  const got = plan.steps.map((s) => ({ summary: s.summary, why: s.why, safe: s.safe }));
  const want = exp.steps.map((s) => ({ summary: s.summary, why: s.why, safe: s.safe }));
  const same = JSON.stringify(got) === JSON.stringify(want) && JSON.stringify(plan.end) === JSON.stringify(exp.end);
  console.log(`${same ? "ok  " : "FAIL"} ${exp.stack.name}: ${plan.steps.length} steps in ${Date.now() - t0} ms (python: ${exp.steps.length})`);
  if (!same) {
    failures++;
    for (let i = 0; i < Math.max(got.length, want.length); i++) {
      if (JSON.stringify(got[i]) !== JSON.stringify(want[i])) { console.log("  js:", JSON.stringify(got[i])); console.log("  py:", JSON.stringify(want[i])); break; }
    }
  }
}
process.exit(failures ? 1 : 0);
