---
type: Step
action: os-upgrade
breaking:
  - |-
    python-3.12: Python 3.12 removed distutils, imp, asynchat and asyncore (https://docs.python.org/3/whatsnew/3.12.html)
  - |-
    react-scripts-5: Create React App 5 moved to webpack 5, Jest 27 and ESLint 8, so custom configuration and Node.js polyfills change (https://github.com/facebook/create-react-app/blob/main/CHANGELOG.md#500-2021-12-14)
bumps: []
edits:
  - react-scripts@5.0.1
lockstep: true
major: []
n: 9
name: dashboard-2022-plan-9
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade the OS: Ubuntu 22.04 → 24.04, Node.js 12 → 18, PostgreSQL 14 → 16, Python 3.10 → 3.12 — in lockstep with Create React App (react-scripts) 4 → 5
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01. Node.js 12 is past end of life (2022-04-30). PostgreSQL 14 reaches end of life on 2027-06-01, before your goal date 2027-12-01. Python 3.10 reaches end of life on 2027-06-01, before your goal date 2027-12-01. Lockstep: Create React App (react-scripts) 4.0.3 does not support Node.js 18 (declares Node.js 10–16; issue-tracker); Create React App (react-scripts) 5.0.1 does not support Node.js 12 (declares Node.js >=14.0.0 (engines); engines) — so both change in one deploy. Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step. Breaking release: Create React App 5 moved to webpack 5, Jest 27 and ESLint 8, so custom configuration and Node.js polyfills change. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: end of life 2022-04-30
    source: https://endoflife.date/nodejs
    target: "[[Release/nodejs-12]]"
  - reason: end of life 2027-06-01
    source: https://endoflife.date/postgresql
    target: "[[Release/postgresql-14]]"
  - reason: end of life 2027-06-01
    source: https://endoflife.date/python
    target: "[[Release/python-3.10]]"
  - reason: "breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore"
    source: https://docs.python.org/3/whatsnew/3.12.html
    target: "[[Release/python-3.12]]"
  - reason: |-
      Lockstep: Create React App (react-scripts) 4.0.3 does not support Node.js 18 (declares Node.js 10–16; issue-tracker); Create React App (react-scripts) 5.0.1 does not support Node.js 12 (declares Node.js >=14.0.0 (engines); engines) — so both change in one deploy.
    source: https://github.com/facebook/create-react-app/issues/11562
    target: "[[Release/react-scripts-4]]"
  - reason: |-
      breaking release: Create React App 5 moved to webpack 5, Jest 27 and ESLint 8, so custom configuration and Node.js polyfills change
    source: https://github.com/facebook/create-react-app/blob/main/CHANGELOG.md#500-2021-12-14
    target: "[[Release/react-scripts-5]]"
  - reason: end of life 2027-06-01
    source: https://endoflife.date/ubuntu
    target: "[[Release/ubuntu-22.04]]"
FROM:
  - "[[Release/nodejs-12]]"
  - "[[Release/postgresql-14]]"
  - "[[Release/python-3.10]]"
  - "[[Release/react-scripts-4]]"
  - "[[Release/ubuntu-22.04]]"
MOVES:
  - from: nodejs-12
    lockstep: false
    target: "[[Release/nodejs-18]]"
  - from: postgresql-14
    lockstep: false
    target: "[[Release/postgresql-16]]"
  - from: python-3.10
    lockstep: false
    target: "[[Release/python-3.12]]"
  - from: react-scripts-4
    lockstep: true
    target: "[[Release/react-scripts-5]]"
  - from: ubuntu-22.04
    lockstep: false
    target: "[[Release/ubuntu-24.04]]"
---

Pin:
- react-scripts@5.0.1

Why now:
- Ubuntu 22.04 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
- Node.js 12 is past end of life (2022-04-30).
- PostgreSQL 14 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
- Python 3.10 reaches end of life on 2027-06-01, before your goal date 2027-12-01.
- Lockstep: Create React App (react-scripts) 4.0.3 does not support Node.js 18 (declares Node.js 10–16; issue-tracker); Create React App (react-scripts) 5.0.1 does not support Node.js 12 (declares Node.js >=14.0.0 (engines); engines) — so both change in one deploy.
- Breaking release: Python 3.12 removed distutils, imp, asynchat and asyncore. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Create React App 5 moved to webpack 5, Jest 27 and ESLint 8, so custom configuration and Node.js polyfills change. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Ubuntu 24.04 ships Node.js 18 (nodejs 18.19.1+dfsg-6ubuntu5).
- Ubuntu 24.04 ships PostgreSQL 16 (postgresql-16 16.2-1ubuntu4).
- Ubuntu 24.04 ships Python 3.12 (python3-defaults 3.12.3-0ubuntu1).
- Create React App (react-scripts) 5.0.1 supports Node.js 18 (engines).
- Django 5.2.19 supports PostgreSQL 16 (django-docs).
- Django 5.2.19 supports Python 3.12 (classifier).
- Django REST framework 3.16.1 supports Python 3.12 (classifier).
- Gunicorn 27.0.1 supports Python 3.12 (classifier).
- psycopg2-binary 2.9.13 supports Python 3.12 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
