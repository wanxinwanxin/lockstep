---
type: Release
cycle: "5"
deprecated: Node Sass is no longer supported. Please use `sass` or `sass-embedded` instead.
latest: 5.0.0
lts: false
name: node-sass-5
product: node-sass
registry_source: https://www.npmjs.com/package/node-sass/v/5.0.0
COMPATIBLE_WITH:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-10]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-12]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-14]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-15]]"
NEXT:
  - "[[Release/node-sass-6]]"
RELEASE_OF:
  - "[[Product/node-sass]]"
REQUIRES:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    spec: Node.js 10, 12, 14, 15
    target: "[[Product/nodejs]]"
---

node-sass 5, latest patch 5.0.0.
