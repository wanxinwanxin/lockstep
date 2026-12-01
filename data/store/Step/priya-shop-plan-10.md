---
type: Step
action: upgrade
n: 10
name: priya-shop-plan-10
status: todo
summary: "Upgrade: webpack 4 → 5"
why: |-
  Must happen before step 11: webpack 4.47.0 does not support Node.js 26 (declares Node.js 8, 9, 10, 11, 12, 13, 14, 15, 16; evidence: issue-tracker).
BECAUSE:
  - reason: webpack 4 does not support Node.js 26
    source: https://github.com/webpack/webpack/issues/14532
    target: "[[Release/nodejs-26]]"
FROM:
  - "[[Release/webpack-4]]"
MOVES:
  - from: webpack-4
    target: "[[Release/webpack-5]]"
THEN:
  - "[[Step/priya-shop-plan-11]]"
---

Why now:
- Must happen before step 11: webpack 4.47.0 does not support Node.js 26 (declares Node.js 8, 9, 10, 11, 12, 13, 14, 15, 16; evidence: issue-tracker).

Safe because:
- webpack 5.113.0 supports Node.js 14 (engines).
