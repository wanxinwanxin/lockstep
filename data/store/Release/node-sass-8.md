---
type: Release
cycle: "8"
deprecated: Node Sass is no longer supported. Please use `sass` or `sass-embedded` instead.
latest: 8.0.0
lts: false
name: node-sass-8
product: node-sass
registry_source: https://www.npmjs.com/package/node-sass/v/8.0.0
COMPATIBLE_WITH:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-14]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-16]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-18]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-19]]"
NEXT:
  - "[[Release/node-sass-9]]"
RELEASE_OF:
  - "[[Product/node-sass]]"
REQUIRES:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    spec: Node.js 14, 16, 18, 19
    target: "[[Product/nodejs]]"
---

node-sass 8, latest patch 8.0.0.
