// Lockstep planner, ported from lockstep/planner.py so the browser can plan any stack.
// It reads the same compatibility subgraph out of Relate (WebAssembly) with the same Cypher,
// and runs the same A* search. web/test/parity.mjs checks it against the Python planner.

const OS_PRODUCTS = ["ubuntu", "debian"];
const HOP = new Set(["ubuntu", "debian", "django"]);
const LTS_HOP_PRODUCTS = new Set(["django"]);
const LOCKSTEP_COST = 1.5;

export const SUBGRAPH = {
  replaced: `MATCH (a:Product)-[r:REPLACED_BY]->(b:Product) WHERE a.name IN $products
             RETURN a.name AS product, b.name AS replacement, r.note AS note, r.source AS source`,
  releases: `MATCH (r:Release)-[:RELEASE_OF]->(p:Product) WHERE p.name IN $products
             RETURN r.name AS name, p.name AS product, p.title AS title, p.kind AS kind, r.cycle AS cycle,
                    r.latest AS latest, toString(r.released) AS released, toString(r.eol) AS eol, r.lts AS lts,
                    r.eol_source AS eol_source`,
  compat: `MATCH (a:Release)-[c:COMPATIBLE_WITH]->(b:Release) WHERE a.product IN $products AND b.product IN $products
           RETURN a.name AS a, b.name AS b, c.evidence AS evidence, c.source AS source`,
  requires: `MATCH (a:Release)-[r:REQUIRES]->(p:Product) WHERE a.product IN $products AND p.name IN $products
             RETURN a.name AS a, p.name AS product, r.spec AS spec, r.evidence AS evidence, r.source AS source`,
  ships: `MATCH (os:Release)-[s:SHIPS]->(x:Release) WHERE os.product IN $products
          RETURN os.name AS os, x.name AS release, x.product AS product, s.package AS package, s.source AS source`,
  next: `MATCH (a:Release)-[:NEXT]->(b:Release) WHERE a.product IN $products RETURN a.name AS a, b.name AS b`,
};

export function cmpVersion(a, b) {
  const pa = String(a).split(".").map(Number), pb = String(b).split(".").map(Number);
  for (let i = 0; i < Math.max(pa.length, pb.length); i++) {
    const x = pa[i] ?? 0, y = pb[i] ?? 0;
    if (x !== y) return x < y ? -1 : 1;
  }
  return 0;
}

export function loadSubgraph(rows, products) {
  const replaced = {};
  for (const r of rows(SUBGRAPH.replaced, { products })) replaced[r.product] = r;
  products = [...new Set([...products, ...Object.values(replaced).map((r) => r.replacement)])].sort();
  const releases = {};
  for (const r of rows(SUBGRAPH.releases, { products })) releases[r.name] = r;
  const byProduct = {};
  for (const [name, r] of Object.entries(releases)) (byProduct[r.product] ||= []).push(name);
  for (const p of Object.keys(byProduct)) byProduct[p].sort((x, y) => cmpVersion(releases[x].cycle, releases[y].cycle));
  const compat = new Map();
  for (const r of rows(SUBGRAPH.compat, { products })) compat.set(r.a + "|" + r.b, r);
  const requires = {};
  for (const r of rows(SUBGRAPH.requires, { products })) (requires[r.a] ||= {})[r.product] = r;
  for (const a of Object.keys(requires)) requires[a] = Object.fromEntries(Object.entries(requires[a]).sort(([x], [y]) => (x < y ? -1 : x > y ? 1 : 0)));
  const ships = {}, shipInfo = new Map();
  for (const r of rows(SUBGRAPH.ships, { products })) {
    ((ships[r.os] ||= {})[r.product] ||= []).push(r.release);
    shipInfo.set(r.os + "|" + r.release, r);
  }
  const nextOf = {};
  for (const r of rows(SUBGRAPH.next, { products })) nextOf[r.a] = r.b;
  return { releases, byProduct, compat, requires, ships, shipInfo, nextOf, replaced };
}

