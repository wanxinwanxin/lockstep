---
type: Step
action: upgrade
n: 11
name: priya-shop-plan-11
status: todo
summary: "Upgrade: Node.js 14 → 26"
why: Node.js 14 is past end of life (2023-04-30).
BECAUSE:
  - reason: end of life 2023-04-30
    source: https://endoflife.date/nodejs
    target: "[[Release/nodejs-14]]"
FROM:
  - "[[Release/nodejs-14]]"
MOVES:
  - from: nodejs-14
    target: "[[Release/nodejs-26]]"
---

Why now:
- Node.js 14 is past end of life (2023-04-30).

Safe because:
- Dart Sass (sass) 1.99.0 supports Node.js 26 (engines).
- webpack 5.113.0 supports Node.js 26 (engines).
