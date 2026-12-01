// Record the Lockstep demo video with Playwright: real pages, real Relate (WebAssembly), captions.
//
//   npm i --no-save playwright@1.64.0 && npx playwright install chromium
//   .venv/bin/python video/build_scenes.py          # refresh the CLI output the terminal scenes replay
//   node video/record.mjs [ffmpeg]                   # writes video/demo.mp4 (needs an ffmpeg with libx264)
//
// Serves the repo root locally, so the explorer runs from web/ exactly as on GitHub Pages.
import { chromium } from "playwright";
import { execFileSync } from "node:child_process";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const ffmpeg = process.argv[2] || "ffmpeg";
const W = 1280, H = 720;
const types = { ".html": "text/html", ".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css",
                ".json": "application/json", ".wasm": "application/wasm", ".md": "text/plain; charset=utf-8", ".png": "image/png" };

const server = http.createServer((req, res) => {
  let p = decodeURIComponent(req.url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const f = path.join(root, p);
  if (!f.startsWith(root) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { "Content-Type": types[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});
await new Promise((r) => server.listen(0, r));
const base = `http://localhost:${server.address().port}`;

// Caption bar and a visible cursor, injected into every page
const overlay = () => {
  const css = `
    #__cap { position: fixed; left: 0; right: 0; bottom: 24px; margin: 0 auto; width: fit-content; max-width: 1100px; z-index: 2147483647;
      background: rgba(12, 14, 20, .9); color: #fff; font: 600 25px/1.38 system-ui, -apple-system, "Segoe UI", sans-serif;
      padding: 13px 24px; border-radius: 12px; box-shadow: 0 8px 30px rgba(0,0,0,.35); transition: opacity .35s; opacity: 0;
      text-align: center; pointer-events: none; }
    #__cap em { color: #b197fc; font-style: normal; }
    #__cur { position: fixed; width: 20px; height: 20px; margin: -10px 0 0 -10px; border-radius: 50%; z-index: 2147483646;
      background: rgba(255, 196, 0, .55); border: 2px solid #fff; box-shadow: 0 0 0 2px rgba(0,0,0,.35); pointer-events: none;
      transition: transform .15s; left: -40px; top: -40px; }
    #__cur.down { transform: scale(.7); background: rgba(255, 120, 0, .8); }`;
  const add = () => {
    if (document.getElementById("__cap")) return;
    const st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
    const cap = document.createElement("div"); cap.id = "__cap"; document.body.appendChild(cap);
    const cur = document.createElement("div"); cur.id = "__cur"; document.body.appendChild(cur);
    document.addEventListener("mousemove", (e) => { cur.style.left = e.clientX + "px"; cur.style.top = e.clientY + "px"; }, true);
    document.addEventListener("mousedown", () => cur.classList.add("down"), true);
    document.addEventListener("mouseup", () => cur.classList.remove("down"), true);
  };
  window.__caption = (html) => { add(); const c = document.getElementById("__cap"); c.innerHTML = html || ""; c.style.opacity = html ? 1 : 0; };
  if (document.readyState !== "loading") add(); else document.addEventListener("DOMContentLoaded", add);
};

const browser = await chromium.launch();
const context = await browser.newContext({
  viewport: { width: W, height: H }, deviceScaleFactor: 1, colorScheme: "light",
  recordVideo: { dir: path.join(root, "video", "raw"), size: { width: W, height: H } },
});
await context.addInitScript(overlay);
const page = await context.newPage();
const errors = [];
page.on("pageerror", (e) => errors.push(e.message));

const sleep = (ms) => page.waitForTimeout(ms);
const caption = (html) => page.evaluate((h) => window.__caption(h), html);
let mouse = { x: W / 2, y: H / 2 };
async function moveTo(x, y, steps = 18) { await page.mouse.move(x, y, { steps }); mouse = { x, y }; }
async function clickSel(sel) {
  const box = await (await page.$(sel)).boundingBox();
  await moveTo(box.x + box.width / 2, box.y + box.height / 2);
  await sleep(150);
  await page.mouse.down(); await sleep(90); await page.mouse.up();
}
async function scrollTo(sel, offset = 80) {
  await page.evaluate(([s, o]) => {
    const el = document.querySelector(s);
    window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - o, behavior: "smooth" });
  }, [sel, offset]);
  await sleep(900);
}
const t0 = Date.now();
const mark = (name) => console.log(`${((Date.now() - t0) / 1000).toFixed(1).padStart(6)} s  ${name}`);

// 1. The problem
mark("title");
await page.goto(`${base}/video/scenes/card.html`);
await caption("An app went live in 2020 and was never upgraded.");
await sleep(2200);
await page.evaluate(() => window.reveal("stack"));
await sleep(2600);
await page.evaluate(() => window.reveal("q"));
await caption("Each upgrade depends on others. A coding agent finds them one failed <code>pip install</code> at a time.");
await sleep(3800);

// 2. The CLI: status and why
mark("cli");
await page.goto(`${base}/video/scenes/term.html`);
const g = JSON.parse(fs.readFileSync(path.join(root, "web", "graph.json")));
const nReleases = g.nodes.Release.length;
const nCompat = Object.values(g.rels.COMPATIBLE_WITH).reduce((n, list) => n + list.length, 0);
await caption(`Lockstep: a <em>Relate</em> graph of ${nReleases} releases and ${nCompat.toLocaleString("en-US")} compatibility edges, from public sources`);
await page.evaluate(() => window.playCli(0));
await sleep(3500);
await page.evaluate(() => window.clearTerm());
await caption("Why can't it just move to Django 5.2? The answer is a path through the graph.");
await page.evaluate(() => window.playCli(1));
await sleep(5500);

// 3. The explorer: Relate WebAssembly in the tab
mark("explorer");
await page.goto(`${base}/web/`);
await page.evaluate(() => { document.documentElement.style.zoom = "1.1"; });
await caption("The explorer runs Relate in the browser tab (WebAssembly)");
await page.waitForFunction(() => /ready/.test(document.querySelector("#engine-dot").className), null, { timeout: 90000 });
await sleep(1200);
// Find steps by what they do, not by number
const colOf = (text) => page.evaluate((t) =>
  [...document.querySelectorAll(".chart .hdr")].find((h) => (h.getAttribute("title") || "").includes(t))?.dataset.col, text);
const nSteps = await page.evaluate(() => document.querySelectorAll(".chart .hdr").length - 1);
const gunicornCol = await colOf("Gunicorn");
const ubuntuCol = await colOf("Ubuntu 20.04");
const bridgeCol = await colOf("→ 3.15.1");
await scrollTo(".chart-wrap", 10);
await caption(`The plan: ${nSteps} deploys. Each column is a stack the graph proves compatible.`);
await sleep(3800);
await clickSel(`.chart .hdr[data-col="${gunicornCol}"]`);
await caption(`Gunicorn early: 20.0 doesn't declare Python 3.10, which arrives with Ubuntu 22.04 in step ${ubuntuCol}`);
await sleep(1200);
await scrollTo("#detail", 20);
await sleep(3600);
await scrollTo(".chart-wrap", 10);
await clickSel(`.chart .hdr[data-col="${bridgeCol}"]`);
await caption(`Step ${bridgeCol}: DRF 3.15.1, not the latest. It is the only DRF release that runs on Django 3.2 <em>and</em> 4.2.`);
await sleep(2600);
await scrollTo("#detail", 20);
await caption("Why not 3.15.2? The graph says: it doesn't support Django 3.2, which the stack still runs.");
await sleep(3400);
await scrollTo("#step-graph", 150);
await caption("The step, drawn from the graph: what moves in, what it runs with, and what was ruled out");
await sleep(5000);
await scrollTo("#detail .proof:last-child", 260);
await caption("Every step is checked live: a Cypher query in Relate, milliseconds, in the tab");
await sleep(3000);

// 4. Plan in the tab, and why
mark("replan");
await scrollTo(".controls", 10);
await clickSel("#goal");
await page.fill("#goal", "2028-12-01");
await caption("Change the goal date, and the planner recomputes the whole plan here, over the same graph");
await sleep(1200);
await clickSel("#replan");
await page.waitForFunction(() => /Planned in this tab/.test(document.querySelector("#chart-goal").textContent), null, { timeout: 60000 });
await sleep(4200);
await scrollTo(".why", 20);
await clickSel("#why-go");
await caption("Why not jump straight to Django 5.2? <em>REQUIRES</em> Python 3.10+, but Ubuntu 20.04 <em>SHIPS</em> 3.8");
await sleep(5200);

// 5. The agent
mark("agent");
await page.goto(`${base}/video/scenes/term.html`);
await caption("For coding agents: MCP tools and a Claude Code skill. Replay of a real session:");
await page.evaluate(() => window.playAgent());
await caption("Claude scans the app, saves the plan in the graph, does step 1 only, and marks it done");
await sleep(5000);

// 5b. The measurement
mark("eval");
await page.goto(`${base}/video/scenes/card.html?mode=eval`);
await caption("");
await sleep(8000);

// 6. The store
mark("store");
await page.goto(`${base}/video/scenes/file.html?path=data/store/Step/priya-shop-plan-${bridgeCol}.md&lines=34`);
await caption("The store is a markdown-vault directory in the repo. Every step and its <em>BECAUSE</em> edges are a readable file.");
await sleep(6500);

// 7. End
mark("end");
await page.goto(`${base}/video/scenes/card.html?mode=end`);
await caption("");
await sleep(4500);
mark("done");

const video = page.video();
await context.close();
await browser.close();
server.close();
const raw = await video.path();
const out = path.join(root, "video", "demo.mp4");
execFileSync(ffmpeg, ["-y", "-loglevel", "error", "-i", raw, "-c:v", "libx264", "-preset", "slow", "-crf", "20",
                      "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", "30", out]);
fs.rmSync(path.join(root, "video", "raw"), { recursive: true, force: true });
console.log("wrote", out, errors.length ? `(page errors: ${errors.join("; ")})` : "");
