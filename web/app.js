// Lockstep explorer: Relate (WebAssembly) in the tab, the same Cypher as the CLI.
import init, { RelateDb } from "./vendor/relate-wasm/relate.js";
import { planStack, cmpVersion } from "./planner.js";
import { loadGraph } from "./loadgraph.js";
import { drawGraph, LEGEND } from "./graphview.js";

const $ = (s) => document.querySelector(s);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const KIND_ORDER = { os: 0, runtime: 1, database: 2, framework: 3, library: 4, tool: 5 };
const OS = new Set(["ubuntu", "debian"]);
const SHORT = { djangorestframework: "DRF", "psycopg2-binary": "psycopg2", psycopg2: "psycopg2", "django-storages": "storages",
                sass: "sass", "node-sass": "node-sass",
                postgresql: "PostgreSQL", nodejs: "Node.js", "django-cors-headers": "cors-headers" };
const short = (p) => SHORT[p] || P.get(p)?.title || p;

let db;
const R = new Map();        // release name -> {product, cycle, eol, title, kind, latest}
const P = new Map();        // product -> {title, kind}
let view = { stack: null, states: [], steps: [], provided: {}, until: null, sel: 0, rows: [] };

// ------------------------------------------------------------------ Relate

function q(cypher, params) {
  const t0 = performance.now();
  const res = JSON.parse(db.execute(cypher, params ? JSON.stringify(params) : null));
  res.wallMs = performance.now() - t0;
  if (res.error) throw new Error(res.error);
  return res;
}
const rows = (cypher, params) => q(cypher, params).rows;

async function loadGraphIntoRelate(setStatus) {
  const t0 = performance.now();
  await init();
  db = new RelateDb();
  setStatus("Fetching graph.json…");
  const g = await (await fetch("graph.json")).json();
  const { nodes, rels } = await loadGraph(db, g, (n, total) => setStatus(`Loading into Relate… ${n.toLocaleString()} of ${total.toLocaleString()} relationships`));
  return { nodes, rels, ms: performance.now() - t0, full: g.full };
}

// ------------------------------------------------------------------ status

const SHIP_COMPONENT = new Map();  // "os release|release" -> main | universe
function shipComponent(osRel, rel) {
  const k = osRel + "|" + rel;
  if (!SHIP_COMPONENT.has(k)) {
    const r = rows(`MATCH (:Release {name: $o})-[s:SHIPS]->(:Release {name: $r}) RETURN s.component AS c`, { o: osRel, r: rel });
    SHIP_COMPONENT.set(k, r.length ? r[0].c : null);
  }
  return SHIP_COMPONENT.get(k);
}
function effEol(state, product) {
  const r = R.get(state[product]);
  if (!r || !r.eol) return null;
  let eol = r.eol;
  if (view.provided[product] === "os") {
    const os = Object.keys(state).find((p) => OS.has(p));
    const o = os && R.get(state[os]);
    // universe is community-maintained: the OS's support period doesn't extend what it ships there (Node.js)
    if (o && o.eol && o.eol > eol && shipComponent(state[os], state[product]) !== "universe") eol = o.eol;
  }
  return eol;
}
function statusClass(state, product) {
  const eol = effEol(state, product);
  if (!eol) return "none";
  const today = new Date().toISOString().slice(0, 10);
  if (eol <= today) return "dead";
  if (view.until && eol <= view.until) return "soon";
  return "ok";
}

// ------------------------------------------------------------------ stacks + chart

function stackStart(name) {
  const uses = rows(`MATCH (s:Stack {name: $s})-[u:USES]->(r:Release) RETURN r.product AS product, r.name AS rel, u.provided_by AS by, u.pinned AS pinned`, { s: name });
  const state = {}, provided = {}, pinned = {};
  for (const u of uses) { state[u.product] = u.rel; provided[u.product] = u.by || "self"; if (u.pinned) pinned[u.product] = u.pinned; }
  return { state, provided, pinned };
}

// A saved plan: Plan and Step nodes stored in the graph by `lockstep plan --save`
function loadStack(name) {
  const plan = rows(`MATCH (s:Stack {name: $s})<-[:FOR]-(p:Plan) RETURN p.goal AS goal, toString(p.until) AS until, p.name AS name`, { s: name })[0];
  const steps = rows(`
    MATCH (:Stack {name: $s})<-[:FOR]-(:Plan)-[:HAS_STEP]->(st:Step)
    OPTIONAL MATCH (st)-[m:MOVES]->(t:Release)
    WITH st, m, t ORDER BY m.lockstep
    RETURN st.n AS n, st.name AS name, st.summary AS summary, st.action AS action, st.body AS body,
           st.status AS status, st.track AS track, st.lockstep AS lockstep, coalesce(st.untested, false) AS untested,
           size(coalesce(st.breaking, [])) > 0 AS breaking, coalesce(st.unverified, false) AS unverified,
           size(coalesce(st.major, [])) > 0 AS major, coalesce(st.bumps, []) AS bumps, coalesce(st.edits, []) AS edits,
           coalesce(st.outside_test, []) AS outside_test, coalesce(st.unchecked_pins, []) AS unchecked_pins,
           st.resolver AS resolver, st.resolver_detail AS resolver_detail,
           collect({from: m.from, to: t.name, lockstep: m.lockstep}) AS moves
    ORDER BY n`, { s: name });
  const { state, provided } = stackStart(name);
  // Rewind steps already marked done, so column 0 is where the stack started
  for (const st of [...steps].reverse()) {
    if (st.status !== "done") continue;
    for (const m of st.moves) { delete state[R.get(m.to).product]; if (R.get(m.from)) state[R.get(m.from).product] = m.from; }
  }
  if (plan) $("#goal").value = plan.until;
  setView(name, state, provided, steps, plan?.until ?? null, plan ? `${plan.goal}` : "",
          plan ? `Saved plan, read from the graph's Plan and Step nodes.` : "No saved plan: press Plan in this tab.");
}

