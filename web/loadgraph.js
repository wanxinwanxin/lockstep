// Load web/graph.json (exported from the Relate store by `lockstep export-web`) into an in-memory Relate database.
// Nodes go in with UNWIND ... CREATE; relationships are matched by the internal ids those creates return,
// which is about twice as fast as matching by name.
export async function loadGraph(db, g, onProgress = () => {}) {
  const run = (cypher, params) => {
    const res = JSON.parse(db.execute(cypher, params ? JSON.stringify(params) : null));
    if (res.error) throw new Error(res.error);
    return res.rows;
  };
  const ids = {};
  let nodes = 0, rels = 0;
  // the status shows a running count against the total, so a number read mid-load (14,499) isn't taken for the size
  const total = Object.values(g.rels).reduce((n, groups) => n + Object.values(groups).reduce((m, l) => m + l.length, 0), 0);
  for (const label of Object.keys(g.nodes)) {
    run(`CREATE INDEX ${label.toLowerCase()}_name IF NOT EXISTS FOR (n:${label}) ON (n.name)`);
    const rows = run(`UNWIND $rows AS row CREATE (n:${label}) SET n = row RETURN n.name AS name, id(n) AS id`, { rows: g.nodes[label] });
    ids[label] = Object.fromEntries(rows.map((r) => [r.name, r.id]));
    nodes += rows.length;
  }
  run(`MATCH (r:Release) SET r.eol = CASE WHEN r.eol IS NULL THEN null ELSE date(r.eol) END,
       r.released = CASE WHEN r.released IS NULL THEN null ELSE date(r.released) END`);
  run(`MATCH (p:Plan) SET p.until = date(p.until), p.created = date(p.created)`);
  const BATCH = 3000;
  for (const [type, groups] of Object.entries(g.rels)) {
    for (const [key, list] of Object.entries(groups)) {
      const [al, bl] = key.split(">");
      for (let i = 0; i < list.length; i += BATCH) {
        const chunk = list.slice(i, i + BATCH).map((x) => ({ a: ids[al][x.a], b: ids[bl][x.b], p: x.p }));
        run(`UNWIND $rows AS row MATCH (a) WHERE id(a) = row.a MATCH (b) WHERE id(b) = row.b
             CREATE (a)-[r:${type}]->(b) SET r = coalesce(row.p, {})`, { rows: chunk });
        rels += chunk.length;
        onProgress(rels, total);
        await new Promise((r) => setTimeout(r, 0));
      }
    }
  }
  return { nodes, rels };
}