// Binary heap ordered by [f, staleness, counter]
class Heap {
  constructor() { this.a = []; }
  less(x, y) { for (let i = 0; i < 3; i++) if (x[i] !== y[i]) return x[i] < y[i]; return false; }
  push(v) {
    const a = this.a; a.push(v);
    let i = a.length - 1;
    while (i > 0) { const p = (i - 1) >> 1; if (!this.less(a[i], a[p])) break; [a[i], a[p]] = [a[p], a[i]]; i = p; }
  }
  pop() {
    const a = this.a, top = a[0], last = a.pop();
    if (a.length) {
      a[0] = last; let i = 0;
      for (;;) {
        const l = 2 * i + 1, r = l + 1; let m = i;
        if (l < a.length && this.less(a[l], a[m])) m = l;
        if (r < a.length && this.less(a[r], a[m])) m = r;
        if (m === i) break;
        [a[i], a[m]] = [a[m], a[i]]; i = m;
      }
    }
    return top;
  }
  get size() { return this.a.length; }
}

const keyOf = (s) => Object.keys(s).sort().map((p) => p + "=" + s[p]).join(",");
// Python rebuilds every popped state from its sorted key; iterate in the same order
const sorted = (s) => Object.fromEntries(Object.keys(s).sort().map((p) => [p, s[p]]));
const unique = (xs) => [...new Set(xs)];

export class Planner {
  constructor(sub, stack, until, targets = {}, today = new Date().toISOString().slice(0, 10)) {
    this.sub = sub;
    this.stack = stack; // {name, components: {product: {cycle, provided_by}}}
    this.until = until;
    this.today = today;
    this.targets = targets;
    this.provided = {};
    for (const [p, c] of Object.entries(stack.components)) this.provided[p] = c.provided_by;
    this.osProduct = OS_PRODUCTS.find((p) => p in stack.components) || null;
    this.start = {};
    for (const p of Object.keys(stack.components).sort()) this.start[p] = `${p}-${stack.components[p].cycle}`;
    const missing = Object.values(this.start).filter((n) => !(n in sub.releases));
    if (missing.length) throw new Error("releases not in the graph: " + missing.join(", "));
    this.observed = new Set();
    for (const a of Object.values(this.start)) for (const b of Object.values(this.start)) if (a !== b) this.observed.add(a + "|" + b);
    // When no release of a product is supported until the goal date, aim for its longest-supported one
    this.bestEol = {};
    this.notes = [];
    for (const p of Object.keys(this.start).sort()) {
      const rels = sub.byProduct[p] || [];
      const eols = rels.map((r) => sub.releases[r].eol);
      if (eols.length && eols.every((e) => e && e <= until)) {
        const best = eols.reduce((m, e) => (e > m ? e : m));
        this.bestEol[p] = best;
        const r = sub.releases[rels.find((x) => sub.releases[x].eol === best)];
        this.notes.push(`No ${r.title} release is supported until ${until} yet; aiming for ${r.title} ${r.cycle}, supported until ${best}.`);
      }
    }
  }

  rel(n) { return this.sub.releases[n]; }
  product(n) { return this.sub.releases[n].product; }
  pairOk(a, b) { return this.sub.compat.has(a + "|" + b) || this.observed.has(a + "|" + b); }

  brokenEdges(state, touched = null) {
    const out = [];
    for (const [p, a] of Object.entries(state)) {
      for (const q of Object.keys(this.sub.requires[a] || {})) {
        const b = state[q];
        if (b === undefined) continue;
        if (touched && !touched.has(p) && !touched.has(q)) continue;
        if (!this.pairOk(a, b)) out.push([a, b]);
      }
    }
    return out;
  }

  shipsOk(state, track) {
    const osRel = this.osProduct ? state[this.osProduct] : null;
    if (!osRel || !track.has(this.osProduct)) return true;
    const shipped = this.sub.ships[osRel] || {};
    for (const [p, a] of Object.entries(state)) {
      if (this.provided[p] === "os" && !OS_PRODUCTS.includes(p) && !(shipped[p] || []).includes(a)) {
        if (osRel === this.start[this.osProduct] && a === this.start[p]) continue; // runs today
        return false;
      }
    }
    return true;
  }

  effectiveEol(state, p) {
    const eol = this.rel(state[p]).eol;
    if (!eol) return null;
    if (this.provided[p] === "os" && this.osProduct in state && !OS_PRODUCTS.includes(p)) {
      const osEol = this.rel(state[this.osProduct]).eol;
      if (osEol && osEol > eol) return osEol;
    }
    return eol;
  }