// A plan computed in this tab by web/planner.js over the graph in Relate
function planHere(name, components, until) {
  const t0 = performance.now();
  let plan;
  try {
    plan = planStack(rows, { name, components }, until);
  } catch (e) {
    $("#chart-goal").textContent = "Could not plan: " + e.message;
    return;
  }
  const ms = performance.now() - t0;
  const steps = plan.steps.map((st) => ({
    n: st.n, summary: st.summary, action: st.action, body: st.body, lockstep: st.lockstep, track: st.track,
    untested: st.untested.length > 0, breaking: st.breaking.length > 0, unverified: false, major: st.major.length > 0,
    inTab: true,
    because: st.because, moves: st.moves.map(([a, b], i) => ({ from: a, to: b, lockstep: i >= st.nPrimary })),
  }));
  const start = {}, provided = {};
  for (const [p, c] of Object.entries(components)) { start[p] = `${p}-${c.cycle}`; provided[p] = c.provided_by; }
  const goal = `nothing past end of life on ${until}, no deprecated packages`;
  const how = `Planned in this tab: ${plan.explored.toLocaleString()} stack states searched in ${(ms / 1000).toFixed(1)} s.` +
    (plan.notes.length ? " Note: " + plan.notes.join(" ") : "") + (plan.problems.length ? " " + plan.problems.join(" ") : "");
  setView(name, start, provided, steps, until, goal, how);
}

function setView(name, start, provided, steps, until, goal, how) {
  provided = { ...provided };
  let state = { ...start };
  const states = [{ ...state }];
  for (const st of steps) {
    state = { ...state };
    for (const m of st.moves) {
      const pf = R.get(m.from).product, pt = R.get(m.to).product;
      if (pf !== pt) { delete state[pf]; if (!(pt in provided)) provided[pt] = provided[pf] === "os" ? "self" : provided[pf]; }
      state[pt] = m.to;
    }
    states.push(state);
  }
  const products = new Set();
  states.forEach((s) => Object.keys(s).forEach((p) => products.add(p)));
  const order = [...products].sort((a, b) => {
    const ka = KIND_ORDER[P.get(a).kind] ?? 9, kb = KIND_ORDER[P.get(b).kind] ?? 9;
    if (ka !== kb) return ka - kb;
    const fa = states.findIndex((s) => a in s), fb = states.findIndex((s) => b in s);
    return fa - fb || a.localeCompare(b);
  });
  view = { stack: name, states, steps, provided, until, goal, how, sel: 0, rows: order };
  renderChart();
  renderDetail();
  fillWhyProducts();
}

// ------------------------------------------------------------------ stack editor

const EDIT_KINDS = ["os", "runtime", "database", "framework", "library", "tool"];

function openEditor() {
  const { state, provided } = stackStart(view.stack in customStacks ? view.stack : view.stack);
  const comps = customStacks[view.stack] || Object.fromEntries(Object.entries(state).map(([p, r]) => [p, { cycle: R.get(r).cycle, provided_by: provided[p] }]));
  const products = [...P.values()].filter((p) => p.name !== "sass" || comps.sass).sort((a, b) =>
    EDIT_KINDS.indexOf(a.kind) - EDIT_KINDS.indexOf(b.kind) || a.title.localeCompare(b.title));
  const byProduct = {};
  for (const r of R.values()) (byProduct[r.product] ||= []).push(r);
  for (const list of Object.values(byProduct)) list.sort((x, y) => cmpVersion(x.cycle, y.cycle));
  $("#editor-grid").innerHTML = products.map((p) => {
    const cur = comps[p.name];
    const os = p.kind === "runtime" || p.kind === "database";
    return `<label class="ed"><span>${esc(p.title)}</span>
      <select data-p="${esc(p.name)}"><option value="">not used</option>${(byProduct[p.name] || []).map((r) =>
        `<option value="${esc(r.cycle)}"${cur && cur.cycle === r.cycle ? " selected" : ""}>${esc(r.cycle)}${r.eol ? " · EOL " + esc(r.eol) : ""}</option>`).join("")}</select>
      ${os ? `<span class="fromos"><input type="checkbox" data-os="${esc(p.name)}"${cur && cur.provided_by === "os" ? " checked" : ""}> from the OS packages</span>` : ""}
    </label>`;
  }).join("");
  $("#editor").hidden = false;
  $("#editor").scrollIntoView({ behavior: "smooth", block: "start" });
}

function readEditor() {
  const comps = {};
  $("#editor-grid").querySelectorAll("select[data-p]").forEach((sel) => {
    if (!sel.value) return;
    const p = sel.dataset.p;
    const box = $("#editor-grid").querySelector(`input[data-os="${p}"]`);
    comps[p] = { cycle: sel.value, provided_by: OS.has(p) ? "os" : box && box.checked ? "os" : "self" };
  });
  return comps;
}

const customStacks = {};

function saveCustomStack(name, comps) {
  // Write the stack into the in-tab graph so the "why" queries can use it
  q(`MATCH (s:Stack {name: $s}) DETACH DELETE s`, { s: name });
  q(`CREATE (:Stack {name: $s, description: 'built in the browser'})`, { s: name });
  q(`UNWIND $c AS c MATCH (s:Stack {name: $s}), (r:Release {name: c.rel}) CREATE (s)-[:USES {provided_by: c.by}]->(r)`,
    { s: name, c: Object.entries(comps).map(([p, c]) => ({ rel: `${p}-${c.cycle}`, by: c.provided_by })) });
  customStacks[name] = comps;
}

function stepLabel(st) {
  const prods = [...new Set(st.moves.filter((m) => !m.lockstep).map((m) => short(R.get(m.to).product)))];
  if (st.action === "os-upgrade") return short(R.get(st.moves[0].to).product);
  if (prods.length > 1 && !st.lockstep) return `${prods.length} libs`;  // independent bumps merged into one deploy
  return prods[0] + (prods.length > 1 ? " +" : "");
}

