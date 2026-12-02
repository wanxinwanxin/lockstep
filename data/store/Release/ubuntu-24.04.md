---
type: Release
codename: Noble Numbat
cycle: "24.04"
eol:
  __type: date
  value: 2029-05-31
eol_source: https://endoflife.date/ubuntu
latest: 24.04.5
lts: true
name: ubuntu-24.04
product: ubuntu
released:
  __type: date
  value: 2024-04-25
NEXT:
  - "[[Release/ubuntu-26.04]]"
RELEASE_OF:
  - "[[Product/ubuntu]]"
SHIPS:
  - component: universe
    package: mariadb 1:10.11.7-2ubuntu2
    source: https://launchpad.net/ubuntu/+source/mariadb
    target: "[[Release/mariadb-10.11]]"
  - component: main
    package: mysql-8.0 8.0.36-2ubuntu3
    source: https://launchpad.net/ubuntu/+source/mysql-8.0
    target: "[[Release/mysql-8.0]]"
  - component: universe
    package: nodejs 18.19.1+dfsg-6ubuntu5
    source: https://launchpad.net/ubuntu/+source/nodejs
    target: "[[Release/nodejs-18]]"
  - component: main
    package: postgresql-16 16.2-1ubuntu4
    source: https://launchpad.net/ubuntu/+source/postgresql-16
    target: "[[Release/postgresql-16]]"
  - component: main
    package: python3-defaults 3.12.3-0ubuntu1
    source: https://launchpad.net/ubuntu/+source/python3-defaults
    target: "[[Release/python-3.12]]"
---

Ubuntu 24.04 (LTS), latest patch 24.04.5, released 2024-04-25, end of life 2029-05-31.