  unmet(state, products = null) {
    const out = [];
    for (const p of Object.keys(state)) {
      if (products && !products.has(p)) continue;
      const eol = this.effectiveEol(state, p);
      if (eol && eol <= this.until && (!(p in this.bestEol) || eol < this.bestEol[p])) out.push(p);
      else if (p in this.targets && cmpVersion(this.rel(state[p]).cycle, this.targets[p]) < 0) out.push(p);
      else if (p in this.sub.replaced) out.push(p);
    }
    return out;
  }

  heuristic(state, products) {
    const unmet = this.unmet(state, products);
    const osGroup = unmet.filter((p) => OS_PRODUCTS.includes(p) || this.provided[p] === "os");
    return unmet.filter((p) => !osGroup.includes(p)).length + (osGroup.length ? 1 : 0);
  }

  staleness(state) {
    let total = 0;
    for (const [p, a] of Object.entries(state)) {
      const rs = this.sub.byProduct[p] || [];
      const i = rs.indexOf(a);
      if (i < 0) continue;
      if (["library", "tool"].includes(this.rel(a).kind)) total += rs.length - 1 - i;
      else if (p in this.start && rs.includes(this.start[p])) total += i - rs.indexOf(this.start[p]);
    }
    return total;
  }

  tracks() {
    const products = Object.keys(this.start);
    const set = new Set(products);
    const adj = Object.fromEntries(products.map((p) => [p, new Set()]));
    const link = (p, q) => { adj[p].add(q); adj[q].add(p); };
    for (const p of products) {
      const rep = this.sub.replaced[p];
      for (const rel of this.sub.byProduct[p] || []) for (const q of Object.keys(this.sub.requires[rel] || {})) if (set.has(q)) link(p, q);
      if (rep) for (const rel of this.sub.byProduct[rep.replacement] || []) for (const q of Object.keys(this.sub.requires[rel] || {})) if (set.has(q)) link(p, q);
      if (this.provided[p] === "os" && this.osProduct) link(p, this.osProduct);
    }
    const order = [...products].sort((a, b) => (OS_PRODUCTS.includes(a) ? 0 : 1) - (OS_PRODUCTS.includes(b) ? 0 : 1) || (a < b ? -1 : a > b ? 1 : 0));
    const seen = new Set(), groups = [];
    for (const p of order) {
      if (seen.has(p)) continue;
      const group = new Set(), todo = [p];
      while (todo.length) {
        const x = todo.pop();
        if (group.has(x)) continue;
        group.add(x);
        for (const y of adj[x]) if (!group.has(y)) todo.push(y);
      }
      group.forEach((g) => seen.add(g));
      groups.push(group);
    }
    return groups;
  }

  later(p, a) {
    const rs = this.sub.byProduct[p] || [];
    const i = rs.indexOf(a);
    if (i < 0) return [];
    const later = rs.slice(i + 1);
    if (LTS_HOP_PRODUCTS.has(p)) {
      const out = [];
      for (const b of later) { out.push(b); if (this.rel(b).lts) break; }
      return out;
    }
    return later;
  }

  fits(state, p, b) {
    const trial = { ...state, [p]: b };
    return this.brokenEdges(trial, new Set([p])).length === 0;
  }

  candidates(state, p, a) {
    const later = this.later(p, a);
    if (!later.length) return [];
    if (LTS_HOP_PRODUCTS.has(p)) return later;
    const picks = [];
    const fitting = later.filter((b) => this.fits(state, p, b));
    if (fitting.length) {
      picks.push(fitting[fitting.length - 1]);
      if (!picks.includes(fitting[0])) picks.push(fitting[0]);
    }
    if (!picks.includes(later[later.length - 1])) picks.push(later[later.length - 1]);
    for (const b of later) {
      const eol = this.rel(b).eol;
      if (!eol || eol > this.until) { if (!picks.includes(b)) picks.push(b); break; }
    }
    return picks;
  }

