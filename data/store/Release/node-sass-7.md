---
type: Release
cycle: "7"
deprecated: Node Sass is no longer supported. Please use `sass` or `sass-embedded` instead.
latest: 7.0.3
lts: false
name: node-sass-7
product: node-sass
registry_source: https://www.npmjs.com/package/node-sass/v/7.0.3
COMPATIBLE_WITH:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-12]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-14]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-16]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-17]]"
NEXT:
  - "[[Release/node-sass-8]]"
RELEASE_OF:
  - "[[Product/node-sass]]"
REQUIRES:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    spec: Node.js 12, 14, 16, 17
    target: "[[Product/nodejs]]"
---

node-sass 7, latest patch 7.0.3.
