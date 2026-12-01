---
type: Step
action: replace
lockstep: false
n: 11
name: priya-shop-plan-11
status: todo
summary: "Replace: node-sass 4 → Dart Sass (sass) 1.99"
track: frontend build
untested: false
why: Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement.
BECAUSE:
  - reason: deprecated, replaced
    source: https://www.npmjs.com/package/node-sass
    target: "[[Release/node-sass-4]]"
FROM:
  - "[[Release/node-sass-4]]"
MOVES:
  - from: node-sass-4
    lockstep: false
    target: "[[Release/sass-1.99]]"
THEN:
  - "[[Step/priya-shop-plan-12]]"
---

Why now:
- Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement.

Safe because:
- Dart Sass (sass) 1.99.0 supports Node.js 14 (engines).