  repair(state, fixed, track) {
    state = { ...state };
    fixed = new Set(fixed);
    const extra = [];
    for (let n = 0; n < track.size; n++) {
      const broken = this.brokenEdges(state, fixed);
      if (!broken.length) return [state, extra];
      const culprits = [];
      for (const [a, b] of broken) {
        for (const p of [this.product(a), this.product(b)]) {
          if (!fixed.has(p) && track.has(p) && !OS_PRODUCTS.includes(p) && this.provided[p] !== "os") culprits.push(p);
        }
      }
      if (!culprits.length) return null;
      const p = culprits[0], cur = state[p];
      const options = this.later(p, cur).filter((b) => this.fits(state, p, b));
      if (!options.length) return null;
      state[p] = options[options.length - 1];
      extra.push([cur, state[p]]);
      fixed.add(p);
    }
    return null;
  }

  *finish(action, moved, next, fixed, track) {
    if (!this.shipsOk(next, track)) return;
    if (!this.brokenEdges(next, fixed).length) { yield [action, moved, next, 1.0, moved.length]; return; }
    const repaired = this.repair(next, fixed, track);
    if (!repaired) return;
    const [state, extra] = repaired;
    if (this.brokenEdges(state).length) return;
    yield [action === "upgrade" ? "lockstep" : action, [...moved, ...extra], state, 1.0 + LOCKSTEP_COST * extra.length, moved.length];
  }

  *moves(state, track) {
    for (const p of [...track].sort()) {
      const a = state[p];
      if (a === undefined) continue;
      if (OS_PRODUCTS.includes(p)) {
        const nxt = this.sub.nextOf[a];
        if (!nxt) continue;
        const next = { ...state, [p]: nxt };
        const moved = [[a, nxt]];
        const shipped = this.sub.ships[nxt] || {};
        let ok = true;
        for (const q of [...track].sort()) {
          if (this.provided[q] === "os" && !OS_PRODUCTS.includes(q) && q in state) {
            const cur = this.rel(state[q]).cycle;
            const options = (shipped[q] || []).filter((o) => cmpVersion(this.rel(o).cycle, cur) >= 0)
              .sort((x, y) => cmpVersion(this.rel(x).cycle, this.rel(y).cycle));
            if (!options.length) { ok = false; break; }
            if (options[0] !== state[q]) { next[q] = options[0]; moved.push([state[q], options[0]]); }
          }
        }
        if (!ok) continue;
        yield* this.finish("os-upgrade", moved, next, new Set(moved.map(([, b]) => this.product(b))), track);
        continue;
      }
      if (this.provided[p] === "os") continue;
      for (const b of this.candidates(state, p, a)) yield* this.finish("upgrade", [[a, b]], { ...state, [p]: b }, new Set([p]), track);
      const rep = this.sub.replaced[p];
      if (rep && !(rep.replacement in state)) {
        const q = rep.replacement;
        const options = this.sub.byProduct[q] || [];
        const base = { ...state }; delete base[p];
        const fitting = options.filter((b) => this.fits(base, q, b));
        const picks = unique([...(fitting.length ? [fitting[fitting.length - 1]] : []), ...options.slice(-1)]);
        for (const b of picks) {
          const next = { ...state }; delete next[p]; next[q] = b;
          yield* this.finish("replace", [[a, b]], next, new Set([q]), new Set([...track, q]));
        }
      }
    }
  }

  searchTrack(start, track, maxStates) {
    let counter = 0;
    const k0 = keyOf(start);
    const heap = new Heap();
    heap.push([this.heuristic(start, track), this.staleness(start), counter++, 0, k0, start]);
    const cameFrom = new Map([[k0, null]]);
    const g = new Map([[k0, 0]]);
    let explored = 0;
    while (heap.size) {
      const [, , , gc, k, raw] = heap.pop();
      const state = sorted(raw);
      if (gc > (g.get(k) ?? Infinity)) continue;
      explored++;
      if (!this.unmet(state, track).length) {
        const chain = [];
        let kk = k, st = state;
        while (cameFrom.get(kk)) {
          const [prevK, prevState, action, moved, nPrimary] = cameFrom.get(kk);
          chain.push([action, moved, nPrimary, sorted(st)]);
          kk = prevK; st = prevState;
        }
        return [chain.reverse(), explored];
      }
      if (explored > maxStates) break;
      for (const [action, moved, next, cost, nPrimary] of this.moves(state, track)) {
        const nk = keyOf(next), ng = gc + cost;
        if (ng < (g.get(nk) ?? Infinity)) {
          g.set(nk, ng);
          cameFrom.set(nk, [k, state, action, moved, nPrimary]);
          heap.push([ng + this.heuristic(next, track), this.staleness(next), counter++, ng, nk, next]);
        }
      }
    }
    return [null, explored];
  }

