---
type: Release
cycle: "6"
deprecated: Node Sass is no longer supported. Please use `sass` or `sass-embedded` instead.
latest: 6.0.1
lts: false
name: node-sass-6
product: node-sass
registry_source: https://www.npmjs.com/package/node-sass/v/6.0.1
COMPATIBLE_WITH:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-12]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-14]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-15]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-16]]"
NEXT:
  - "[[Release/node-sass-7]]"
RELEASE_OF:
  - "[[Product/node-sass]]"
REQUIRES:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    spec: Node.js 12, 14, 15, 16
    target: "[[Product/nodejs]]"
---

node-sass 6, latest patch 6.0.1.
