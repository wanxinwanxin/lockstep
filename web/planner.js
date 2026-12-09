// Lockstep planner, ported from lockstep/planner.py so the browser can plan any stack.
// It reads the same compatibility subgraph out of Relate (WebAssembly) with the same Cypher,
// and runs the same A* search. web/test/parity.mjs checks it against the Python planner.

const OS_PRODUCTS = ["ubuntu", "debian"];
const LOCKSTEP_COST = 10.0; // high: a lockstep move only when no safe order of single moves exists
const UNDECLARED_COST = 5.0; // per pair relying on an UNDECLARED edge, in relaxed mode
const BATCH_MIN_TRACK = 15; // the faster search may batch library upgrades on tracks this big (CTFd: 17 components)
const BATCH_COST = 0.5; // per library beyond the first in a batch deploy
const MOVES_MAX = 5; // unrelated upgrades per deploy (lockstep/planner.py)
// The exact search gives up after EXACT_MS of work (counted as lockstep/clock.py counts it), but only past EXACT_FLOOR states
const EXACT_FLOOR = 8000;
const UNITS_PER_SECOND = 20000; // lockstep/clock.py: a budget's seconds, counted in work
const STATE_UNITS = 15;
const EXACT_SLOW = EXACT_FLOOR / 4; // fewer states than this by EXACT_MS: too slow to finish
const EXACT_MS = 4000;
const EXACT_MAX_MS = 12000; // and after this whatever the floor
const FAST_MS = 5000;
const LAST_RESORT_MS = 6000; // kept back from the budget, so the last-resort search always gets to run // each faster (weighted) attempt hands over after this
const PLAN_MS = 30000; // the whole plan; past it, the best plan found so far (small stacks finish long before it)
const BREAKING_COST = 2.0; // crossing a breaking release (data/curated/breaking.yml): only when the goal needs it
// A* budgets: an exact search for the fewest deploys, then a weighted one (f = g + w*h) when it runs out
// Budgets count expanded states and generated successors (the real work); bakerydemo needs 16k and 165k.
const EXACT_STATES = 20000;
const MAX_SUCCESSORS = 200000;
const FAST_SUCCESSORS = 150000;
const FAST_STATES = 20000;
const FAST_WEIGHTS = [3.0, 8.0]; // tried in turn: closer to the shortest plan first, then greedier
const ANCHOR_KINDS = new Set(["os", "runtime", "database", "framework"]);