  search(maxStates = 50000) {
    let state = { ...this.start };
    const states = [{ ...state }];
    const steps = [], problems = [];
    let explored = 0;
    for (const track of this.tracks()) {
      if (!this.unmet(state, track).length) continue;
      const [chain, n] = this.searchTrack(state, track, maxStates);
      explored += n;
      if (!chain) { problems.push(...this.diagnose(state, track)); continue; }
      const label = this.osProduct && track.has(this.osProduct) || track.has("python") ? "server" : track.has("nodejs") ? "frontend build" : [...track].sort().join(", ");
      for (const [action, moved, nPrimary, next] of chain) {
        steps.push({ n: steps.length + 1, action, moves: moved, track: label, nPrimary, why: [], safe: [], because: [] });
        state = next;
        states.push({ ...state });
      }
    }
    const plan = { stack: this.stack.name, until: this.until, targets: this.targets, start: { ...this.start },
                   end: problems.length ? null : state, steps, problems, explored, states, notes: [...this.notes] };
    this.explain(plan, states);
    return plan;
  }

  title(n) { const r = this.rel(n); return `${r.title} ${r.cycle}`; }
  exact(n) {
    const r = this.rel(n);
    return ["library", "tool", "framework"].includes(r.kind) && r.latest && r.latest !== r.cycle ? `${r.title} ${r.latest}` : this.title(n);
  }
  eolText(n, eol) {
    return eol <= this.today ? `${this.title(n)} is past end of life (${eol}).`
      : `${this.title(n)} reaches end of life on ${eol}, before your goal date ${this.until}.`;
  }
  edgeText(a, b) { const c = this.sub.compat.get(a + "|" + b); return c ? c.evidence : "runs today"; }

  explain(plan, states) {
    const end = states[states.length - 1];
    plan.steps.forEach((step, i) => {
      const before = states[i], after = states[i + 1];
      const parts = step.moves.map(([a, b]) => this.product(a) === this.product(b) ? `${this.title(a)} → ${this.rel(b).cycle}` : `${this.title(a)} → ${this.title(b)}`);
      const verb = { "os-upgrade": "Upgrade the OS", replace: "Replace", upgrade: "Upgrade", lockstep: "Upgrade" }[step.action];
      const k = step.nPrimary;
      step.summary = `${verb}: ` + parts.slice(0, k).join(", ") + (parts.length > k ? " — in lockstep with " + parts.slice(k).join(", ") : "");
      step.lockstep = step.moves.length > k;
      step.moves.forEach(([a, b], idx) => {
        const p = this.product(a);
        const eff = p in before ? this.effectiveEol(before, p) : this.rel(a).eol;
        if (idx >= k) {
          if (eff && eff <= plan.until) step.why.push(this.eolText(a, eff));
          const reason = this.lockstepReason(a, b, step.moves.slice(0, k));
          step.why.push(reason);
          step.because.push({ release: a, reason, source: "" });
          return;
        }
        if (eff && eff <= plan.until) {
          step.why.push(this.eolText(a, eff));
          step.because.push({ release: a, reason: `end of life ${eff}`, source: this.rel(a).eol_source || "" });
        }
        let blocker = this.firstConflictLater(a, i, states);
        if (blocker && step.moves.some(([, nb]) => nb === blocker[1])) blocker = null;
        if (blocker) {
          const [j, other, req] = blocker;
          const [who, whom] = req.a === a ? [a, other] : [other, a];
          step.why.push(`Must happen before step ${j + 1}: ${this.exact(who)} does not support ${this.title(whom)} (declares ${req.spec}; evidence: ${req.evidence}).`);
          step.because.push({ release: other, reason: `${this.title(who)} does not support ${this.title(whom)}`, source: req.source || "" });
        }
        if (p in plan.targets && b === end[p]) step.why.push(`You asked for ${this.rel(b).title} ${plan.targets[p]} or later.`);
        if (step.action === "replace" && idx === 0) {
          const rep = this.sub.replaced[p];
          step.why.push(rep.note);
          step.because.push({ release: a, reason: "deprecated, replaced", source: rep.source });
        }
        if (HOP.has(p) && b !== end[p] && idx === 0) {
          step.why.push(`${this.rel(b).title} upgrades go one ${p === "debian" ? "release" : "LTS"} at a time, so ${this.title(b)} is a stepping stone.`);
        }
      });
      for (const [, b] of step.moves) {
        const pb = this.product(b);
        for (const q of Object.keys(this.sub.requires[b] || {})) {
          const other = after[q];
          if (other) step.safe.push(`${this.exact(b)} supports ${this.title(other)} (${this.edgeText(b, other)}).`);
        }
        for (const [q, c] of Object.entries(after)) {
          if (q === pb) continue;
          if ((this.sub.requires[c] || {})[pb]) step.safe.push(`${this.exact(c)} supports ${this.title(b)} (${this.edgeText(c, b)}).`);
        }
        if (step.action === "os-upgrade" && OS_PRODUCTS.includes(pb)) {
          for (const [q, rel] of Object.entries(after)) {
            if (this.provided[q] === "os" && !OS_PRODUCTS.includes(q)) {
              const info = this.sub.shipInfo.get(b + "|" + rel);
              if (info) step.safe.push(`${this.title(b)} ships ${this.title(rel)} (${info.package}).`);
            }
          }
        }
      }
      if (!step.why.length) step.why.push("Keeps the later steps compatible.");
      step.why = unique(step.why);
      step.safe = unique(step.safe);
      step.body = ["Why now:", ...step.why.map((w) => "- " + w), "", "Safe because:", ...step.safe.map((w) => "- " + w)].join("\n");
    });
  }

