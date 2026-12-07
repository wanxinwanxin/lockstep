---
type: Stack
description: Django 3.2 shop on Ubuntu 20.04, set up in 2020 and never upgraded
dev: []
lock_only: []
name: priya-shop
npm_locked: []
pins: []
settings: []
source: examples/priya-shop.yml
unknown: []
USES:
  - provided_by: self
    target: "[[Release/celery-5.0]]"
  - provided_by: self
    target: "[[Release/django-3.2]]"
  - provided_by: self
    target: "[[Release/djangorestframework-3.12]]"
  - provided_by: self
    target: "[[Release/gunicorn-20.0.4]]"
  - provided_by: self
    target: "[[Release/node-sass-4]]"
  - provided_by: self
    target: "[[Release/nodejs-14]]"
  - provided_by: self
    target: "[[Release/pillow-8.4]]"
  - provided_by: os
    target: "[[Release/postgresql-12]]"
  - provided_by: self
    target: "[[Release/psycopg2-binary-2.8.6]]"
  - provided_by: os
    target: "[[Release/python-3.8]]"
  - provided_by: os
    target: "[[Release/ubuntu-20.04]]"
  - provided_by: self
    target: "[[Release/webpack-4]]"
---
