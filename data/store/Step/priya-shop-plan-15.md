---
type: Step
action: upgrade
lockstep: false
n: 15
name: priya-shop-plan-15
status: todo
summary: "Upgrade: webpack 4 → 5"
track: frontend build
untested: false
why: |-
  Must happen before step 17: webpack 4.47.0 does not support Node.js 24 (declares Node.js 8, 9, 10, 11, 12, 13, 14, 15, 16; evidence: issue-tracker).
BECAUSE:
  - reason: webpack 4 does not support Node.js 24
    source: https://github.com/webpack/webpack/issues/14532
    target: "[[Release/nodejs-24]]"
FROM:
  - "[[Release/webpack-4]]"
MOVES:
  - from: webpack-4
    lockstep: false
    target: "[[Release/webpack-5]]"
THEN:
  - "[[Step/priya-shop-plan-16]]"
---

Why now:
- Must happen before step 17: webpack 4.47.0 does not support Node.js 24 (declares Node.js 8, 9, 10, 11, 12, 13, 14, 15, 16; evidence: issue-tracker).

Safe because:
- webpack 5.113.0 supports Node.js 14 (engines).
