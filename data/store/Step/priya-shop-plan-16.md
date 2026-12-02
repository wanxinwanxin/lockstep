---
type: Step
action: replace
breaking: []
bumps: []
lockstep: false
major: []
n: 16
name: priya-shop-plan-16
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Replace: node-sass 4 → Dart Sass (sass) 1.99"
track: frontend build
unchecked_pins: []
untested: false
unverified: false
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
  - "[[Step/priya-shop-plan-17]]"
---

Why now:
- Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement.

Declared compatible:
- Dart Sass (sass) 1.99.0 supports Node.js 14 (engines).

Resolver:
- uv resolves this step's whole pin set
