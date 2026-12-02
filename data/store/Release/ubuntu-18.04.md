---
type: Release
codename: Bionic Beaver
cycle: "18.04"
eol:
  __type: date
  value: 2023-05-31
eol_source: https://endoflife.date/ubuntu
latest: 18.04.6
lts: true
name: ubuntu-18.04
product: ubuntu
released:
  __type: date
  value: 2018-04-26
NEXT:
  - "[[Release/ubuntu-20.04]]"
RELEASE_OF:
  - "[[Product/ubuntu]]"
SHIPS:
  - component: main
    package: mysql-5.7 5.7.21-1ubuntu1
    source: https://launchpad.net/ubuntu/+source/mysql-5.7
    target: "[[Release/mysql-5.7]]"
  - component: universe
    package: nodejs 8.10.0~dfsg-2
    source: https://launchpad.net/ubuntu/+source/nodejs
    target: "[[Release/nodejs-8]]"
  - component: main
    package: postgresql-10 10.3-1
    source: https://launchpad.net/ubuntu/+source/postgresql-10
    target: "[[Release/postgresql-10]]"
  - component: main
    package: python3-defaults 3.6.5-3
    source: https://launchpad.net/ubuntu/+source/python3-defaults
    target: "[[Release/python-3.6]]"
---

Ubuntu 18.04 (LTS), latest patch 18.04.6, released 2018-04-26, end of life 2023-05-31.