function renderChart() {
  const { states, steps, rows: order } = view;
  $("#chart-title").textContent = `Plan for ${view.stack}`;
  $("#chart-goal").textContent = (view.goal ? `Goal: ${view.goal}. ${steps.length} deploys; every column is a stack; each pair a step changes is declared compatible by the packages, or the step is flagged. ` : "") + (view.how || "");
  const el = $("#chart");
  const dense = states.length > 12;  // long plans: narrower columns, so 17 deploys fit at 1280 px
  el.classList.toggle("dense", dense);
  el.style.gridTemplateColumns = `max-content repeat(${states.length}, minmax(${dense ? 50 : 64}px, max-content))`;
  let html = `<div class="rowlabel corner"></div>`;
  html += `<div class="hdr ${view.sel === 0 ? "sel" : ""}" data-col="0"><b>Now</b>today</div>`;
  steps.forEach((st, i) => {
    html += `<div class="hdr ${view.sel === i + 1 ? "sel" : ""}" data-col="${i + 1}" title="${esc(st.summary)}"><b>${st.n}</b>${esc(stepLabel(st))}${badges(st, "<br>")}</div>`;
  });
  order.forEach((p, ri) => {
    const prod = P.get(p);
    html += `<div class="rowlabel" title="${esc(prod.title)}">${esc(short(p))}${view.provided[p] === "os" ? `<span class="os">from OS</span>` : ""}</div>`;
    states.forEach((s, ci) => {
      const prev = ci > 0 ? states[ci - 1] : null;
      const st = ci > 0 ? steps[ci - 1] : null;
      let chip = "";
      let lockCls = "";
      if (p in s) {
        const r = R.get(s[p]);
        const moved = prev && prev[p] !== s[p];
        const cls = ["chip", statusClass(s, p)];
        if (moved) cls.push("moved");
        else if (prev) cls.push("same");
        chip = `<span class="${cls.join(" ")}" title="${esc(r.title + " " + r.cycle + (effEol(s, p) ? ", end of life " + effEol(s, p) : ""))}">${esc(r.cycle)}</span>`;
      } else if (prev && p in prev) {
        chip = `<span class="chip none gone">${esc(R.get(prev[p]).cycle)}</span>`;
      }
      if (st && st.lockstep) {
        const movedRows = order.map((q2, k) => ((q2 in s && prev[q2] !== s[q2]) || (q2 in prev && !(q2 in s)) ? k : -1)).filter((k) => k >= 0);
        const lo = Math.min(...movedRows), hi = Math.max(...movedRows);
        if (ri >= lo && ri <= hi) lockCls = ` lock${ri === lo ? " lock-start" : ""}${ri === hi ? " lock-end" : ""}`;
      }
      html += `<div class="cell${view.sel === ci ? " selcol" : ""}${lockCls}" data-col="${ci}">${chip}</div>`;
    });
  });
  el.innerHTML = html;
  el.querySelectorAll("[data-col]").forEach((c) => c.addEventListener("click", () => {
    view.sel = +c.dataset.col; renderChart(); renderDetail();
    // the details open below the chart: bring them into view
    $("#detail").scrollIntoView({ behavior: "smooth", block: "start" });
  }));
  // Keep the selected column in view on long plans (horizontal scroll only)
  const selHdr = el.querySelector(".hdr.sel"), box = el.parentElement;
  const hint = $("#chart-more");
  if (hint) hint.hidden = !(box && box.scrollWidth > box.clientWidth + 4);
  if (selHdr && box) {
    const left = selHdr.offsetLeft - box.clientWidth / 2 + selHdr.offsetWidth / 2;
    if (selHdr.offsetLeft < box.scrollLeft || selHdr.offsetLeft + selHdr.offsetWidth > box.scrollLeft + box.clientWidth) box.scrollLeft = Math.max(0, left);
  }
}

// Flags a step can carry; none of them is "safe"
function badges(st, sep) {
  const b = [];
  if (st.resolver === "blocked") b.push(`<span class="testbadge" title="uv can't install this step with the project's other pins">BLOCKED</span>`);
  if (st.lockstep) b.push(`<span class="lockbadge" title="several components change in one deploy">LOCKSTEP</span>`);
  if (st.breaking) b.push(`<span class="testbadge" title="crosses a release that changes an API: your code may have to change">BREAKING</span>`);
  if (st.major) b.push(`<span class="testbadge" title="a new major version with no migration notes in the graph">MAJOR</span>`);
  // one vocabulary with the CLI (lockstep/cli.py _tags): TEST, with its reasons
  const tests = st.outside_test || [];
  const test = [st.untested && "an undeclared pair",
                tests.some((t) => !t.includes("(set aside)") && !t.includes("(lock file)")) && "pins outside the graph",
                tests.some((t) => t.includes("(set aside)")) && "set-aside pins",
                tests.some((t) => t.includes("(lock file)")) && "a lock-file package"].filter(Boolean);
  if (test.length) b.push(`<span class="testbadge" title="relies on support nobody declared: ${test.join(", ")}">TEST</span>`);
  if (st.unverified) b.push(`<span class="testbadge" title="moves a version older than the graph covers">UNVERIFIED</span>`);
  return b.map((x) => sep + x).join("");
}

// The step against the project's own pins: computed by `lockstep plan` (PyPI metadata and uv), saved on the Step node
function pinsBox(st) {
  if (st.inTab) {
    return `<div class="proof"><span class="k">Your own pins</span><p class="small muted">Planned from the graph alone. ` +
      `The CLI also checks each step against the project's whole pin file: pins outside the graph, by their own PyPI ` +
      `metadata, and an independent resolver (<code>uv pip compile</code>). Run <code>lockstep plan</code>.</p></div>`;
  }
  if (!st.resolver_detail) return "";
  const li = (xs, cls) => xs.map((x) => `<li${cls ? ` class="${cls}"` : ""}>${esc(x)}</li>`).join("");
  return `<div class="proof"><span class="k">Your own pins</span><ul>` +
    ((st.edits || []).length ? `<li>Pin: <code>${(st.edits || []).map(esc).join(", ")}</code></li>` : "") +
    (st.bumps.length ? li(st.bumps.map((b) => "Raised in this deploy: " + b)) : "") +
    li(st.outside_test.map((t) => "Test: " + t), "untested") +
    li(st.unchecked_pins.map((u) => "Not checked: " + u)) +
    `<li${st.resolver === "blocked" ? ` class="untested"` : ""}>Resolver: ${esc(st.resolver_detail)}</li></ul></div>`;
}

