---
type: Step
action: upgrade
breaking:
  - |-
    webpack-5: webpack 5 removed automatic Node.js polyfills and changed its configuration (https://webpack.js.org/migrate/5/)
bumps: []
edits:
  - webpack@5.113.0
lockstep: false
major: []
n: 12
name: priya-shop-plan-12
outside_test: []
resolver: skipped
resolver_detail: |-
  not run: this step changes no Python package, so uv has nothing new to resolve; the npm packages' peer ranges aren't checked
status: todo
summary: "Upgrade: webpack 4 → 5"
track: frontend build
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 14: webpack 4.47.0 does not support Node.js 24 (declares Node.js 8–16; evidence: issue-tracker). Breaking release: webpack 5 removed automatic Node.js polyfills and changed its configuration. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: webpack 4 does not support Node.js 24
    source: https://github.com/webpack/webpack/issues/14532
    target: "[[Release/nodejs-24]]"
  - reason: |-
      breaking release: webpack 5 removed automatic Node.js polyfills and changed its configuration
    source: https://webpack.js.org/migrate/5/
    target: "[[Release/webpack-5]]"
FROM:
  - "[[Release/webpack-4]]"
MOVES:
  - from: webpack-4
    lockstep: false
    target: "[[Release/webpack-5]]"
THEN:
  - "[[Step/priya-shop-plan-13]]"
---

Pin:
- webpack@5.113.0

Why now:
- Must happen before step 14: webpack 4.47.0 does not support Node.js 24 (declares Node.js 8–16; evidence: issue-tracker).
- Breaking release: webpack 5 removed automatic Node.js polyfills and changed its configuration. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- webpack 5.113.0 supports Node.js 14 (engines).

Resolver:
- not run: this step changes no Python package, so uv has nothing new to resolve; the npm packages' peer ranges aren't checked
