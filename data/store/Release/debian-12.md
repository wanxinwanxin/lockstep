---
type: Release
codename: Bookworm
cycle: "12"
eol:
  __type: date
  value: 2028-06-30
eol_source: https://endoflife.date/debian
latest: "12.15"
lts: false
name: debian-12
product: debian
released:
  __type: date
  value: 2023-06-10
NEXT:
  - "[[Release/debian-13]]"
RELEASE_OF:
  - "[[Product/debian]]"
SHIPS:
  - package: mariadb 1:10.11.18-0+deb12u1
    source: https://tracker.debian.org/pkg/mariadb
    target: "[[Release/mariadb-10.11]]"
  - package: nodejs 18.20.4+dfsg-1~deb12u2
    source: https://tracker.debian.org/pkg/nodejs
    target: "[[Release/nodejs-18]]"
  - package: postgresql-15 15.18-0+deb12u1
    source: https://tracker.debian.org/pkg/postgresql-15
    target: "[[Release/postgresql-15]]"
  - package: python3-defaults 3.11.2-1
    source: https://tracker.debian.org/pkg/python3-defaults
    target: "[[Release/python-3.11]]"
---

Debian 12, latest patch 12.15, released 2023-06-10, end of life 2028-06-30.
