---
type: Release
codename: Jammy Jellyfish
cycle: "22.04"
eol:
  __type: date
  value: 2027-06-01
eol_source: https://endoflife.date/ubuntu
latest: 22.04.5
lts: true
name: ubuntu-22.04
product: ubuntu
released:
  __type: date
  value: 2022-04-21
NEXT:
  - "[[Release/ubuntu-24.04]]"
RELEASE_OF:
  - "[[Product/ubuntu]]"
SHIPS:
  - component: universe
    package: mariadb-10.6 1:10.6.7-2ubuntu1
    source: https://launchpad.net/ubuntu/+source/mariadb-10.6
    target: "[[Release/mariadb-10.6]]"
  - component: main
    package: mysql-8.0 8.0.28-0ubuntu4
    source: https://launchpad.net/ubuntu/+source/mysql-8.0
    target: "[[Release/mysql-8.0]]"
  - component: universe
    package: nodejs 12.22.9~dfsg-1ubuntu3
    source: https://launchpad.net/ubuntu/+source/nodejs
    target: "[[Release/nodejs-12]]"
  - component: main
    package: postgresql-14 14.2-1ubuntu1
    source: https://launchpad.net/ubuntu/+source/postgresql-14
    target: "[[Release/postgresql-14]]"
  - component: main
    package: python3-defaults 3.10.4-0ubuntu2
    source: https://launchpad.net/ubuntu/+source/python3-defaults
    target: "[[Release/python-3.10]]"
---

Ubuntu 22.04 (LTS), latest patch 22.04.5, released 2022-04-21, end of life 2027-06-01.
