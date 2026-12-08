// Record the Lockstep demo video with Playwright: real pages, real Relate (WebAssembly), captions.
//
//   npm i --no-save playwright@1.64.0 && npx playwright install chromium
//   .venv/bin/python video/build_scenes.py          # refresh the CLI output the terminal scenes replay
//   node video/record.mjs [ffmpeg]                   # pass 1: writes video/narration/lines.json (and a silent video)
//   python video/narrate.py <python-with-piper> <voice.onnx>   # one clip per line, spoken offline by Piper
//   node video/record.mjs [ffmpeg]                   # pass 2: scenes wait for their clips; writes video/demo.mp4
//                                                    # with the narration mixed in (needs an ffmpeg with libx264, aac)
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

// Narration: each say() shows a caption and, on pass 2, its spoken clip (video/narration/NN.wav) starts with it.
// The next say() waits until the current clip has finished, so scenes stretch to fit what is said.
const NARR = path.join(root, "video", "narration");
const durFile = path.join(NARR, "durations.json");
const durations = fs.existsSync(durFile) ? JSON.parse(fs.readFileSync(durFile)) : null;
const lines = [], timeline = [];
let speakingUntil = 0;
async function waitSpeech(extra = 0) { const ms = speakingUntil + extra - Date.now(); if (ms > 0) await sleep(ms); }
async function say(html, spoken) {
  await waitSpeech(150);
  const n = lines.length;
  lines.push(spoken || html.replace(/<[^>]+>/g, ""));
  await caption(html);
  const d = durations ? durations[n] : null;
  if (d) { timeline.push({ n, t: (Date.now() - t0) / 1000 }); speakingUntil = Date.now() + d * 1000 + 250; }
}

// 1. The problem
mark("title");
await page.goto(`${base}/video/scenes/card.html`);
await say("An app went live in 2020 and was never upgraded.", "An app went live in twenty twenty, and was never upgraded.");
await sleep(1400);
await page.evaluate(() => window.reveal("stack"));
await sleep(1200);
await page.evaluate(() => window.reveal("q"));
await say("Five parts are past end of life, and webpack 4 before 4.47.0 breaks on newer Node.js. In what order do you upgrade them?",
          "Five parts are past end of life, and webpack four, before four forty seven, breaks on newer Node. In what order do you upgrade them?");
await sleep(1500);

// 2. The CLI: status and why
mark("cli");
await waitSpeech();  // the title card stays while its narration finishes; the terminal never sits empty
await page.goto(`${base}/video/scenes/term.html`);
const g = JSON.parse(fs.readFileSync(path.join(root, "video", "scenes", "data.json"))).graph;  // the whole store
await say(`Lockstep is a <em>Relate</em> graph: ${g.products} products, ${g.releases.toLocaleString("en-US")} releases and ${g.compat.toLocaleString("en-US")} compatibility edges, from public sources.`,
          "Lockstep builds a Relate graph of releases, and the compatibility edges between them, from public sources.");
await page.evaluate(() => window.playCli(0));
await sleep(1500);
await waitSpeech();
await page.evaluate(() => window.clearTerm());
await say("Why can't it move straight to Django 5.2? The answer is a path through the graph.",
          "Why can't it move straight to Django five point two? The answer is a path through the graph.");
await page.evaluate(() => window.playCli(1));
await sleep(2600);  // time to read the why answer

// 3. The explorer: Relate WebAssembly in the tab
mark("explorer");
await page.goto(`${base}/web/`);
await page.evaluate(() => { document.documentElement.style.zoom = "1.1"; });
await say("The explorer runs Relate itself, in the browser tab.");
await page.waitForFunction(() => /ready/.test(document.querySelector("#engine-dot").className), null, { timeout: 90000 });
// Find steps by what they do, not by number
const colOf = (text) => page.evaluate((t) =>
  [...document.querySelectorAll(".chart .hdr")].find((h) => (h.getAttribute("title") || "").includes(t))?.dataset.col, text);