function parseBody(body) {
  const out = { why: [], safe: [] };
  let cur = null;
  for (const line of String(body || "").split("\n")) {
    if (line.startsWith("Why now")) cur = out.why;
    else if (line.startsWith("Safe because") || line.startsWith("Declared compatible")) cur = out.safe;
    else if (line.startsWith("- ") && cur) cur.push(line.slice(2));
    else if (line.trim()) cur = null; // a section this view shows from its own fields
  }
  return out;
}

const evTag = (t) => t.replace(/\(([^()]*?)\)\.?$/, (m, ev) => /^(classifier|wheel|engines|django-docs|requires_python|requires_dist|runs today|readme-matrix|issue-tracker|changelog|import-check)$/.test(ev) ? `<span class="ev">${esc(ev)}</span>` : esc(m));

const PROOF = `UNWIND $state AS name
MATCH (a:Release {name: name})-[req:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release)
WHERE b.name IN $state
OPTIONAL MATCH (a)-[c:COMPATIBLE_WITH]->(b)
OPTIONAL MATCH (a)-[u:UNDECLARED]->(b)
RETURN a.name AS release, b.name AS depends_on, c IS NOT NULL AS edge,
       CASE WHEN c IS NOT NULL THEN c.evidence WHEN u IS NOT NULL THEN 'undeclared: test it' ELSE 'runs today' END AS evidence
ORDER BY edge, release`;

function proofTable(state) {
  const res = q(PROOF, { state: Object.values(state) });
  const holds = res.rows.filter((r) => r.edge).length;
  const undeclared = res.rows.filter((r) => !r.edge && r.evidence.startsWith("undeclared")).length;
  const tolerated = res.rows.length - holds - undeclared;
  let html = `<p><b>${holds}</b> of ${res.rows.length} requirement edges are met by a <code>COMPATIBLE_WITH</code> edge` +
    (tolerated ? `; ${tolerated} pair${tolerated > 1 ? "s" : ""} the graph cannot vouch for already run together today` : "") +
    (undeclared ? `; <b class="untested">${undeclared} pair${undeclared > 1 ? "s" : ""} rely on an <code>UNDECLARED</code> edge: test this step</b>` : "") +
    ` <span class="muted small">(${res.elapsed_ms.toFixed(1)} ms in Relate)</span></p>`;
  html += `<details><summary class="small">the Cypher, and every edge it checked</summary><pre>${esc(PROOF)}</pre>${table(res)}</details>`;
  return html;
}

function renderDetail() {
  const el = $("#detail");
  const ci = view.sel;
  const state = view.states[ci];
  if (ci === 0) {
    const dead = view.rows.filter((p) => p in state && statusClass(state, p) === "dead");
    const soon = view.rows.filter((p) => p in state && statusClass(state, p) === "soon");
    el.innerHTML = `<h3>${esc(view.stack)} today</h3>
      <p>${dead.length} component${dead.length === 1 ? " is" : "s are"} past end of life${dead.length ? ": " + dead.map((p) => esc(R.get(state[p]).title + " " + R.get(state[p]).cycle)).join(", ") : ""}.
      ${soon.length ? soon.length + " more reach end of life before the goal date." : ""}
      Click a numbered column to see why that step comes where it does.</p>
      <div class="proof"><span class="k">Is today's stack consistent?</span>${proofTable(state)}</div>`;
    return;
  }
  const st = view.steps[ci - 1];
  const body = parseBody(st.body);
  const because = st.because || rows(`MATCH (:Step {name: $n})-[b:BECAUSE]->(r:Release) RETURN r.name AS release, b.reason AS reason, b.source AS source`, { n: st.name });
  el.innerHTML = `<h3>Step ${st.n}${badges(st, " ")} · ${esc(st.summary)}</h3>
    <div class="cols">
      <div><span class="k">Why now</span><ul>${body.why.map((w) => `<li>${evTag(w)}</li>`).join("")}</ul></div>
      <div><span class="k">Declared compatible</span><ul>${body.safe.map((w) => `<li>${evTag(w)}</li>`).join("")}</ul></div>
    </div>
    ${because.length ? `<div class="proof"><span class="k">${st.name ? "BECAUSE edges in the graph" : "Because"}</span><ul>${because.map((b) =>
      `<li><code>${esc(b.release)}</code>: ${esc(b.reason)}${b.source ? ` <a href="${esc(b.source)}" target="_blank" rel="noopener">source</a>` : ""}</li>`).join("")}</ul></div>` : ""}
    ${pinsBox(st)}
    <div class="proof"><span class="k">The graph behind this step</span><div class="movechips" id="move-chips"></div>${LEGEND}<div class="gwrap" id="step-graph"></div>
      <details><summary class="small">the Cypher behind the drawing</summary><pre>${esc(STEP_EDGES)}\n\n${esc(GHOST_EDGES)}\n\n${esc(STEP_SHIPS)}</pre></details></div>
    <div class="proof"><span class="k">Is every pair in the stack after this step declared compatible?</span>${proofTable(state)}</div>`;
  drawStepGraph(st, view.states[ci - 1], state, because);
}

const KIND_COL = { os: 1, runtime: 2, database: 2, framework: 3, library: 4, tool: 4 };
const STEP_EDGES = `UNWIND $state AS an
MATCH (a:Release {name: an})-[req:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release)
WHERE b.name IN $state AND (a.name IN $moved OR b.name IN $moved)
OPTIONAL MATCH (a)-[c:COMPATIBLE_WITH]->(b)
OPTIONAL MATCH (a)-[u:UNDECLARED]->(b)
RETURN a.name AS a, b.name AS b, c.evidence AS evidence, u IS NOT NULL AS undeclared, req.spec AS spec`;
const GHOST_EDGES = `UNWIND $ghosts AS g
MATCH (a:Release {name: g})-[req:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release)
WHERE b.name IN $context AND NOT (a)-[:COMPATIBLE_WITH]->(b)
RETURN a.name AS a, b.name AS b, req.spec AS spec
UNION
UNWIND $ghosts AS g
MATCH (a:Release)-[req:REQUIRES]->(:Product)<-[:RELEASE_OF]-(b:Release {name: g})
WHERE a.name IN $context AND NOT (a)-[:COMPATIBLE_WITH]->(b)
RETURN a.name AS a, b.name AS b, req.spec AS spec`;
const STEP_SHIPS = `MATCH (os:Release)-[:SHIPS]->(x:Release)
WHERE os.name IN $state AND x.name IN $state AND (os.name IN $moved OR x.name IN $moved)
RETURN os.name AS os, x.name AS x`;

