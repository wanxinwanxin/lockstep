---
type: Step
action: upgrade
breaking: []
lockstep: false
n: 17
name: priya-shop-plan-17
status: todo
summary: "Upgrade: Node.js 14 → 24"
track: frontend build
untested: false
unverified: false
why: Node.js 14 is past end of life (2023-04-30).
BECAUSE:
  - reason: end of life 2023-04-30
    source: https://endoflife.date/nodejs
    target: "[[Release/nodejs-14]]"
FROM:
  - "[[Release/nodejs-14]]"
MOVES:
  - from: nodejs-14
    lockstep: false
    target: "[[Release/nodejs-24]]"
---

Why now:
- Node.js 14 is past end of life (2023-04-30).

Declared compatible:
- Dart Sass (sass) 1.99.0 supports Node.js 24 (engines).
- webpack 5.113.0 supports Node.js 24 (engines).