export const SUBGRAPH = {
  replaced: `MATCH (a:Product)-[r:REPLACED_BY]->(b:Product) WHERE a.name IN $products
             RETURN a.name AS product, b.name AS replacement, r.note AS note, r.source AS source`,
  releases: `MATCH (r:Release)-[:RELEASE_OF]->(p:Product) WHERE p.name IN $products
             RETURN r.name AS name, p.name AS product, p.title AS title, p.kind AS kind, r.cycle AS cycle,
                    r.latest AS latest, toString(r.released) AS released, toString(r.eol) AS eol, r.lts AS lts,
                    r.eol_source AS eol_source, r.breaking AS breaking, r.breaking_source AS breaking_source`,
  compat: `MATCH (a:Release)-[c:COMPATIBLE_WITH]->(b:Release) WHERE a.product IN $products AND b.product IN $products
           RETURN a.name AS a, b.name AS b, c.evidence AS evidence, c.source AS source`,
  requires: `MATCH (a:Release)-[r:REQUIRES]->(p:Product) WHERE a.product IN $products AND p.name IN $products
             RETURN a.name AS a, p.name AS product, r.spec AS spec, r.evidence AS evidence, r.source AS source`,
  ships: `MATCH (os:Release)-[s:SHIPS]->(x:Release) WHERE os.product IN $products
          RETURN os.name AS os, x.name AS release, x.product AS product, s.package AS package, s.source AS source,
                 s.component AS component`,
  next: `MATCH (a:Release)-[:NEXT]->(b:Release) WHERE a.product IN $products RETURN a.name AS a, b.name AS b`,
  products: `MATCH (p:Product) WHERE p.name IN $products
             RETURN p.name AS name, p.title AS title, p.upgrade_path AS path, p.upgrade_source AS source`,
  undeclared: `MATCH (a:Release)-[u:UNDECLARED]->(b:Release) WHERE a.product IN $products AND b.product IN $products
               RETURN a.name AS a, b.name AS b, u.declared AS declared, u.source AS source`,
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
  const undeclared = new Map();
  for (const r of rows(SUBGRAPH.undeclared, { products })) undeclared.set(r.a + "|" + r.b, r);
  const paths = {};
  for (const r of rows(SUBGRAPH.products, { products })) paths[r.name] = r;
  return { releases, byProduct, compat, requires, ships, shipInfo, nextOf, replaced, undeclared, paths };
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
  constructor(sub, stack, until, targets = {}, today = new Date().toISOString().slice(0, 10), opts = {}) {
    this.sub = sub;
    // Follow each project's documented upgrade path (Django, Wagtail: one feature release at a time)
    this.stepReleases = opts.stepReleases !== false;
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
    // Relaxed mode also accepts UNDECLARED edges; on only for tracks with no fully declared goal state
    this.relaxed = false;
    this.allowedUndeclared = null;
    this.riskScale = 1;
    this.prune = false;
    this.needUndeclared = false;
    this.target = {};
    // libraries the strict end state keeps in their major: no release past it (an upper bound, never a target)
    this.cap = {};
    // Products each product shares REQUIRES edges with (either direction), for fast, memoized checks
    this.partners = {};
    for (const [a, reqs] of Object.entries(sub.requires)) {
      const pa = sub.releases[a] ? sub.releases[a].product : null;
      if (!pa) continue;
      for (const q of Object.keys(reqs)) {
        (this.partners[pa] ||= new Set()).add(q);
        (this.partners[q] ||= new Set()).add(pa);
      }
    }
    this.fitsMemo = new Map();
    this.breaksMemo = new Map();
    this.tolerated = this.classifierGaps(); // needs sub, kindOf and breaks; before any pairOk
    // When no release of a product is supported until the goal date, aim for its longest-supported one
    this.bestEol = {};
    this.notes = [];
    const kinds = new Set(Object.values(this.start).map((r) => sub.releases[r].kind));
    if ((kinds.has("library") || kinds.has("framework")) && !("python" in this.start)) {
      this.notes.push("This stack has no Python version, so Python compatibility is not checked.");
    }
    if (kinds.has("tool") && !("nodejs" in this.start)) {
      this.notes.push("This stack has no Node.js version, so Node.js compatibility is not checked.");
    }
    for (const p of Object.keys(this.start).sort()) {
      const all = sub.byProduct[p] || [];
      const rels = all.includes(this.start[p]) ? all.slice(all.indexOf(this.start[p])) : all; // only releases it can move to
      const osP = this.osProduct;
      if (this.provided[p] === "os" && osP && osP in this.start && !OS_PRODUCTS.includes(p)) {
        const rsOs = sub.byProduct[osP] || [];
        const oss = rsOs.includes(this.start[osP]) ? rsOs.slice(rsOs.indexOf(this.start[osP])) : [];
        const shipped = rels.filter((r) => oss.some((o) => ((sub.ships[o] || {})[p] || []).includes(r)));
        const allUniverse = oss.every((o) => ((sub.ships[o] || {})[p] || []).filter((r) => shipped.includes(r)).every((r) => this.universe(o, r)));
        if (shipped.length && allUniverse) {
          const eols = shipped.map((r) => sub.releases[r].eol);
          if (eols.every((e) => e && e <= until)) {
            this.bestEol[p] = "0000-01-01"; // no OS upgrade can fix it: the goal leaves it alone
            const best = eols.reduce((m, e) => (e > m ? e : m));
            const rel = shipped.find((x) => sub.releases[x].eol === best);
            const t = sub.releases[rel].title;
            this.notes.push(`${t} comes from ${sub.releases[this.start[osP]].title}'s universe repository, which the OS ` +
              `doesn't support, so it ends with ${t} itself: every ${t} the OS ships is past its end of life by ` +
              `${until} (the newest, ${t} ${sub.releases[rel].cycle}, ends ${best}). ` +
              `The plan leaves ${t} to the OS; for a supported one, install it from NodeSource or nvm.`);
            continue;
          }
        }
      }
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

  majorsCrossed(a, b) {
    // Major versions a library move crosses that breaking.yml says nothing about: semver says the API may change.
    // Not for runtimes, databases and OS releases, nor calendar versions (certifi 2019).
    if (!(a in this.sub.releases) || ["os", "runtime", "database"].includes(this.kindOf(this.product(b)))) return [];
    const lo = /^\d+/.exec(this.rel(a).cycle), hi = /^\d+/.exec(this.rel(b).cycle);
    if (!lo || !hi || parseInt(hi[0], 10) >= 1990) return [];
    const covered = new Set(this.breaks(a, b).map((r) => parseInt(/^\d+/.exec(this.rel(r).cycle)[0], 10)));
    // only majors with releases (django-allauth went from 0.63 to 64.0: it crosses 64 and 65, not 1 to 65)
    const rs = this.sub.byProduct[this.product(b)] || [];
    const crossed = rs.includes(b) ? rs.slice(rs.includes(a) ? rs.indexOf(a) + 1 : 0, rs.indexOf(b) + 1) : [b];
    const exist = new Set(crossed.map((r) => /^\d+/.exec(this.rel(r).cycle)).filter(Boolean).map((m) => parseInt(m[0], 10)));
    const out = [];
    for (let m = parseInt(lo[0], 10) + 1; m <= parseInt(hi[0], 10); m++) if (exist.has(m) && !covered.has(m)) out.push(m);
    return out;
  }
  product(n) { return this.sub.releases[n].product; }
  classifierGaps() {
    // (library, Python) pairs a strict plan keeps rather than cross a breaking release for (lockstep/planner.py
    // _classifier_gaps): its only statement about Python is its classifiers, and every release declaring it is past a break
    const out = new Set();
    for (const k of this.sub.undeclared.keys()) {
      const [a, b] = k.split("|");
      const ra = this.sub.releases[a], rb = this.sub.releases[b];
      if (!ra || !rb || rb.product !== "python" || ((this.sub.requires[a] || {}).python || {}).evidence !== "classifier" ||
          !["library", "tool"].includes(this.kindOf(ra.product))) continue;
      const rs = this.sub.byProduct[ra.product] || [];
      const declaring = rs.includes(a) ? rs.slice(rs.indexOf(a) + 1).filter((r) => this.sub.compat.has(r + "|" + b)) : [];
      if (declaring.length && declaring.every((r) => this.breaks(a, r).length)) out.add(k);
    }
    return out;
  }
  pairOk(a, b) {
    const k = a + "|" + b;
    if (this.sub.compat.has(k) || this.observed.has(k) || this.tolerated.has(k)) return true;
    if (!this.relaxed || !this.sub.undeclared.has(k)) return false;
    // In relaxed mode, undeclared support is used only between the products the end state needs it for
    return this.allowedUndeclared === null || this.allowedUndeclared.has(this.product(a) + "|" + this.product(b));
  }
  declaredOk(a, b) { const k = a + "|" + b; return this.sub.compat.has(k) || this.observed.has(k); }
  plainStep(s, before, after) {
    // Only libraries or tools: no OS, runtime, database or framework, no lockstep, no breaking release, no new undeclared pair
    if (s.action !== "upgrade" || s.nPrimary < s.moves.length) return false;
    if (s.unverified && s.unverified.length) {
      // moving in from releases older than the graph covers: these merge only with each other (lockstep/planner.py)
      return s.moves.every(([a, b]) => { const p = this.product(b);
        return ["library", "tool"].includes(this.kindOf(p)) && !OS_PRODUCTS.includes(p) && !this.breaks(a, b).length; })
        ? "unverified" : false;
    }
    for (const [a, b] of s.moves) {
      const p = this.product(b);
      if (OS_PRODUCTS.includes(p) || !["library", "tool"].includes(this.kindOf(p)) || this.breaks(a, b).length) return false;
    }
    const was = this.undeclaredPairs(before);
    return ![...this.undeclaredPairs(after).keys()].some((k) => !was.has(k));
  }
  capSteps(steps, states) {
    // At most MOVES_MAX unrelated upgrades in one deploy; a lockstep keeps the size it needs (see lockstep/planner.py)
    const out = [], outStates = [states[0]];
    steps.forEach((s, i) => {
      if (s.action !== "upgrade" || s.nPrimary < s.moves.length || s.moves.length <= MOVES_MAX) {
        s.n = out.length + 1; out.push(s); outStates.push(states[i + 1]); return;
      }
      const cur = { ...states[i] };
      let rest = [...s.moves];
      while (rest.length) {
        let chunk = [];
        for (const m of rest) {
          if (chunk.length >= MOVES_MAX) break;
          const trial = { ...cur };
          for (const [, b] of [...chunk, m]) trial[this.product(b)] = b;
          if ([...chunk, m].every(([, b]) => this.fits(trial, this.product(b), b))) chunk.push(m);
        }
        if (!chunk.length) chunk = [...rest];
        for (const m of chunk) cur[this.product(m[1])] = m[1];
        rest = rest.filter((m) => !chunk.includes(m));
        const moved = new Set(chunk.map(([, b]) => this.product(b)));
        out.push({ n: out.length + 1, action: "upgrade", moves: chunk, track: s.track, nPrimary: chunk.length,
                   unverified: (s.unverified || []).filter((p) => moved.has(p)),
                   why: [], safe: [], because: [], untested: [], breaking: [], major: [] });
        outStates.push({ ...cur });
      }
    });
    return [out, outStates];
  }
  mergeSteps(steps, states) {
    // Fewer deploys: adjacent plain steps on the same track touching different products become one (see lockstep/planner.py)
    const out = [], outStates = [states[0]];
    let lastPlain = false;
    steps.forEach((s, i) => {
      const plain = this.plainStep(s, states[i], states[i + 1]);
      const prev = out[out.length - 1];
      if (prev && plain && lastPlain === plain && prev.track === s.track && prev.moves.length + s.moves.length <= MOVES_MAX) {
        const used = new Set(prev.moves.map(([, b]) => this.product(b)));
        if (!s.moves.some(([, b]) => used.has(this.product(b)))) {
          prev.moves = prev.moves.concat(s.moves);
          prev.nPrimary = prev.moves.length;
          prev.unverified = (prev.unverified || []).concat(s.unverified || []);
          prev.major = (prev.major || []).concat(s.major || []);
          outStates[outStates.length - 1] = states[i + 1];
          return;
        }
      }
      s.n = out.length + 1;
      out.push(s);
      outStates.push(states[i + 1]);
      lastPlain = plain;
    });
    return [out, outStates];
  }
  undeclaredPairs(state) {
    // Pairs in a state that only an UNDECLARED edge allows, as [a, b] sorted like Python tuples
    const out = new Map();
    for (const a of Object.values(state)) {
      for (const q of Object.keys(this.sub.requires[a] || {})) {
        const b = state[q];
        if (b !== undefined && !this.declaredOk(a, b) && this.sub.undeclared.has(a + "|" + b)) out.set(a + "|" + b, [a, b]);
      }
    }
    return out;
  }
  anchored(p) { const rs = this.sub.byProduct[p]; return !!(rs && rs.length && ANCHOR_KINDS.has(this.rel(rs[0]).kind)); }
  major(r) {
    // A release's major version; null for calendar versions (certifi 2026)
    const m = r in this.sub.releases ? /^\d+/.exec(this.rel(r).cycle || "") : null;
    return m && parseInt(m[0], 10) < 1990 ? parseInt(m[0], 10) : null;
  }
  held(p, a, newestFirst) {
    // A library's end-state releases in preference order: in the strict search, the newest of its own major first,
    // then the rest (lockstep/planner.py _held: searx's lxml 4.9, not 6.2)
    if (this.relaxed || !this.holdable(p, a)) return newestFirst;
    const major = this.major(a);
    const own = newestFirst.filter((r) => major !== null && this.major(r) === major);
    return own.length ? [...own, ...newestFirst.filter((r) => !own.includes(r))] : newestFirst;
  }
  holdable(p, a) {
    // A library or tool, released on its own line (not stepwise, not replaced), that the rule may keep in its major
    return !(this.anchored(p) || this.stepwise(p) || p in this.sub.replaced || !(a in this.sub.releases)
      || !["library", "tool"].includes(this.rel(a).kind));
  }
  caps(start, goal) {
    // Upper bounds for the search: each library the strict end state keeps in its major, where a later major exists
    const out = {};
    for (const [p, r] of Object.entries(goal)) {
      const a = start[p], rs = this.sub.byProduct[p] || [];
      if (!rs.includes(a) || !rs.includes(r) || !this.holdable(p, a)) continue;
      const major = this.major(a);
      if (major !== null && this.major(r) === major && rs.slice(rs.indexOf(a) + 1).some((x) => (this.major(x) || 0) > major)) out[p] = r;
    }
    return out;
  }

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

  universe(osRel, rel) {
    // shipped in universe: community-maintained, not covered by the OS's support (see lockstep/planner.py)
    const info = osRel ? this.sub.shipInfo.get(osRel + "|" + rel) : null;
    return !!info && info.component === "universe";
  }
  effectiveEol(state, p) {
    const eol = this.rel(state[p]).eol;
    if (!eol) return null;
    if (this.provided[p] === "os" && this.osProduct in state && !OS_PRODUCTS.includes(p) &&
        !this.universe(state[this.osProduct], state[p])) {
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
    // Admissible: components that must still move at least once (the OS and what it provides count once)
    const [must, osGroup] = this.mustSet(state, products);
    let h = must.size + (osGroup.size ? 1 : 0) + this.trapBonus(state, products, must) + this.breakingBound(state, products);
    return this.heuristicRest(state, products, h);
  }

  mustSet(state, products) {
    // Components that must still move: unmet ones, those short of their target, libraries that can't run with a
    // target release; OS-provided ones separately (they move together, with the OS)
    const unmet = this.unmet(state, products);
    const osGroup = new Set(unmet.filter((p) => OS_PRODUCTS.includes(p) || this.provided[p] === "os"));
    const must = new Set(unmet.filter((p) => !osGroup.has(p)));
    const tk = Object.keys(this.target);
    if (tk.length) {
      for (const [p, t] of Object.entries(this.target)) {
        if (products.has(p) && p in state && state[p] !== t) {
          if (OS_PRODUCTS.includes(p) || this.provided[p] === "os") osGroup.add(p); else must.add(p);
        }
      }
      for (const [p, a] of Object.entries(state)) {
        if (!products.has(p) || p in this.target || must.has(p)) continue;
        for (const [q, t] of Object.entries(this.target)) {
          if (q in state && ((q in (this.sub.requires[a] || {}) && !this.pairOk(a, t)) ||
                             (p in (this.sub.requires[t] || {}) && !this.pairOk(t, a)))) { must.add(p); break; }
        }
      }
    }
    return [must, osGroup];
  }

  heuristicRest(state, products, h) {
    // Release lines that must be passed one at a time each take a move of their own
    for (const [p, t] of Object.entries(this.target)) {
      if (products.has(p) && p in state && state[p] !== t && (OS_PRODUCTS.includes(p) || this.stepwise(p))) {
        const rs = this.sub.byProduct[p] || [];
        if (rs.includes(state[p]) && rs.includes(t)) h += Math.max(0, rs.indexOf(t) - rs.indexOf(state[p]) - 1);
      }
    }
    if (this.needUndeclared && this.undeclaredPairs(state).size === 0) h += UNDECLARED_COST;
    return h;
  }

  breakingBound(state, products) {
    // Breaking releases every remaining path must cross, as cost (admissible): a product with a target crosses all
    // those up to it; a library at least as few as its least-breaking release that runs with every target
    const tk = Object.keys(this.target);
    if (!tk.length) return 0;
    let total = 0;
    for (const [p, t] of Object.entries(this.target)) {
      if (products.has(p) && p in state && state[p] !== t) total += this.breaks(state[p], t).length;
    }
    const tkey = Object.entries(this.target).sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0)).map(([p, t]) => p + "=" + t).join(",");
    for (const [p, a] of Object.entries(state)) {
      if (!products.has(p) || p in this.target || this.anchored(p)) continue;
      const key = "brk|" + (this.relaxed ? "R" : "S") + "|" + p + "|" + a + "|" + tkey;
      let hit = this.fitsMemo.get(key);
      if (hit === undefined) {
        const rs = this.sub.byProduct[p] || [];
        let best = null;
        for (const r of rs.includes(a) ? rs.slice(rs.indexOf(a)) : []) {
          const ok = Object.entries(this.target).filter(([q]) => q in state).every(([q, t]) =>
            (this.pairOk(r, t) || !(q in (this.sub.requires[r] || {}))) && (this.pairOk(t, r) || !(p in (this.sub.requires[t] || {}))));
          if (ok) {
            const n = r !== a ? this.breaks(a, r).length : 0;
            best = best === null ? n : Math.min(best, n);
            if (best === 0) break;
          }
        }
        hit = best || 0;
        this.fitsMemo.set(key, hit);
      }
      total += hit;
    }
    return BREAKING_COST * total;
  }

  trapBonus(state, products, must) {
    // Unavoidable lockstep moves still ahead, as extra cost (keeps the heuristic admissible)
    if (!Object.keys(this.target).length) return 0;
    let bonus = 0;
    for (const [p, t] of Object.entries(this.target)) {
      if (!products.has(p) || !(p in state) || state[p] === t || OS_PRODUCTS.includes(p) || this.provided[p] === "os") continue;
      for (const lib of this.partners[p] || []) {
        if (!(lib in state) || !products.has(lib) || this.anchored(lib) || lib in this.sub.replaced) continue;
        if (!this.crossable(p, state[p], t, lib)) bonus += LOCKSTEP_COST - (must.has(lib) ? 1 : 0);
      }
    }
    return bonus;
  }

  crossable(p, a, t, lib) {
    const key = ["cross", this.relaxed, p, a, t, lib].join("|");
    const memo = this.fitsMemo.get(key);
    if (memo !== undefined) return memo;
    const libs = this.sub.byProduct[lib] || [];
    const req = (r) => p in (this.sub.requires[r] || {});
    const bridged = (x, y) => {
      if (!libs.some(req)) return true;
      return libs.some((r) => (this.pairOk(r, x) || !req(r)) && (this.pairOk(r, y) || !req(r)));
    };
    const rs = this.sub.byProduct[p] || [];
    const seen = new Set([a]), todo = [a];
    let hit = false;
    while (todo.length) {
      const x = todo.pop();
      if (x === t) { hit = true; break; }
      let later = rs.slice(rs.indexOf(x) + 1);
      if (this.stepwise(p)) later = later.slice(0, 1);
      for (const y of later) {
        if (rs.indexOf(y) <= rs.indexOf(t) && !seen.has(y) && bridged(x, y)) { seen.add(y); todo.push(y); }
      }
    }
    this.fitsMemo.set(key, hit);
    return hit;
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
    // the server first (OS, Python, databases, frameworks), so it gets the budget before the frontend build
    const server = (g) => [...g].some((p) => OS_PRODUCTS.includes(p) || p === "python" || ["database", "framework"].includes(this.kindOf(p)));
    return groups.map((g, i) => [g, i]).sort((x, y) => (server(x[0]) ? 0 : 1) - (server(y[0]) ? 0 : 1) || x[1] - y[1]).map((x) => x[0]);
  }

  later(p, a) {
    const rs = this.sub.byProduct[p] || [];
    const i = rs.indexOf(a);
    if (i < 0) return [];
    let later = rs.slice(i + 1);
    const t = this.target[p];
    if (t !== undefined && rs.includes(t)) later = later.filter((b) => rs.indexOf(b) <= rs.indexOf(t));
    const c = this.cap[p];
    if (c !== undefined && rs.includes(c)) later = later.filter((b) => rs.indexOf(b) <= rs.indexOf(c));
    if (this.stepwise(p)) return later.slice(0, 1);
    return later;
  }

  breaks(a, b) {
    // Breaking releases crossed by moving a -> b (same product): those after a, up to and including b
    const key = a + "|" + b;
    let hit = this.breaksMemo.get(key);
    if (hit === undefined) {
      const p = this.product(b);
      const rs = this.sub.byProduct[p] || [];
      hit = [];
      if (this.product(a) === p && rs.includes(b)) {
        const lo = rs.indexOf(a);
        hit = rs.slice(lo + 1, rs.indexOf(b) + 1).filter((r) => this.rel(r).breaking);
      }
      this.breaksMemo.set(key, hit);
    }
    return hit;
  }

  breakingCost(moved) {
    return BREAKING_COST * moved.reduce((n, [a, b]) => n + this.breaks(a, b).length, 0);
  }

  stepwise(p) {
    // Does this product's own documentation ask for one release line at a time?
    return this.stepReleases && (this.sub.paths[p] || {}).path === "feature";
  }

  fits(state, p, b) {
    // Would release b of product p keep every edge it touches? Memoized on its partners' releases.
    const partners = [...(this.partners[p] || [])].filter((q) => q in state && q !== p).sort().map((q) => [q, state[q]]);
    const key = (this.relaxed ? "R" : "S") + "|" + b + "|" + partners.map(([q, c]) => q + "=" + c).join(",");
    let hit = this.fitsMemo.get(key);
    if (hit === undefined) {
      hit = true;
      const reqs = this.sub.requires[b] || {};
      for (const [q, c] of partners) {
        if ((q in reqs && !this.pairOk(b, c)) || (p in (this.sub.requires[c] || {}) && !this.pairOk(c, b))) { hit = false; break; }
      }
      this.fitsMemo.set(key, hit);
    }
    return hit;
  }

  touchedOk(state, touched) {
    for (const p of touched) if (p in state && !this.fits(state, p, state[p])) return false;
    return true;
  }

  candidates(state, p, a) {
    const later = this.later(p, a);
    if (!later.length) return [];
    if (this.stepwise(p)) return later; // just the next release line
    const picks = [];
    const fitting = later.filter((b) => this.fits(state, p, b));
    if (this.prune && fitting.length) {
      // the faster search looks one step ahead: prefer a release that also runs with the next stepping stone of a
      // stepwise target it depends on, so the library doesn't overshoot and block that step
      const ahead = fitting.filter((b) => this.runsWithNext(state, p, b));
      if (ahead.length) picks.push(ahead[ahead.length - 1]);
    }
    if (fitting.length) {
      if (!picks.includes(fitting[fitting.length - 1])) picks.push(fitting[fitting.length - 1]);
      if (!picks.includes(fitting[0])) picks.push(fitting[0]);
      // the newest that fits without crossing a breaking release
      const calm = fitting.filter((b) => !this.breaks(a, b).length);
      if (calm.length && !picks.includes(calm[calm.length - 1])) picks.push(calm[calm.length - 1]);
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
          // runtimes and databases move in steps of their own, never as a library's lockstep rider
          if (!fixed.has(p) && track.has(p) && !OS_PRODUCTS.includes(p) && this.provided[p] !== "os" &&
              !["runtime", "database"].includes(this.kindOf(p))) culprits.push(p);
        }
      }
      if (!culprits.length) return null;
      const p = culprits[0], cur = state[p];
      const later = this.later(p, cur);
      const options = later.filter((b) => this.fits(state, p, b));
      let pick;
      // the oldest that fits: a rider moves as little as the deploy needs (bridge releases; lockstep/planner.py)
      if (options.length) pick = options[0];
      else {
        // No release fits every partner: one that fits the components already moving in this deploy (fewest new
        // conflicts, oldest on ties), and repair what it breaks in turn
        const cand = later.filter((b) => this.conflicts(state, p, b, fixed) === 0);
        if (!cand.length) return null;
        pick = cand[0];
        let best = this.conflicts(state, p, pick);
        for (let i = 1; i < cand.length; i++) {
          const n = this.conflicts(state, p, cand[i]);
          if (n < best) { best = n; pick = cand[i]; }
        }
      }
      state[p] = pick;
      extra.push([cur, pick]);
      fixed.add(p);
    }
    return null;
  }

  kindOf(p) { const rs = this.sub.byProduct[p]; return rs && rs.length ? this.rel(rs[0]).kind : null; }

  conflicts(state, p, b, among = null) {
    // Partners (only those in `among`, if given) whose current release can't run next to release b of p
    let n = 0;
    const reqs = this.sub.requires[b] || {};
    for (const q of this.partners[p] || []) {
      const c = state[q];
      if (q === p || c === undefined || (among && !among.has(q))) continue;
      if ((q in reqs && !this.pairOk(b, c)) || (p in (this.sub.requires[c] || {}) && !this.pairOk(c, b))) n++;
    }
    return n;
  }

  runsWithNext(state, p, b) {
    // Does release b of p run with the next release on the path of each stepwise or OS target it shares an edge with?
    for (const [q, t] of Object.entries(this.target)) {
      if (q === p || !(q in state) || state[q] === t || !(this.stepwise(q) || OS_PRODUCTS.includes(q))) continue;
      const rs = this.sub.byProduct[q] || [];
      if (!rs.includes(state[q]) || !(this.partners[p] || new Set()).has(q)) continue;
      const nxt = rs[rs.indexOf(state[q]) + 1];
      if ((q in (this.sub.requires[b] || {}) && !this.pairOk(b, nxt)) || (p in (this.sub.requires[nxt] || {}) && !this.pairOk(nxt, b))) return false;
    }
    return true;
  }

  *batch(state, track, must) {
    // One deploy that upgrades every must-move library with a release that fits the stack as it is (the newest such
    // release, short of a breaking one when possible); bumps that clash with each other are dropped
    const bumps = {};
    for (const p of [...must].sort()) {
      if (this.anchored(p) || OS_PRODUCTS.includes(p) || this.provided[p] === "os" || p in this.sub.replaced) continue;
      let fitting = this.later(p, state[p]).filter((b) => this.fits(state, p, b));
      const ahead = fitting.filter((b) => this.runsWithNext(state, p, b));
      if (ahead.length) fitting = ahead;
      const calm = fitting.filter((b) => !this.breaks(state[p], b).length);
      if (fitting.length) bumps[p] = (calm.length ? calm : fitting)[(calm.length ? calm : fitting).length - 1];
    }
    while (Object.keys(bumps).length >= 2) {
      const next = { ...state, ...bumps };
      const clash = [...new Set(this.brokenEdges(next, new Set(Object.keys(bumps))).flat().map((x) => this.product(x)))]
        .filter((p) => p in bumps).sort();
      if (!clash.length) {
        const moved = Object.keys(bumps).sort().map((p) => [state[p], bumps[p]]);
        yield ["upgrade", moved, next, 1.0 + BATCH_COST * (moved.length - 1) + this.riskScale * (
          this.undeclaredCost(state, next) + this.breakingCost(moved)), moved.length];
        return;
      }
      delete bumps[clash[clash.length - 1]];
    }
  }

  *finish(action, moved, next, fixed, track, prev) {
    if (!this.shipsOk(next, track)) return;
    if (this.touchedOk(next, fixed)) {
      yield [action, moved, next, 1.0 + this.riskScale * (this.undeclaredCost(prev, next) + this.breakingCost(moved)), moved.length];
      return;
    }
    const repaired = this.repair(next, fixed, track);
    if (!repaired) return;
    const [state, extra] = repaired;
    if (this.brokenEdges(state).length) return;
    // Risk costs scale with a weighted search's weight; the lockstep cost doesn't (an unavoidable lockstep would
    // otherwise look worse than exploring every other order)
    // ... except when a runtime or database leads: it should move alone, a release at a time, while bridges exist
    const lead = ["runtime", "database"].includes(this.kindOf(this.product(moved[0][1])));
    const cost = 1.0 + LOCKSTEP_COST * extra.length * (lead ? this.riskScale : 1) +
                 this.riskScale * (this.undeclaredCost(prev, state) + this.breakingCost([...moved, ...extra]));
    yield [action === "upgrade" ? "lockstep" : action, [...moved, ...extra], state, cost, moved.length];
  }

  undeclaredCost(prev, next) {
    if (!this.relaxed || !this.sub.undeclared.size) return 0;
    const before = this.undeclaredPairs(prev);
    let n = 0;
    for (const k of this.undeclaredPairs(next).keys()) if (!before.has(k)) n++;
    return UNDECLARED_COST * n;
  }

  *moves(state, track) {
    // A weighted search moves only components that must move; lockstep repairs can still carry any library along
    let movable = null;
    if (this.prune && Object.keys(this.target).length) {
      const [must] = this.mustSet(state, track);
      movable = new Set([...must, ...[...track].filter((p) => this.anchored(p)), ...Object.keys(this.sub.replaced)]);
      if (track.size >= BATCH_MIN_TRACK) yield* this.batch(state, track, must);
    }
    for (const p of [...track].sort()) {
      const a = state[p];
      if (a === undefined || (movable && !movable.has(p) && !OS_PRODUCTS.includes(p))) continue;
      if (OS_PRODUCTS.includes(p)) {
        const nxt = this.sub.nextOf[a];
        if (!nxt || (p in this.target && a === this.target[p])) continue;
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
        yield* this.finish("os-upgrade", moved, next, new Set(moved.map(([, b]) => this.product(b))), track, state);
        continue;
      }
      if (this.provided[p] === "os") continue;
      for (const b of this.candidates(state, p, a)) yield* this.finish("upgrade", [[a, b]], { ...state, [p]: b }, new Set([p]), track, state);
      const rep = this.sub.replaced[p];
      if (rep && !(rep.replacement in state)) {
        const q = rep.replacement;
        const options = this.sub.byProduct[q] || [];
        const base = { ...state }; delete base[p];
        const fitting = options.filter((b) => this.fits(base, q, b));
        const picks = unique([...(fitting.length ? [fitting[fitting.length - 1]] : []), ...options.slice(-1)]);
        for (const b of picks) {
          const next = { ...state }; delete next[p]; next[q] = b;
          yield* this.finish("replace", [[a, b]], next, new Set([q]), new Set([...track, q]), state);
        }
      }
    }
  }

  goalTarget(start, track) {
    // An end state for this track that meets the goal under the current edge rules, or null
    const products = [...track].filter((p) => p in start).sort();
    const osP = products.includes(this.osProduct) ? this.osProduct : null;
    let osOptions = [null];
    if (osP) {
      const rs = this.sub.byProduct[osP] || [];
      osOptions = rs.includes(start[osP]) ? rs.slice(rs.indexOf(start[osP])) : [start[osP]];
    }
    for (const osRel of osOptions) {
      if (osP && this.unmet({ [osP]: osRel }, new Set([osP])).length) continue; // this OS release is itself past end of life by the goal date
      const domains = {};
      for (const p of products) {
        if (p === osP) { domains[p] = [osRel]; continue; }
        const rs = this.sub.byProduct[p] || [];
        let later = rs.includes(start[p]) ? rs.slice(rs.indexOf(start[p])) : [start[p]];
        if (p in this.sub.replaced) later = this.sub.byProduct[this.sub.replaced[p].replacement] || [];
        if (this.provided[p] === "os" && osRel) later = later.filter((r) => ((this.sub.ships[osRel] || {})[p] || []).includes(r));
        const trialOs = osP ? { [osP]: osRel } : {};
        const ok = later.filter((r) => !this.unmet({ ...trialOs, [this.product(r)]: r }, new Set([this.product(r)])).length);
        domains[p] = this.anchored(p) ? ok : this.held(p, start[p], [...ok].reverse()); // a library its own major first
      }
      if (Object.values(domains).some((d) => !d.length)) continue;
      const order = Object.keys(domains).sort((x, y) =>
        (this.anchored(x) ? 0 : 1) - (this.anchored(y) ? 0 : 1) || domains[x].length - domains[y].length || (x < y ? -1 : x > y ? 1 : 0));
      const chosen = {};
      if (this.assign(order, domains, chosen)) return chosen;
    }
    return null;
  }

  assign(order, domains, chosen) {
    const n = Object.keys(chosen).length;
    if (n === order.length) return true;
    const p = order[n];
    for (const r of domains[p]) {
      const vals = Object.values(chosen);
      const ok = vals.every((c) => this.pairOk(r, c) || !(this.product(c) in (this.sub.requires[r] || {}))) &&
                 vals.every((c) => this.pairOk(c, r) || !(this.product(r) in (this.sub.requires[c] || {})));
      if (ok) {
        chosen[p] = r;
        if (this.assign(order, domains, chosen)) return true;
        delete chosen[p];
      }
    }
    return false;
  }

  searchTrack(start, track, maxStates, weight = 1, maxWork = MAX_SUCCESSORS) {
    // A weighted search scales the heuristic; scale the risk costs (undeclared pairs, breaking releases) the same
    // way, so it still prefers a few more deploys over a riskier one
    this.riskScale = weight;
    this.prune = weight > 1;
    try { return this.aStar(start, track, maxStates, weight, maxWork); } finally { this.riskScale = 1; this.prune = false; }
  }

  aStar(start, track, maxStates, weight, maxWork) {
    // The exact and faster searches stop on work done, as lockstep/clock.py counts it (STATE_UNITS per state expanded,
    // one per successor), not on this tab's clock: a fast tab finished bakerydemo-2021's exact search (15,000 states)
    // and planned 37 deploys where Python, stopping on the same budget in work, plans 38. Same plan on any machine.
    const units = () => (STATE_UNITS * explored + work) / UNITS_PER_SECOND;
    const exactBudget = (weight === 1.0 ? EXACT_MS : FAST_MS * (this.fastSlices || 1)) / 1000;
    this.tooSlow = false;
    const exactCeiling = EXACT_MAX_MS / 1000;
    let counter = 0;
    const k0 = keyOf(start);
    const heap = new Heap();
    heap.push([weight * this.heuristic(start, track), this.staleness(start), counter++, 0, k0, start]);
    const cameFrom = new Map([[k0, null]]);
    const g = new Map([[k0, 0]]);
    let explored = 0, work = 0;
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
      if (explored > maxStates || work > maxWork || (explored % 256 === 0 && (Date.now() > this.deadline ||
          (weight === 1.0 && (explored > EXACT_FLOOR || explored < EXACT_SLOW) && units() > exactBudget) ||
          (weight === 1.0 && units() > exactCeiling) ||
          (weight !== 1.0 && units() > exactBudget)))) {
        this.tooSlow = weight === 1.0 && explored < EXACT_SLOW;
        break;
      }
      for (const [action, moved, next, cost, nPrimary] of this.moves(state, track)) {
        work++;
        const nk = keyOf(next), ng = gc + cost;
        if (ng < (g.get(nk) ?? Infinity)) {
          g.set(nk, ng);
          cameFrom.set(nk, [k, state, action, moved, nPrimary]);
          heap.push([ng + weight * this.heuristic(next, track), this.staleness(next), counter++, ng, nk, next]);
        }
      }
    }
    return [null, explored];
  }

  bridgeGaps(state, track, target) {
    // (library, product) pairs with no declared bridge on the documented path to the target: a step of a stepwise
    // product, or the runtime jump an OS upgrade makes. Undeclared support between those is needed on the way.
    const gaps = new Set();
    const byCycle = (ns) => [...ns].sort((m, n) => cmpVersion(this.rel(m).cycle, this.rel(n).cycle));
    for (const [p, t] of Object.entries(target).sort(([a], [b]) => (a < b ? -1 : a > b ? 1 : 0))) {
      const rs = this.sub.byProduct[p] || [];
      if (!track.has(p) || !rs.includes(state[p]) || !rs.includes(t) ||
          !(OS_PRODUCTS.includes(p) || this.stepwise(p) || this.kindOf(p) === "runtime")) continue;
      const path = rs.slice(rs.indexOf(state[p]), rs.indexOf(t) + 1);
      const hops = [];
      for (let i = 0; i + 1 < path.length; i++) {
        const [x, y] = [path[i], path[i + 1]];
        if (OS_PRODUCTS.includes(p)) {
          for (const q of [...track].sort()) {
            if (this.provided[q] === "os" && !OS_PRODUCTS.includes(q)) {
              const a = (this.sub.ships[x] || {})[q], b = (this.sub.ships[y] || {})[q];
              if (a && a.length && b && b.length) hops.push([q, byCycle(a)[0], byCycle(b)[0]]);
            }
          }
        } else hops.push([p, x, y]);
      }
      for (const [q, a, b] of hops) {
        for (const lib of [...track].sort()) {
          const lrs = (this.sub.byProduct[lib] || []).filter((r) => q in (this.sub.requires[r] || {}));
          if (lib !== q && lrs.length && !lrs.some((r) => this.declaredOk(r, a) && this.declaredOk(r, b))) gaps.add(lib + "|" + q);
        }
      }
    }
    return gaps;
  }

  allowUndeclared(allowed) {
    const same = allowed === this.allowedUndeclared ||
      (allowed && this.allowedUndeclared && allowed.size === this.allowedUndeclared.size && [...allowed].every((x) => this.allowedUndeclared.has(x)));
    if (!same) { this.allowedUndeclared = allowed; this.fitsMemo = new Map(); }
  }

  search(maxStates = EXACT_STATES) {
    this.deadline = Date.now() + PLAN_MS;
    let state = { ...this.start };
    let states = [{ ...state }];
    let steps = [];
    const problems = [];
    let explored = 0;
    let usedRelaxed = false;
    let approximate = false;
    let openRelaxed = false; // the plan came from the last resort: undeclared support anywhere
    for (const track of this.tracks()) {
      if (!this.unmet(state, track).length) continue;
      let chain = null, strictGoal = null, lastGoal = null;
      let strictSpent = false; // the strict searches had an end state and ran out of budget
      for (const relaxed of [false, true]) {
        if (relaxed && !this.sub.undeclared.size) break;
        this.relaxed = relaxed;
        const goal = this.goalTarget(state, track);
        this.cap = goal && !relaxed ? this.caps(state, goal) : {};
        if (goal) lastGoal = goal;
        if (!relaxed) strictGoal = goal;
        if (!goal) continue;
        this.needUndeclared = relaxed && !strictGoal;
        // Undeclared support only between the products the end state needs it for; if no plan exists
        // that way, anywhere (a last, weighted search)
        let allowedOptions = [null];
        // also when a strict end state exists but no order for it fit the budget (see lockstep/planner.py)
        if (relaxed) {
          const need = new Set([...this.undeclaredPairs(goal).values()].map(([a, b]) => this.product(a) + "|" + this.product(b)));
          for (const g of this.bridgeGaps(state, track, Object.fromEntries(Object.entries(goal).filter(([p]) => this.anchored(p))))) need.add(g);
          allowedOptions = need.size ? [need, null] : [null];
        }
        const aim = Object.fromEntries(Object.entries(goal).filter(([p]) => this.anchored(p)));
        const fullDeadline = this.deadline;
        for (let i = 0; i < allowedOptions.length; i++) {
          this.allowUndeclared(allowedOptions[i]);
          // keep time back for the last resort, so a cut-short plan is still a plan
          this.deadline = i < allowedOptions.length - 1 ? fullDeadline - LAST_RESORT_MS : fullDeadline;
          // Aim the lifecycle components at the chosen end state: the exact search first; if it runs
          // out of budget, weighted ones; then an open (untargeted) weighted search.
          // after strict searches that ran out of budget, the relaxed exact search would too: the faster one plans
          const attempts = i === 0 && !strictSpent ? [[aim, maxStates, 1.0, MAX_SUCCESSORS]] : [];
          for (const w of FAST_WEIGHTS) attempts.push([aim, FAST_STATES, w, FAST_SUCCESSORS]);
          attempts.push([{}, FAST_STATES, FAST_WEIGHTS[FAST_WEIGHTS.length - 1], FAST_SUCCESSORS]);
          this.fastSlices = 1;
          for (const [target, nStates, weight, work] of attempts) {
            // the exact search was too slow to finish: so would the closer weighted one; give its time on
            if (this.fastSlices > 1 && weight === FAST_WEIGHTS[0] && Object.keys(target).length) continue;
            this.target = target;
            let n;
            [chain, n] = this.searchTrack(state, track, nStates, weight, work);
            explored += n;
            if (chain) { approximate = approximate || weight !== 1.0; break; }
            if (weight === 1.0 && this.tooSlow) this.fastSlices = 2; // for the greedier searches that follow
          }
          this.fastSlices = 1;
          if (chain) { openRelaxed = openRelaxed || (allowedOptions[i] === null && allowedOptions.length > 1); break; }
        }
        this.allowUndeclared(null);
        this.deadline = fullDeadline;
        this.target = {};
        this.cap = {};
        this.needUndeclared = false;
        if (chain) { usedRelaxed = usedRelaxed || relaxed; break; }
        strictSpent = strictSpent || !relaxed;
      }
      if (!chain) {
        if (strictGoal || lastGoal) {
          problems.push(`A compatible end state exists for these ${track.size} components, but the search ran out of budget ` +
                        `before finding an order of deploys: ${[...track].sort().join(", ")}. Plan fewer at a time: a lockstep.yml ` +
                        "can `exclude:` pins you don't need planned, such as transitive ones from pip-compile.");
        } else problems.push(...this.diagnose(state, track));
        continue;
      }
      const label = this.osProduct && track.has(this.osProduct) || track.has("python") ? "server" : track.has("nodejs") ? "frontend build" : [...track].sort().join(", ");
      for (const [action, moved, nPrimary, next] of chain) {
        steps.push({ n: steps.length + 1, action, moves: moved, track: label, nPrimary, why: [], safe: [], because: [], untested: [], breaking: [], major: [] });
        state = next;
        states.push({ ...state });
      }
    }
    this.relaxed = usedRelaxed; // explain with the rules the plan was found under
    [steps, states] = this.mergeSteps(steps, states);
    [steps, states] = this.capSteps(steps, states);
    const plan = { stack: this.stack.name, until: this.until, targets: this.targets, start: { ...this.start },
                   end: problems.length ? null : state, steps, problems, explored, states, notes: [...this.notes] };
    this.explain(plan, states);
    if (approximate) {
      plan.notes.push("The shortest-plan search ran out of budget on this stack, so this plan comes from a faster " +
                      "search: every deploy is still checked, but a plan with fewer deploys may exist.");
    }
    if (openRelaxed) {
      plan.notes.push("No order that keeps the libraries on releases declaring what they run with fit in the search budget, so this plan comes from the last-resort search, which allows undeclared support anywhere: it leaves libraries where they are and flags each step TEST. A better plan probably upgrades them; plan fewer components at a time (\`exclude:\` in a lockstep.yml) so the full search can finish.");
    }
    const breaking = plan.steps.filter((s) => s.breaking.length);
    if (breaking.length) {
      const names = unique(breaking.flatMap((s) => s.breaking.map((x) => this.title(x.release))));
      const which = breaking.length === 1 ? `Step ${breaking[0].n} crosses` : `Steps ${breaking.map((s) => s.n).join(", ")} cross`;
      plan.notes.push(`${which} breaking releases (${names.join(", ")}). The packages declare those versions ` +
                      "compatible, but your code may have to change: follow the linked migration notes and test " +
                      `${breaking.length === 1 ? "that step" : "those steps"}.`);
    }
    const major = plan.steps.filter((s) => s.major.length);
    if (major.length) {
      const names = unique(major.flatMap((s) => s.major.map((x) => this.title(x.release))));
      const which = major.length === 1 ? `Step ${major[0].n} crosses` : `Steps ${major.map((s) => s.n).join(", ")} cross`;
      plan.notes.push(`${which} major versions with no migration notes in the graph (${names.join(", ")}): flagged ` +
                      "MAJOR; read their changelogs.");
    }
    const untested = plan.steps.filter((s) => s.untested.length);
    if (untested.length) {
      const pairs = [...new Set(untested.flatMap((s) => s.untested.map(([a, b]) => `${this.exact(a)} with ${this.title(b)}`)))].sort();
      const which = untested.length === 1 ? `Step ${untested[0].n} relies` : `Steps ${untested.map((s) => s.n).join(", ")} rely`;
      plan.notes.push(`No fully declared plan exists. ${which} on ${pairs.length} pair${pairs.length > 1 ? "s" : ""} ` +
                      `no release declares: ${pairs.join("; ")}. Test ${untested.length === 1 ? "it" : "them"}, or replace the package.`);
    }
    return plan;
  }

  title(n) { const r = this.rel(n); return `${r.title} ${r.cycle}`; }
  // The version the project pins, for the release it starts from, where the graph's node for it is part of a release
  // line named by a later patch (psycopg2-binary==2.8.5 is in the "2.8.6" node): computed by the CLI
  // (api.pinned_version) and carried as the component's `pinned`, as lockstep/planner.py's _start_title names it
  startTitle(n, start) {
    const p = this.product(n), pin = this.stack.components[p]?.pinned;
    return pin && start[p] === n ? `${this.rel(n).title} ${pin}` : this.title(n);
  }
  exact(n) {
    const r = this.rel(n);
    return ["library", "tool", "framework"].includes(r.kind) && r.latest && r.latest !== r.cycle ? `${r.title} ${r.latest}` : this.title(n);
  }
  eolText(n, eol) {
    return eol <= this.today ? `${this.title(n)} is past end of life (${eol}).`
      : `${this.title(n)} reaches end of life on ${eol}, before your goal date ${this.until}.`;
  }
  edgeText(a, b) {
    const c = this.sub.compat.get(a + "|" + b);
    if (c) return c.evidence;
    if (this.sub.undeclared.has(a + "|" + b) && !this.observed.has(a + "|" + b)) return "undeclared";
    return "runs today";
  }
  safeLine(a, b) {
    const ev = this.edgeText(a, b);
    if (ev === "undeclared") return `${this.exact(a)} with ${this.title(b)}: not declared, but allowed by its requirements (test it).`;
    return `${this.exact(a)} supports ${this.title(b)} (${ev}).`;
  }

  explain(plan, states) {
    const end = states[states.length - 1];
    plan.steps.forEach((step, i) => {
      const before = states[i], after = states[i + 1];
      const parts = step.moves.map(([a, b]) => this.product(a) === this.product(b) ? `${this.startTitle(a, states[0])} → ${this.rel(b).cycle}` : `${this.startTitle(a, states[0])} → ${this.title(b)}`);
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
          step.because.push({ release: a, reason, source: this.lockstepSource(a, step.moves.slice(0, k)) });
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
          // undeclared (its requirements allow it, its classifiers never named it), not unsupported (lockstep/planner.py)
          const verb = this.sub.undeclared.has(who + "|" + whom) ? "does not declare" : "does not support";
          step.why.push(`Must happen before step ${j + 1}: ${this.exact(who)} ${verb} ${this.title(whom)} (declares ${req.spec}; evidence: ${req.evidence}).`);
          step.because.push({ release: other, reason: `${this.title(who)} ${verb} ${this.title(whom)}`, source: req.source || "" });
        }
        if (p in plan.targets && b === end[p]) step.why.push(`You asked for ${this.rel(b).title} ${plan.targets[p]} or later.`);
        const whyNot = this.whyNotNext(p, b, after) || this.whyNotEnd(p, b, i, states, end);
        if (whyNot) { step.why.push(whyNot[0]); step.because.push(whyNot[1]); }
        if (step.action === "replace" && idx === 0) {
          const rep = this.sub.replaced[p];
          step.why.push(rep.note);
          step.because.push({ release: a, reason: "deprecated, replaced", source: rep.source });
        }
        if ((OS_PRODUCTS.includes(p) || this.stepwise(p)) && b !== end[p] && idx === 0) {
          const title = this.rel(b).title;
          if (OS_PRODUCTS.includes(p)) {
            step.why.push(`${title} upgrades go one ${p === "debian" ? "release" : "LTS"} at a time, so ${this.title(b)} is a stepping stone.`);
          } else {
            step.why.push(`${title}'s docs recommend upgrading one feature release at a time, so ${this.title(b)} is a stepping stone.`);
          }
          step.because.push({ release: b, reason: "stepping stone on the documented upgrade path", source: (this.sub.paths[p] || {}).source || "" });
        }
      });
      // Breaking releases crossed: declared compatible, but the API changes
      for (const [a, b] of step.moves) {
        for (const r of this.breaks(a, b)) {
          const rr = this.rel(r);
          step.breaking.push({ release: r, note: rr.breaking, source: rr.breaking_source });
          step.why.push(`Breaking release: ${rr.breaking}. The packages declare it compatible, but your code may have to change; test this step.`);
          step.because.push({ release: r, reason: `breaking release: ${rr.breaking}`, source: rr.breaking_source });
        }
      }
      // New major versions with no migration notes in the graph: semver says the API may change
      for (const [a, b] of step.moves) {
        const majors = this.majorsCrossed(a, b);
        if (majors.length) {
          step.major.push({ release: b, from: a, majors });
          const which = majors.length === 1 && this.rel(b).cycle.split(".")[0] === String(majors[0]) ? "is a new major version"
            : `crosses major version${majors.length > 1 ? "s" : ""} ${majors.join(", ")}`;
          // the same move crosses a breaking release with notes (OpenSlides' Pillow step): say which majors they cover
          const noted = [...new Set(this.breaks(a, b).map((r) => parseInt(/^\d+/.exec(this.rel(r).cycle)[0], 10)))].sort((x, y) => x - y);
          const notes = noted.length ? `the graph's migration notes cover only ${noted.join(", ")} (the breaking ` +
            `release${noted.length > 1 ? "s" : ""} above)` : "the graph has no migration notes for it";
          step.why.push(`Major version: ${this.title(a)} → ${this.title(b)} ${which}, and ${notes}: read the ` +
                        "changelog and test this step.");
        }
      }
      // Declared compatible now: every constraint touching a moved release holds in the new state
      for (const [, b] of step.moves) {
        const pb = this.product(b);
        for (const q of Object.keys(this.sub.requires[b] || {})) {
          const other = after[q];
          if (other) step.safe.push(this.safeLine(b, other));
        }
        for (const [q, c] of Object.entries(after)) {
          if (q === pb) continue;
          if ((this.sub.requires[c] || {})[pb]) step.safe.push(this.safeLine(c, b));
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
      const pb = this.undeclaredPairs(before);
      const newPairs = [...this.undeclaredPairs(after).entries()].filter(([k]) => !pb.has(k)).map(([, v]) => v)
        .sort(([a1, b1], [a2, b2]) => (a1 < a2 ? -1 : a1 > a2 ? 1 : b1 < b2 ? -1 : b1 > b2 ? 1 : 0));
      for (const [a, b] of newPairs) {
        const u = this.sub.undeclared.get(a + "|" + b);
        step.untested.push([a, b]);
        if (this.tolerated.has(a + "|" + b)) {
          const rs = this.sub.byProduct[this.product(a)];
          const nxt = rs.slice(rs.indexOf(a) + 1).find((r) => this.sub.compat.has(r + "|" + b));
          step.why.push(`Test this step: ${this.exact(a)} declares ${u.declared} by its classifiers only, not ${this.title(b)}; it sets no requires_python, so pip installs it there. Every release that declares ${this.title(b)} is past a breaking release (${this.title(this.breaks(a, nxt)[0])}), so the plan keeps it rather than make that change for a classifier.`);
        } else {
          step.why.push(`Test this step: ${this.exact(a)} does not declare ${this.title(b)} (it declares ${u.declared}), but its requirements allow it. No declared plan reaches the goal.`);
        }
        step.because.push({ release: b, reason: `${this.title(a)} does not declare ${this.title(b)}; untested`, source: u.source || "" });
      }
      if (!step.why.length) {
        // The search keeps undeclared pairs to the ones the end state needs; say which one this move avoids
        for (const [a] of step.moves) {
          const blocker = this.firstConflictLater(a, i, states, (x, y) => this.declaredOk(x, y));
          if (!blocker) continue;
          const [j, other, req] = blocker;
          const [who, whom] = req.a === a ? [a, other] : [other, a];
          step.why.push(`Must happen before step ${j + 1}: ${this.exact(who)} does not declare ${this.title(whom)} ` +
                        `(declares ${req.spec}; evidence: ${req.evidence}). Its requirements allow that pair, but the ` +
                        "plan avoids undeclared pairs where it can.");
          step.because.push({ release: other, reason: `${this.title(who)} does not declare ${this.title(whom)}`, source: req.source || "" });
          break;
        }
      }
      if (!step.why.length) step.why.push("Keeps the later steps compatible.");
      step.why = unique(step.why);
      step.safe = unique(step.safe);
      step.body = ["Why now:", ...step.why.map((w) => "- " + w), "", "Declared compatible:", ...step.safe.map((w) => "- " + w)].join("\n");
    });
  }

  whyNotNext(p, b, after) {
    // For a library that stops short of its newest release: what rules out the next one, right now?
    if (!["library", "tool"].includes(this.rel(b).kind)) return null;
    const rs = this.sub.byProduct[p] || [];
    if (!rs.includes(b) || rs.indexOf(b) + 1 >= rs.length) return null;
    const c = rs[rs.indexOf(b) + 1];
    for (const [q, other] of Object.entries(after)) {
      if (q === p) continue;
      let req = (this.sub.requires[c] || {})[q];
      if (req && !this.pairOk(c, other)) {
        return [`Why not ${this.exact(c)}: it does not support ${this.title(other)}, which the stack runs at this step (it declares ${req.spec}; evidence: ${req.evidence}).`,
                { release: c, reason: `${this.title(c)} does not support ${this.title(other)}`, source: req.source || "" }];
      }
      req = (this.sub.requires[other] || {})[p];
      if (req && !this.pairOk(other, c)) {
        return [`Why not ${this.exact(c)}: ${this.exact(other)}, which the stack runs at this step, does not support it (it declares ${req.spec}; evidence: ${req.evidence}).`,
                { release: c, reason: `${this.title(other)} does not support ${this.title(c)}`, source: req.source || "" }];
      }
    }
    const rc = this.rel(c);
    if (rc.breaking) {
      return [`Why not ${this.exact(c)}: it is a breaking release (${rc.breaking}), and the goal doesn't need it.`,
              { release: c, reason: `breaking release: ${rc.breaking}`, source: rc.breaking_source }];
    }
    return null;
  }

  whyNotEnd(p, b, i, states, end) {
    // For a database that moves short of its end release (bakerydemo-2021: PostgreSQL 9.6 -> 10, then 11, then 16): the
    // first step from this one on whose stack doesn't declare the end release (lockstep/planner.py _why_not_end)
    const e = end[p];
    if (this.rel(b).kind !== "database" || !e || e === b || this.provided[p] === "os") return null;
    for (let j = i; j < states.length - 1; j++) {
      for (const other of Object.values(states[j + 1])) {
        const req = (this.sub.requires[other] || {})[p];
        if (!req || this.declaredOk(other, e)) continue;
        const u = this.sub.undeclared.get(other + "|" + e);
        const said = u ? u.declared : req.spec;
        const fw = this.rel(other).title, db = this.rel(e).title;
        const text = `Why not ${this.title(e)} now: ${this.exact(other)}, which the stack runs at step ${j + 1}, ` +
          `doesn't declare it (${said}; evidence: ${req.evidence}).` +
          (req.evidence === "django-docs" ? ` Each ${fw} release's docs name the ${db} versions it supports, so the database ` +
            `moves up with ${fw} instead of jumping to ${this.title(e)} under ${fw} releases that never declared it.` : "");
        return [text, { release: other, reason: `${this.title(other)} does not declare ${this.title(e)}`, source: (u || req).source || "" }];
      }
    }
    return null;
  }

  lockstepSource(a, primaries) {
    for (const [a0, b0] of primaries) {
      const req = (this.sub.requires[a] || {})[this.product(b0)] || (this.sub.requires[b0] || {})[this.product(a)];
      if (req && req.source) return req.source;
    }
    return "";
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

  firstConflictLater(a, i, states, ok = (x, y) => this.pairOk(x, y)) {
    const p = this.product(a);
    for (let j = i + 1; j < states.length - 1; j++) {
      const st = { ...states[j + 1] };
      if (!(p in st)) continue;
      st[p] = a;
      for (const [q, req] of Object.entries(this.sub.requires[a] || {})) {
        const other = st[q];
        if (other && !ok(a, other)) return [j, other, req];
      }
      for (const other of Object.values(st)) {
        const req = (this.sub.requires[other] || {})[p];
        if (req && !ok(other, a)) return [j, other, req];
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
    // a package with no release for a line the goal needs (Flask-Script and Flask 2): name it, it is the blocker
    for (const p of [...track].sort()) {
      const a = start[p];
      for (const [, req] of Object.entries((a && this.sub.requires[a]) || {}).sort(([x], [y]) => (x < y ? -1 : x > y ? 1 : 0))) {
        const spec = req.spec || "";
        if (spec.includes("has no release for")) {
          out.push(`${this.title(a)} can't move past ${spec.split(" (")[0]}: ${spec.slice(spec.indexOf(" (") + 2).replace(/\)$/, "")}. ` +
                   `Replace or remove ${this.rel(a).title} first, then plan again.`);
        }
      }
    }
    if (!out.length) out.push(`No safe order found for ${[...track].sort().join(", ")}. Try a later goal date, or install the runtime yourself instead of from the OS.`);
    return out;
  }
}

export function planStack(rows, stack, until, targets = {}, today, opts = {}) {
  const sub = loadSubgraph(rows, Object.keys(stack.components));
  return new Planner(sub, stack, until, targets, today, opts).search();
}
