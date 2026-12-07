---
type: Stack
description: |-
  Illustrative: an internal dashboard set up in 2022 on an Ubuntu 22.04 VM. A Django REST API, and a React frontend (Create React App) built on the same server; Python, Node.js and PostgreSQL all come from Ubuntu's own packages. Shows a real lockstep step: the Ubuntu 24.04 upgrade moves Node.js from 12 to 18 in one deploy, and no react-scripts release runs on both.
dev: []
lock_only: []
name: dashboard-2022
npm_locked: []
pins: []
settings: []
source: ""
unknown: []
USES:
  - provided_by: self
    target: "[[Release/django-4.0]]"
  - provided_by: self
    target: "[[Release/djangorestframework-3.13]]"
  - provided_by: self
    target: "[[Release/gunicorn-20.1]]"
  - provided_by: os
    target: "[[Release/nodejs-12]]"
  - provided_by: os
    target: "[[Release/postgresql-14]]"
  - provided_by: self
    target: "[[Release/psycopg2-binary-2.9.5]]"
  - provided_by: os
    target: "[[Release/python-3.10]]"
  - provided_by: self
    target: "[[Release/react-scripts-4]]"
  - provided_by: os
    target: "[[Release/ubuntu-22.04]]"
---
