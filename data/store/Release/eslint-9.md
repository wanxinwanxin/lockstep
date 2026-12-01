---
type: Release
breaking: ESLint 9 uses the flat config file (eslint.config.js) by default
breaking_source: https://eslint.org/docs/latest/use/migrate-to-9.0.0
cycle: "9"
deprecated: This version is no longer supported. Please see https://eslint.org/version-support for other options.
eol:
  __type: date
  value: 2026-08-06
eol_source: https://endoflife.date/eslint
latest: 9.39.5
lts: false
name: eslint-9
product: eslint
registry_source: https://www.npmjs.com/package/eslint/v/9.39.5
released:
  __type: date
  value: 2024-04-05
COMPATIBLE_WITH:
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-18]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-20]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-21]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-22]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-23]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-24]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-25]]"
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    target: "[[Release/nodejs-26]]"
NEXT:
  - "[[Release/eslint-10]]"
RELEASE_OF:
  - "[[Product/eslint]]"
REQUIRES:
  - evidence: engines
    source: https://www.npmjs.com/package/eslint/v/9.39.5
    spec: Node.js ^18.18.0 || ^20.9.0 || >=21.1.0 (engines)
    target: "[[Product/nodejs]]"
---

ESLint 9, latest patch 9.39.5, released 2024-04-05, end of life 2026-08-06. Breaking release: ESLint 9 uses the flat config file (eslint.config.js) by default (https://eslint.org/docs/latest/use/migrate-to-9.0.0).