function relLabel(name) { const r = R.get(name); return r ? `${short(r.product)} ${r.cycle}` : name; }

// A deploy that upgrades several unrelated libraries (merged by the planner) is drawn one move at a time: all of them
// at once bury the reasons. The default is a bridge (a move that stops short of a later release), else the first.
const moveChoice = new Map();  // step key -> product drawn, or "*" for all
function pickMoves(st, because, key) {
  const chips = document.getElementById("move-chips");
  const merged = st.moves.length > 1 && st.action === "upgrade" && !st.lockstep;
  if (!merged) { if (chips) chips.innerHTML = ""; return { moves: st.moves, because }; }
  const prodOf = (n) => R.get(n)?.product;
  // a bridge: the package moves again later in the plan (DRF 3.15.1, then 3.17), so this release is a stop on the way
  const later = new Set(view.steps.filter((s) => s.n > st.n).flatMap((s) => s.moves.map((m) => prodOf(m.to))));
  const bridge = st.moves.find((m) => later.has(prodOf(m.to)));
  const chosen = moveChoice.get(key) || prodOf((bridge || st.moves[0]).to);
  if (chips) {
    chips.innerHTML = `<span class="small">This deploy upgrades ${st.moves.length} libraries; draw:</span> ` +
      st.moves.map((m) => `<button type="button" class="mchip${prodOf(m.to) === chosen ? " on" : ""}" data-p="${esc(prodOf(m.to))}">${esc(relLabel(m.to))}</button>`).join("") +
      `<button type="button" class="mchip${chosen === "*" ? " on" : ""}" data-p="*">all</button>`;
    chips.querySelectorAll(".mchip").forEach((b) => b.addEventListener("click", () => {
      moveChoice.set(key, b.dataset.p);
      drawStepGraph(st, null, LAST_AFTER, because);
    }));
  }
  if (chosen === "*") return { moves: st.moves, because };
  const moves = st.moves.filter((m) => prodOf(m.to) === chosen);
  const title = P.get(chosen)?.title || chosen;
  return { moves, because: because.filter((b) => prodOf(b.release) === chosen || (b.reason || "").includes(title)) };
}
let LAST_AFTER = null;

function drawStepGraph(st, before, after, allBecause) {
  // Columns: the plan's Step -> what moves in -> what it runs with -> what was ruled out
  const box = document.getElementById("step-graph");
  if (!box) return;
  LAST_AFTER = after;
  const { moves, because } = pickMoves(st, allBecause, `${view.stack}:${st.n}`);
  const state = Object.values(after);
  const moved = moves.map((m) => m.to);
  const movedOut = moves.map((m) => m.from);
  const ghosts = [...new Set([...movedOut, ...because.map((b) => b.release)].filter((n) => !state.includes(n) && R.has(n)))];
  const edgesQ = rows(STEP_EDGES, { state, moved });
  const shipsQ = rows(STEP_SHIPS, { state, moved });
  const ghostQ = ghosts.length ? rows(GHOST_EDGES, { ghosts, context: [...state, ...ghosts] }) : [];
  const startVals = new Set(Object.values(view.states[0]));
  const col = (n) => (moved.includes(n) ? 2 : ghosts.includes(n) ? 4 : 3);
  const used = new Set(moved);
  const edges = [];
  const stepId = "step:" + st.n;
  for (const m of moved) edges.push({ from: stepId, to: m, cls: "because", title: "MOVES" });
  for (const e of edgesQ) {
    used.add(e.a); used.add(e.b);
    const tolerated = !e.evidence && !e.undeclared && startVals.has(e.a) && startVals.has(e.b);
    const cls = e.evidence ? "ok" : e.undeclared ? "test" : tolerated ? "tolerated" : "bad";
    edges.push({ from: e.a, to: e.b, cls, label: cls === "test" ? "undeclared" : cls === "bad" ? "not supported" : "",
                 title: `${relLabel(e.a)} REQUIRES ${e.spec}: ${e.evidence || (e.undeclared ? "undeclared" : tolerated ? "runs today" : "not met")}` });
  }
  for (const e of shipsQ) { used.add(e.os); used.add(e.x); edges.push({ from: e.os, to: e.x, cls: "ships", title: "SHIPS" }); }
  for (const e of ghostQ) {
    // only failures that explain this step: something it moves out of, or a release it did not choose
    if (!(ghosts.includes(e.a) || ghosts.includes(e.b))) continue;
    if (startVals.has(e.a) && startVals.has(e.b)) continue; // they run together today
    used.add(e.a); used.add(e.b);
    edges.push({ from: e.a, to: e.b, cls: "bad", label: "not supported", title: `${relLabel(e.a)} REQUIRES ${e.spec}` });
  }
  const order = { os: 0, runtime: 1, database: 2, framework: 3, library: 4, tool: 5 };
  const nodes = [{ id: stepId, label: `Step ${st.n}`, sub: st.lockstep ? "lockstep" : st.untested ? "TEST" : "MOVES", col: 1, cls: "step", colCaption: "plan", optional: true }];
  const caps = { 2: "moves in", 3: "runs with", 4: "ruled out" };
  [...used].filter((n) => R.has(n)).sort((a, b) => (order[R.get(a).kind] ?? 9) - (order[R.get(b).kind] ?? 9) || a.localeCompare(b)).forEach((n) => {
    const c = col(n);
    const out = movedOut.includes(n);
    const cls = c === 2 ? "target" : c === 4 ? "ghost" : statusClass(after, R.get(n).product);
    const sub = c === 4 ? (out ? "moves out" : startVals.has(n) || state.includes(n) ? "" : "not chosen / later") : "";
    nodes.push({ id: n, label: relLabel(n), sub, col: c, cls, colCaption: caps[c], title: n });
  });
  drawGraph(box, { nodes, edges, title: `Step ${st.n}` });
}

