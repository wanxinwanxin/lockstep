---
type: Release
codename: Focal Fossa
cycle: "20.04"
eol:
  __type: date
  value: 2025-05-31
eol_source: https://endoflife.date/ubuntu
latest: 20.04.6
lts: true
name: ubuntu-20.04
product: ubuntu
released:
  __type: date
  value: 2020-04-23
NEXT:
  - "[[Release/ubuntu-22.04]]"
RELEASE_OF:
  - "[[Product/ubuntu]]"
SHIPS:
  - component: universe
    package: mariadb-10.3 1:10.3.22-1ubuntu1
    source: https://launchpad.net/ubuntu/+source/mariadb-10.3
    target: "[[Release/mariadb-10.3]]"
  - component: main
    package: mysql-8.0 8.0.19-0ubuntu5
    source: https://launchpad.net/ubuntu/+source/mysql-8.0
    target: "[[Release/mysql-8.0]]"
  - component: universe
    package: nodejs 10.19.0~dfsg-3ubuntu1
    source: https://launchpad.net/ubuntu/+source/nodejs
    target: "[[Release/nodejs-10]]"
  - component: main
    package: postgresql-12 12.2-4
    source: https://launchpad.net/ubuntu/+source/postgresql-12
    target: "[[Release/postgresql-12]]"
  - component: main
    package: python3-defaults 3.8.2-0ubuntu2
    source: https://launchpad.net/ubuntu/+source/python3-defaults
    target: "[[Release/python-3.8]]"
---

Ubuntu 20.04 (LTS), latest patch 20.04.6, released 2020-04-23, end of life 2025-05-31.
