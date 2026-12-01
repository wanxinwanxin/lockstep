---
type: Release
cycle: "9"
deprecated: Node Sass is no longer supported. Please use `sass` or `sass-embedded` instead.
latest: 9.0.0
lts: false
name: node-sass-9
product: node-sass
registry_source: https://www.npmjs.com/package/node-sass/v/9.0.0
COMPATIBLE_WITH:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-16]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-18]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-19]]"
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    target: "[[Release/nodejs-20]]"
RELEASE_OF:
  - "[[Product/node-sass]]"
REQUIRES:
  - evidence: readme-matrix
    source: https://github.com/sass/node-sass#node-version-support-policy
    spec: Node.js 16, 18, 19, 20
    target: "[[Product/nodejs]]"
---

node-sass 9, latest patch 9.0.0.
