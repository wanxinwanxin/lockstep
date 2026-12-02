// A small node-link view in plain SVG (no library): nodes sit in columns, edges are curves with labels.
// Used for each step's proof and each "why" answer. Data comes from Cypher run against Relate in the tab.

const NS = "http://www.w3.org/2000/svg";
const esc = (s) => String(s ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));

/**
 * nodes: [{id, label, sub?, col, cls?}]  cls: target | ok | bad | soon | none | ghost | step | os
 * edges: [{from, to, label?, cls?}]       cls: ok | bad | test | ships | because | tolerated
 */
export function drawGraph(el, { nodes, edges, title }) {
  // On narrow screens (phones), a compact layout without optional nodes, scaled to the width
  const compact = (el.clientWidth || 1000) < 640;
  if (compact) {
    const drop = new Set(nodes.filter((n) => n.optional).map((n) => n.id));
    nodes = nodes.filter((n) => !drop.has(n.id));
    edges = edges.filter((e) => !drop.has(e.from) && !drop.has(e.to));
  }
  const NODE_W = compact ? 104 : 138, NODE_H = 38, COL_GAP = compact ? 38 : 92, ROW_GAP = 12, PAD = compact ? 6 : 14;
  const cols = [...new Set(nodes.map((n) => n.col))].sort((a, b) => a - b);
  const colIndex = new Map(cols.map((c, i) => [c, i]));
  const byCol = cols.map((c) => nodes.filter((n) => n.col === c));
  const maxRows = Math.max(1, ...byCol.map((c) => c.length));
  const width = PAD * 2 + cols.length * NODE_W + (cols.length - 1) * COL_GAP + (compact ? 64 : 64); // room for same-column curves and their labels
  const height = PAD * 2 + maxRows * NODE_H + (maxRows - 1) * ROW_GAP + 18;
  const pos = new Map();
  byCol.forEach((list, ci) => {
    const colH = list.length * NODE_H + (list.length - 1) * ROW_GAP;
    const top = PAD + 18 + (height - PAD * 2 - 18 - colH) / 2;
    list.forEach((n, ri) => pos.set(n.id, { x: PAD + ci * (NODE_W + COL_GAP), y: top + ri * (NODE_H + ROW_GAP) }));
  });
  let svg = `<svg xmlns="${NS}" viewBox="0 0 ${width} ${height}" width="${width}" height="${height}" role="img" aria-label="${esc(title || "graph")}">
    <defs>${["ok", "bad", "test", "ships", "because", "tolerated"].map((c) =>
      `<marker id="ar-${c}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="ah ${c}"/></marker>`).join("")}</defs>`;
  // edges first, under the nodes
  for (const e of edges) {
    const a = pos.get(e.from), b = pos.get(e.to);
    if (!a || !b) continue;
    const cls = e.cls || "ok";
    let d, lx, ly;
    if (a.x === b.x) {
      const x = a.x + NODE_W, y1 = a.y + NODE_H / 2, y2 = b.y + NODE_H / 2, bend = compact ? 28 : 46;
      d = `M${x},${y1} C${x + bend},${y1} ${x + bend},${y2} ${x},${y2}`;
      lx = x + bend * 0.75; ly = (y1 + y2) / 2;
    } else {
      const fwd = a.x < b.x;
      const x1 = fwd ? a.x + NODE_W : a.x, x2 = fwd ? b.x : b.x + NODE_W;
      const y1 = a.y + NODE_H / 2, y2 = b.y + NODE_H / 2, mx = (x1 + x2) / 2;
      d = `M${x1},${y1} C${mx},${y1} ${mx},${y2} ${x2},${y2}`;
      lx = mx; ly = (y1 + y2) / 2;
    }
    svg += `<path d="${d}" class="edge ${cls}" marker-end="url(#ar-${cls})"><title>${esc(e.title || e.label || "")}</title></path>`;
    if (e.label) svg += `<text x="${lx}" y="${ly - 4}" class="elabel ${cls}" text-anchor="middle">${esc(e.label)}</text>`;
  }
  for (const n of nodes) {
    const p = pos.get(n.id);
    svg += `<g class="gnode ${n.cls || "none"}" transform="translate(${p.x},${p.y})"><title>${esc(n.title || n.label)}</title>
      <rect width="${NODE_W}" height="${NODE_H}" rx="8"/>
      <text x="${NODE_W / 2}" y="${n.sub ? 17 : 25}" text-anchor="middle" class="nlabel">${esc(n.label)}</text>
      ${n.sub ? `<text x="${NODE_W / 2}" y="31" text-anchor="middle" class="nsub">${esc(n.sub)}</text>` : ""}</g>`;
  }
  // column captions
  const caps = nodes.reduce((m, n) => (n.colCaption && !m.has(n.col) ? m.set(n.col, n.colCaption) : m), new Map());
  for (const [c, cap] of caps) {
    svg += `<text x="${PAD + colIndex.get(c) * (NODE_W + COL_GAP) + NODE_W / 2}" y="${PAD + 4}" text-anchor="middle" class="ccap">${esc(cap)}</text>`;
  }
  svg += "</svg>";
  el.innerHTML = svg;
  el.classList.toggle("fit", compact);
  // Scaled to fit, but never below 85%: labels stay readable on a phone, and a wide drawing scrolls inside its box
  const svgEl = el.querySelector("svg");
  if (compact && svgEl) svgEl.style.minWidth = `${Math.round(width * 0.85)}px`;
  // say so when the drawing is wider than the screen: it scrolls inside its box, and the right side is easy to miss
  const hint = el.previousElementSibling && el.previousElementSibling.classList.contains("ghint") ? el.previousElementSibling : null;
  const wide = el.scrollWidth > el.clientWidth + 4;
  if (wide && !hint) el.insertAdjacentHTML("beforebegin", `<div class="ghint">The drawing is wider than the screen: scroll it sideways →</div>`);
  if (!wide && hint) hint.remove();
}

export const LEGEND = `<div class="glegend">
  <span><i class="ln ok"></i>COMPATIBLE_WITH</span><span><i class="ln bad"></i>REQUIRES not met</span>
  <span><i class="ln test"></i>UNDECLARED (test it)</span><span><i class="ln tolerated"></i>runs together today</span>
  <span><i class="ln ships"></i>SHIPS</span><span><i class="ln because"></i>BECAUSE</span></div>`;