// ------------------------------------------------------------------ why

const WHY = `MATCH (t:Release {name: $target})-[req:REQUIRES]->(p:Product)
MATCH (s:Stack {name: $stack})-[u:USES]->(cur:Release)-[:RELEASE_OF]->(p)
OPTIONAL MATCH (t)-[ok:COMPATIBLE_WITH]->(cur)
OPTIONAL MATCH (t)-[:COMPATIBLE_WITH]->(alt:Release)-[:RELEASE_OF]->(p)
WITH t, req, p, u, cur, ok, alt ORDER BY alt.released
WITH t, req, p, u, cur, ok, collect(alt.cycle) AS works_with
RETURN p.name AS product, p.title AS title, cur.name AS current, u.provided_by AS provided_by,
       ok IS NOT NULL AS satisfied, req.spec AS requires, req.evidence AS evidence, req.source AS source, works_with
ORDER BY satisfied, product`;
const WHY_OS = `MATCH (t:Release {name: $target})-[:COMPATIBLE_WITH]->(alt:Release {product: $product})
MATCH (os:Release)-[sh:SHIPS]->(alt)
MATCH (s:Stack {name: $stack})-[:USES]->(cur_os:Release)
WHERE cur_os.product = os.product AND os.released >= cur_os.released
RETURN os.name AS os_release, alt.name AS ships, sh.package AS package, cur_os.name AS stack_os
ORDER BY os.released LIMIT 1`;
const DEPENDENTS = `MATCH (s:Stack {name: $stack})-[:USES]->(a:Release)-[req:REQUIRES]->(:Product {name: $product})
OPTIONAL MATCH (a)-[ok:COMPATIBLE_WITH]->(:Release {name: $target})
RETURN a.name AS release, ok IS NOT NULL AS still_ok, req.spec AS requires, req.evidence AS evidence
ORDER BY still_ok, release`;
const SHIPPED_BY = `MATCH (s:Stack {name: $stack})-[u:USES {provided_by: 'os'}]->(:Release)-[:RELEASE_OF]->(p:Product)<-[:RELEASE_OF]-(t:Release {name: $target})
MATCH (s)-[:USES]->(cur_os:Release)-[:SHIPS]->(:Release)-[:RELEASE_OF]->(p)
OPTIONAL MATCH (os:Release)-[sh:SHIPS]->(t) WHERE os.product = cur_os.product
RETURN cur_os.name AS stack_os, os.name AS os_release, sh.package AS package ORDER BY os.released`;

function fillWhyProducts() {
  const sel = $("#why-product");
  const uses = rows(`MATCH (s:Stack {name: $s})-[:USES]->(r:Release)-[:RELEASE_OF]->(p:Product)
                     RETURN p.name AS name, p.title AS title, p.kind AS kind ORDER BY p.kind, p.name`, { s: view.stack });
  sel.innerHTML = uses.filter((u) => !OS.has(u.name)).map((u) => `<option value="${esc(u.name)}">${esc(u.title)}</option>`).join("");
  sel.value = uses.some((u) => u.name === "django") ? "django" : uses[0]?.name;
  fillWhyReleases();
  $("#why-out").innerHTML = "";
}
function fillWhyReleases() {
  const p = $("#why-product").value;
  const cur = rows(`MATCH (s:Stack {name: $s})-[:USES]->(r:Release {product: $p}) RETURN r.released AS released, r.cycle AS cycle`, { s: view.stack, p })[0];
  const rels = rows(`MATCH (r:Release {product: $p}) RETURN r.name AS name, r.cycle AS cycle, r.lts AS lts, toString(r.eol) AS eol ORDER BY r.released, r.cycle`, { p });
  const idx = rels.findIndex((r) => r.cycle === cur?.cycle);
  const later = rels.slice(idx + 1);
  $("#why-release").innerHTML = later.map((r) => `<option value="${esc(r.name)}">${esc(r.cycle)}${r.lts ? " LTS" : ""}${r.eol ? " (EOL " + r.eol + ")" : ""}</option>`).join("");
  const pick = later.filter((r) => r.lts).pop() || later[later.length - 1];
  if (pick) $("#why-release").value = pick.name;
}

function node(text, cls = "") { return `<span class="node ${cls}">${esc(text)}</span>`; }
function edge(text) { return `<span class="edge">${esc(text)}</span>`; }