const nSteps = await page.evaluate(() => document.querySelectorAll(".chart .hdr").length - 1);
const bridgeCol = await colOf("→ 3.15.1");
const lastOsCol = await colOf("Ubuntu 22.04 → 24.04");
await scrollTo(".chart-wrap", 10);
await say(`The plan: ${nSteps} deploys. Every pair of releases a step changes is declared compatible by the packages, or flagged.`,
          `The plan: ${nSteps} deploys. Every pair a step changes is declared compatible, or flagged.`);
await sleep(1500);
await waitSpeech();
await clickSel(`.chart .hdr[data-col="${bridgeCol}"]`);
await say(`Step ${bridgeCol}, the bridge: DRF 3.15.1, not the latest, but the newest release that runs on Django 3.2 <em>and</em> 4.2. It crosses DRF 3.14, a breaking release, so it deploys alone, flagged BREAKING.`,
          `Step ${bridgeCol}, the bridge: the newest REST framework release that runs on the old and the new Django, flagged breaking.`);
await sleep(1200);
await scrollTo("#detail", 20);
await waitSpeech();
await scrollTo("#step-graph", 150);
await say("Each step is drawn from the graph: what moves in, what it runs with, and what was ruled out.");
await sleep(1500);
await waitSpeech();
await scrollTo(".chart-wrap", 10);
await clickSel(`.chart .hdr[data-col="${lastOsCol}"]`);
await say("A step that crosses a breaking release, like Python 3.12, is flagged BREAKING, with its migration notes.",
          "Steps that cross a breaking release, like Python three twelve, are flagged.");
await sleep(1500);

// 4. A real lockstep step
mark("lockstep");
await waitSpeech();
await caption("");
await page.evaluate(() => window.scrollTo({ top: 0, behavior: "smooth" }));
await sleep(300);
await clickSel('#stack-tabs button:has-text("dashboard-2022")');
// the narration starts as the example opens and the cursor heads for the step, so the scene change isn't silent
await say("A real lockstep: Ubuntu 24.04 moves Node.js from 12 to 18 at once, and no react-scripts release runs on both.",
          "A real lockstep: Ubuntu twenty four oh four moves Node from twelve to eighteen at once, and no react scripts release runs on both.");
await sleep(400);
const lockCol = await colOf("in lockstep");
await scrollTo(".chart-wrap", 10);
await clickSel(`.chart .hdr[data-col="${lockCol}"]`);
await sleep(2500);

// 5. The agent
mark("agent");
await waitSpeech();
await page.goto(`${base}/video/scenes/term.html`);
// the session planned the same stack on Dec 1, before later graph fixes: name both counts, so its 17 doesn't contradict today's
await say(`For coding agents: MCP tools and a Claude Code skill. A real session from Dec 1 (its plan then: 17 deploys; today: ${nSteps}), replayed:`,
          "For coding agents: M C P tools and a skill. A real session, replayed.");
const replay = page.evaluate(() => window.playAgent());  // the session plays on while the narration describes it
await say("Claude plans, sees step 1 crosses a breaking Pillow release, checks the code, then does the step and marks it done.",
          "Claude plans, sees that step one crosses a breaking Pillow release, checks the code, then does the step and marks it done.");
await replay;
await sleep(1500);

// 6. Proof by installing
mark("proof");
await waitSpeech();
await page.goto(`${base}/video/scenes/card.html?mode=proof`);
const proof = JSON.parse(fs.readFileSync(path.join(root, "proof", "latest.json")));
const ran = proof.repos.reduce((n, r) => n + r.deployed, 0), planned = proof.repos.reduce((n, r) => n + r.stacks, 0);
const words = { 50: "fifty", 51: "fifty one", 49: "forty nine", 58: "fifty eight", 64: "sixty four", 65: "sixty five", 66: "sixty six", 67: "sixty seven", 68: "sixty eight", 69: "sixty nine", 70: "seventy", 71: "seventy one", 72: "seventy two" };
const nRepos = ["no", "one", "two", "three", "four"][proof.repos.length] || String(proof.repos.length);
// what the stacks are: bakerydemo's run as fresh sites from its Wagtail template, and its own code breaks at three steps
const bakery = proof.repos.find((r) => r.stack === "bakerydemo-2021");
const fresh = bakery ? ` (${bakery.stacks} of them fresh Wagtail template sites; bakerydemo's own 2021 code breaks at three steps, now flagged)` : "";
await say(`Proof by installing: CI deploys every planned stack of ${nRepos} real repos. ${ran === planned ? `All ${planned}` : `${ran} of ${planned}`} install and run${fresh}.`,
          `C I deploys every planned stack of ${nRepos} real repos. ${ran === planned ? `All ${words[planned] || planned}` : `${ran} of ${planned}`} install and run.`);