  lockstepReason(a, b, primaries) {
    const bits = [];
    for (const [a0, b0] of primaries) {
      let req = (this.sub.requires[a] || {})[this.product(b0)];
      if (req && !this.pairOk(a, b0)) bits.push(`${this.exact(a)} does not support ${this.title(b0)} (declares ${req.spec}; ${req.evidence})`);
      req = (this.sub.requires[b0] || {})[this.product(a)];
      if (req && !this.pairOk(b0, a)) bits.push(`${this.exact(b0)} does not support ${this.title(a)} (declares ${req.spec}; ${req.evidence})`);
      req = (this.sub.requires[b] || {})[this.product(a0)];
      if (req && !this.pairOk(b, a0) && !OS_PRODUCTS.includes(this.product(a0))) bits.push(`${this.exact(b)} does not support ${this.title(a0)} (declares ${req.spec}; ${req.evidence})`);
    }
    if (!bits.length) bits.push(`${this.title(a)} cannot run next to the new releases`);
    return "Lockstep: " + unique(bits).join("; ") + " — so both change in one deploy.";
  }

  firstConflictLater(a, i, states) {
    const p = this.product(a);
    for (let j = i + 1; j < states.length - 1; j++) {
      const st = { ...states[j + 1] };
      if (!(p in st)) continue;
      st[p] = a;
      for (const [q, req] of Object.entries(this.sub.requires[a] || {})) {
        const other = st[q];
        if (other && !this.pairOk(a, other)) return [j, other, req];
      }
      for (const other of Object.values(st)) {
        const req = (this.sub.requires[other] || {})[p];
        if (req && !this.pairOk(other, a)) return [j, other, req];
      }
    }
    return null;
  }

  diagnose(start, track) {
    const out = [];
    for (const p of this.unmet(start, track)) {
      const ok = (this.sub.byProduct[p] || []).filter((r) => !this.rel(r).eol || this.rel(r).eol > this.until);
      if (!ok.length) out.push(`No release of ${p} is supported on ${this.until}.`);
    }
    if (!out.length) out.push(`No safe order found for ${[...track].sort().join(", ")}. Try a later goal date, or install the runtime yourself instead of from the OS.`);
    return out;
  }
}

export function planStack(rows, stack, until, targets = {}, today) {
  const sub = loadSubgraph(rows, Object.keys(stack.components));
  return new Planner(sub, stack, until, targets, today).search();
}