function runWhy() {
  const target = $("#why-release").value;
  if (!target) return;
  const product = R.get(target).product;
  const t0 = performance.now();
  const cons = rows(WHY, { stack: view.stack, target });
  const deps = rows(DEPENDENTS, { stack: view.stack, product, target });
  const shipped = rows(SHIPPED_BY, { stack: view.stack, target });
  const ms = performance.now() - t0;
  const lines = [];
  for (const c of cons) {
    let line = node(target, "target") + edge(`REQUIRES ${c.requires}`) + node(c.title) + ` <span class="muted">you run</span> ` +
      node(c.current, c.satisfied ? "good" : "bad");
    if (!c.satisfied && c.provided_by === "os") {
      const r = rows(WHY_OS, { stack: view.stack, target, product: c.product })[0];
      if (r) line += ` <span class="muted">which comes from</span> ${node(r.stack_os, "bad")} <span class="muted">· first fix:</span> ${node(r.os_release, "good")}${edge("SHIPS")}${node(r.ships, "good")}`;
    } else if (!c.satisfied && c.works_with.length) {
      line += ` <span class="muted">· works with ${esc(c.title)} ${esc(c.works_with.join(", "))}</span>`;
    }
    line += ` <span class="ev">${esc(c.evidence)}</span>` + (c.source ? ` <a class="small" href="${esc(c.source)}" target="_blank" rel="noopener">source</a>` : "");
    lines.push(line);
  }
  for (const d of deps) {
    if (d.still_ok) continue;
    lines.push(node(d.release, "bad") + edge(`REQUIRES ${d.requires}`) + node(target, "target") + ` <span class="muted">✗ would break</span> <span class="ev">${esc(d.evidence)}</span>`);
  }
  const sb = shipped.find((s) => s.os_release);
  if (shipped.length && !shipped.some((s) => s.os_release === s.stack_os)) {
    lines.push(sb ? node(shipped[0].stack_os, "bad") + ` <span class="muted">does not ship it ·</span> ` + node(sb.os_release, "good") + edge("SHIPS") + node(target, "target")
                  : node(shipped[0].stack_os, "bad") + ` <span class="muted">no release of this OS ships it</span>`);
  }
  const blocked = cons.some((c) => !c.satisfied) || deps.some((d) => !d.still_ok) || (shipped.length && !shipped.some((s) => s.os_release === s.stack_os));
  $("#why-out").innerHTML = `<div class="verdict ${blocked ? "blocked" : "free"}">${esc(R.get(target).title + " " + R.get(target).cycle)} is ${blocked ? "blocked" : "not blocked"} on ${esc(view.stack)}
      <span class="muted small">(${ms.toFixed(1)} ms, ${3 + cons.filter((c) => !c.satisfied && c.provided_by === "os").length} Cypher queries in this tab)</span></div>
    <div class="path">${lines.map((l) => `<div class="path-row">${l}</div>`).join("") || `<p class="muted">It declares no constraints against this stack.</p>`}</div>
    ${LEGEND}<div class="gwrap" id="why-graph"></div>
    <details><summary class="small">the Cypher</summary><pre class="small">${esc(WHY)}\n\n${esc(DEPENDENTS)}</pre></details>`;
  // the same answer, drawn: depends on it -> target -> what it needs (yours, and what would work) -> OS releases
  const nodes = [{ id: target, label: relLabel(target), sub: "asked about", col: 1, cls: "target", colCaption: "target" }];
  const edges = [];
  const have = new Set([target]);
  const add = (id, col, cls, sub, cap) => { if (!have.has(id)) { have.add(id); nodes.push({ id, label: relLabel(id), sub, col, cls, colCaption: cap }); } };
  for (const c of cons) {
    add(c.current, 2, c.satisfied ? "ok" : "bad", "you run", "it needs");
    edges.push({ from: target, to: c.current, cls: c.satisfied ? "ok" : "bad", label: c.satisfied ? "" : "not met", title: c.requires });
    if (!c.satisfied && c.provided_by === "os") {
      const r = rows(WHY_OS, { stack: view.stack, target, product: c.product })[0];
      if (r) {
        add(r.stack_os, 3, "bad", "you run", "OS");
        edges.push({ from: r.stack_os, to: c.current, cls: "ships", title: "SHIPS" });
        add(r.ships, 2, "ok", "would work", "it needs");
        edges.push({ from: target, to: r.ships, cls: "ok", title: "COMPATIBLE_WITH" });
        add(r.os_release, 3, "ok", "first fix", "OS");
        edges.push({ from: r.os_release, to: r.ships, cls: "ships", title: "SHIPS" });
      }
    }
  }
  for (const d of deps) {
    if (d.still_ok) continue;
    add(d.release, 0, "bad", "would break", "depends on it");
    edges.push({ from: d.release, to: target, cls: "bad", label: "not met", title: d.requires });
  }
  const shipFix = shipped.find((s) => s.os_release);
  if (shipped.length && !shipped.some((s) => s.os_release === s.stack_os)) {
    add(shipped[0].stack_os, 2, "bad", "you run", "it needs");
    if (shipFix) { add(shipFix.os_release, 2, "ok", "ships it", "it needs"); edges.push({ from: shipFix.os_release, to: target, cls: "ships", title: "SHIPS" }); }
  }
  drawGraph(document.getElementById("why-graph"), { nodes, edges, title: "why" });
}

// ------------------------------------------------------------------ console

const SAMPLES = [
  ["What does Django 5.2 require?", `MATCH (d:Release {name: 'django-5.2'})-[r:REQUIRES]->(p:Product)
RETURN p.name AS product, r.spec AS requires, r.evidence AS evidence, r.source AS source`],
  ["Which OS ships which Python?", `MATCH (os:Release)-[s:SHIPS]->(py:Release {product: 'python'})
WITH os, s, py ORDER BY os.released
RETURN os.name AS os, py.cycle AS python, s.package AS package`],
  ["Which DRF release bridges Django 3.2 and 4.2?", `MATCH (:Release {name: 'django-3.2'})<-[:COMPATIBLE_WITH]-(r:Release {product: 'djangorestframework'})
      -[:COMPATIBLE_WITH]->(:Release {name: 'django-4.2'})
RETURN r.name AS bridge, r.latest AS latest_patch, r.registry_source AS source`],
  ["Packages with no CPython 3.12 wheel", `MATCH (r:Release)-[req:REQUIRES {evidence: 'wheel'}]->(:Product {name: 'python'})
WHERE NOT (r)-[:COMPATIBLE_WITH]->(:Release {name: 'python-3.12'})
RETURN r.name AS release, req.spec AS supports
ORDER BY release`],
  ["Lockstep traps in the whole graph", `MATCH (a:Release)-[:NEXT]->(b:Release)
MATCH (p:Product {name: a.product})
MATCH (lib:Product)<-[:RELEASE_OF]-(:Release)-[:REQUIRES]->(p)
WITH DISTINCT a, b, lib
WHERE EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(a) }
  AND EXISTS { MATCH (lib)<-[:RELEASE_OF]-(:Release)-[:COMPATIBLE_WITH]->(b) }
  AND NOT EXISTS { MATCH (a)<-[:COMPATIBLE_WITH]-(r:Release)-[:COMPATIBLE_WITH]->(b) WHERE r.product = lib.name }
RETURN a.product AS product, a.cycle AS from, b.cycle AS to, lib.name AS library
ORDER BY product, from, library`],
  ["Why does priya-shop's DRF step stop at 3.15.1?", `MATCH (s:Step)-[m:MOVES]->(:Release {name: 'djangorestframework-3.15.1'})
MATCH (s)-[b:BECAUSE]->(r:Release)
RETURN s.name AS step, r.name AS because_of, b.reason AS reason, b.source AS source`],
  ["Supported today, per product", `MATCH (r:Release)-[:RELEASE_OF]->(p:Product)
WHERE r.eol IS NOT NULL AND r.eol > date()
RETURN p.title AS product, collect(r.cycle) AS supported_release_lines
ORDER BY product`],
];