await sleep(3000);

// 6b. check on a repo from the Dec 8 claim sweep, re-checked on the final code, replayed (video/check-replay.json)
mark("check");
await waitSpeech();
await page.goto(`${base}/video/scenes/term.html`);
await say("<code>lockstep check</code> on a real repo: <em>Safe</em> only where the app started; <em>Unverified</em>, with the reason, where it couldn't. (A repo from the Dec 8 claim sweep, re-checked on the final code, replayed.)",
          "Check, on a real repo: safe only where the app started; unverified, with the reason, elsewhere.");
await page.evaluate(() => window.playCheck());
await waitSpeech(1000);  // the Safe: and Unverified: lines stay on screen a moment after the line ends

// 7. The agent eval
mark("eval");
await waitSpeech();
await page.goto(`${base}/video/scenes/card.html?mode=eval`);
await say("In an agent eval, <code>uv pip compile</code> failed 4 of 69 stacks planned without Lockstep, none with it.",
          "In an agent eval, uv failed four of sixty nine stacks planned without Lockstep, and none with it.");
await sleep(3000);

// 8. The store
mark("store");
await waitSpeech();
await page.goto(`${base}/video/scenes/file.html?path=data/store/Step/priya-shop-plan-${bridgeCol}.md&lines=34`);
await say("The store is a markdown-vault directory in the repo. Every step and its <em>BECAUSE</em> edges are a readable file.",
          "The store is a markdown vault in the repo: every step, and why, is a readable file.");
await sleep(2500);

// 9. End
mark("end");
await waitSpeech();
await page.goto(`${base}/video/scenes/card.html?mode=end`);
await say("", "");
await say("Lockstep. Built by Xin Wan, with Claude as AI teammate.");
await sleep(1500);
await waitSpeech(400);
mark("done");

const video = page.video();
await context.close();
await browser.close();
server.close();
const raw = await video.path();
const out = path.join(root, "video", "demo.mp4");
fs.mkdirSync(NARR, { recursive: true });
fs.writeFileSync(path.join(NARR, "lines.json"), JSON.stringify(lines.map((text, n) => ({ n, text })), null, 1) + "\n");
const clips = timeline.filter(({ n }) => lines[n] && fs.existsSync(path.join(NARR, `${String(n).padStart(2, "0")}.wav`)));
const args = ["-y", "-loglevel", "error", "-i", raw];
for (const { n } of clips) args.push("-i", path.join(NARR, `${String(n).padStart(2, "0")}.wav`));
if (clips.length) {
  const mix = clips.map(({ t }, i) => `[${i + 1}]adelay=${Math.round(t * 1000)}:all=1[a${i}]`).join(";") + ";" +
              clips.map((_, i) => `[a${i}]`).join("") + `amix=inputs=${clips.length}:normalize=0:duration=longest[aout]`;
  args.push("-filter_complex", mix, "-map", "0:v", "-map", "[aout]", "-c:a", "aac", "-b:a", "128k");
}
args.push("-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", "30", out);
execFileSync(ffmpeg, args);
fs.rmSync(path.join(root, "video", "raw"), { recursive: true, force: true });
console.log("wrote", out, clips.length ? `with ${clips.length} narration clips` : "(silent: run video/narrate.py, then record again)",
            errors.length ? `(page errors: ${errors.join("; ")})` : "");
