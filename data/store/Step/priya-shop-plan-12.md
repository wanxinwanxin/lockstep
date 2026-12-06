---
type: Step
action: replace
breaking: []
bumps: []
edits:
  - sass@1.99.0
lockstep: false
major: []
n: 12
name: priya-shop-plan-12
outside_test: []
resolver: skipped
resolver_detail: |-
  not run: this step changes no Python package, so uv has nothing new to resolve; the npm packages' peer ranges aren't checked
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
  - "[[Step/priya-shop-plan-13]]"
---

Pin:
- sass@1.99.0

Why now:
- Node Sass is deprecated (npm deprecation notice and README). Dart Sass, the `sass` package, is the drop-in replacement.

Declared compatible:
- Dart Sass (sass) 1.99.0 supports Node.js 14 (engines).

Resolver:
- not run: this step changes no Python package, so uv has nothing new to resolve; the npm packages' peer ranges aren't checked