function table(res) {
  if (!res.rows.length) return `<p class="muted">(no rows)</p>`;
  const cols = res.columns;
  const fmt = (v) => (v === null || v === undefined ? `<span class="muted">null</span>` : typeof v === "object" ? esc(JSON.stringify(v)) : esc(v));
  return `<table><thead><tr>${cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>${res.rows
    .map((r) => `<tr>${cols.map((c) => `<td>${fmt(r[c])}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
}

function runConsole() {
  const text = $("#cypher").value;
  try {
    const res = q(text);
    $("#run-meta").textContent = `${res.rows.length} row${res.rows.length === 1 ? "" : "s"} · ${res.elapsed_ms.toFixed(1)} ms in Relate`;
    $("#result").innerHTML = table(res);
  } catch (e) {
    $("#run-meta").textContent = "";
    $("#result").innerHTML = `<div class="err">${esc(e.message)}</div>`;
  }
}

// ------------------------------------------------------------------ boot

async function main() {
  const setStatus = (t) => { $("#engine-text").textContent = t; };
  try {
    const stats = await loadGraphIntoRelate(setStatus);
    for (const r of rows(`MATCH (r:Release)-[:RELEASE_OF]->(p:Product)
                          RETURN r.name AS name, r.product AS product, r.cycle AS cycle, toString(r.eol) AS eol,
                                 p.title AS title, p.kind AS kind, r.latest AS latest`)) R.set(r.name, r);
    for (const p of rows(`MATCH (p:Product) RETURN p.name AS name, p.title AS title, p.kind AS kind`)) P.set(p.name, p);
    const compat = rows(`MATCH ()-[c:COMPATIBLE_WITH]->() RETURN count(c) AS n`)[0].n;
    $("#engine-dot").classList.add("ready");
    // say plainly that the tab holds a subset of the graph (8,893 edges here against the video's 64,095 read as a contradiction)
    const of = (n, all) => (all ? `${n.toLocaleString()} of ${all.toLocaleString()}` : n.toLocaleString());
    const F = stats.full || {};
    setStatus(`Relate · WebAssembly · a subset of the graph, loaded in ${(stats.ms / 1000).toFixed(1)} s: ${of(P.size, F.products)} products, ` +
              `${of(R.size, F.releases)} releases, ${of(compat, F.compat)} compatibility edges (the core products and the example stacks, so it opens fast; the CLI and MCP use the whole graph)`);
    const stacks = rows(`MATCH (s:Stack) RETURN s.name AS name, s.description AS description ORDER BY name DESC`);
    const tabs = $("#stack-tabs");
    tabs.innerHTML = stacks.map((s) => `<button role="tab" data-s="${esc(s.name)}" title="${esc(s.description)}">${esc(s.name)}</button>`).join("");
    const select = (name) => {
      tabs.querySelectorAll("button").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.s === name)));
      if (customStacks[name]) planHere(name, customStacks[name], $("#goal").value || "2027-12-01");
      else loadStack(name);
    };
    tabs.querySelectorAll("button").forEach((b) => b.addEventListener("click", () => select(b.dataset.s)));
    const wanted = new URLSearchParams(location.search).get("stack");
    select(stacks.some((s) => s.name === wanted) ? wanted : stacks[0].name);
    $("#replan").addEventListener("click", () => {
      const until = $("#goal").value;
      if (!until) return;
      const comps = customStacks[view.stack] || (() => {
        const { state, provided, pinned } = stackStart(view.stack);
        return Object.fromEntries(Object.entries(state).map(([p, r]) => [p, { cycle: R.get(r).cycle, provided_by: provided[p], ...(pinned[p] ? { pinned: pinned[p] } : {}) }]));
      })();
      $("#chart-goal").textContent = "Planning in this tab…";
      setTimeout(() => planHere(view.stack, comps, until), 20);
    });
    $("#edit").addEventListener("click", openEditor);
    $("#editor-cancel").addEventListener("click", () => { $("#editor").hidden = true; });
    $("#editor-plan").addEventListener("click", () => {
      const comps = readEditor();
      if (!Object.keys(comps).length) return;
      const name = "my-stack";
      saveCustomStack(name, comps);
      if (!tabs.querySelector(`[data-s="${name}"]`)) {
        tabs.insertAdjacentHTML("beforeend", `<button role="tab" data-s="${name}" title="built in the browser">${name}</button>`);
        tabs.querySelector(`[data-s="${name}"]`).addEventListener("click", () => select(name));
      }
      tabs.querySelectorAll("button").forEach((b) => b.setAttribute("aria-selected", String(b.dataset.s === name)));
      $("#editor").hidden = true;
      $("#chart-goal").textContent = "Planning in this tab…";
      setTimeout(() => planHere(name, comps, $("#goal").value || "2027-12-01"), 20);
      $(".chart-wrap").scrollIntoView({ behavior: "smooth", block: "start" });
    });
    $("#why-product").addEventListener("change", fillWhyReleases);
    $("#why-go").addEventListener("click", runWhy);
    $("#samples").innerHTML = SAMPLES.map(([label], i) => `<button data-i="${i}">${esc(label)}</button>`).join("");
    $("#samples").querySelectorAll("button").forEach((b) => b.addEventListener("click", () => { $("#cypher").value = SAMPLES[+b.dataset.i][1]; runConsole(); }));
    $("#cypher").value = SAMPLES[0][1];
    $("#run").addEventListener("click", runConsole);
    $("#cypher").addEventListener("keydown", (e) => { if ((e.metaKey || e.ctrlKey) && e.key === "Enter") runConsole(); });
    runConsole();
    const step = new URLSearchParams(location.search).get("step");
    if (step) { view.sel = Math.min(+step, view.steps.length); renderChart(); renderDetail(); }
    if (new URLSearchParams(location.search).has("why")) runWhy();
  } catch (e) {
    console.error(e);
    $("#engine-dot").classList.add("err");
    setStatus("Could not start Relate: " + e.message);
  }
}
main();
