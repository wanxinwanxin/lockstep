---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - djangorestframework==3.15.1
  - gunicorn==27.0.1
  - psycopg2-binary==2.9.13
lockstep: false
major:
  - gunicorn-27.0
n: 1
name: dashboard-2022-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Gunicorn 20.1 → 27.0, psycopg2-binary 2.9.5 → 2.9.13, Django REST framework 3.13 → 3.15.1
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 8: Gunicorn 20.1.0 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Must happen before step 8: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel). Must happen before step 2: Django REST framework 3.13.1 does not declare Django 4.1 (declares Django 2.2, 3.0, 3.1, 3.2, 4.0; evidence: classifier). Why not Django REST framework 3.15.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier). Major version: Gunicorn 20.1 → Gunicorn 27.0 crosses major versions 21, 22, 23, 24, 25, 26, 27, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Django REST framework 3.13 does not declare Django 4.1
    source: https://pypi.org/project/djangorestframework/3.13.1/
    target: "[[Release/django-4.1]]"
  - reason: Django REST framework 3.15.2 does not support Django 4.0
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/djangorestframework-3.15.2]]"
  - reason: Gunicorn 20.1 does not declare Python 3.12
    source: https://pypi.org/project/gunicorn/20.1.0/
    target: "[[Release/python-3.12]]"
  - reason: psycopg2-binary 2.9.5 does not support Python 3.12
    source: https://pypi.org/project/psycopg2-binary/2.9.5/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/djangorestframework-3.13]]"
  - "[[Release/gunicorn-20.1]]"
  - "[[Release/psycopg2-binary-2.9.5]]"
MOVES:
  - from: djangorestframework-3.13
    lockstep: false
    target: "[[Release/djangorestframework-3.15.1]]"
  - from: gunicorn-20.1
    lockstep: false
    target: "[[Release/gunicorn-27.0]]"
  - from: psycopg2-binary-2.9.5
    lockstep: false
    target: "[[Release/psycopg2-binary-2.9.13]]"
THEN:
  - "[[Step/dashboard-2022-plan-2]]"
---

Pin:
- djangorestframework==3.15.1
- gunicorn==27.0.1
- psycopg2-binary==2.9.13

Why now:
- Must happen before step 8: Gunicorn 20.1.0 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Must happen before step 8: psycopg2-binary 2.9.5 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel).
- Must happen before step 2: Django REST framework 3.13.1 does not declare Django 4.1 (declares Django 2.2, 3.0, 3.1, 3.2, 4.0; evidence: classifier).
- Why not Django REST framework 3.15.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier).
- Major version: Gunicorn 20.1 → Gunicorn 27.0 crosses major versions 21, 22, 23, 24, 25, 26, 27, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 27.0.1 supports Python 3.10 (classifier).
- psycopg2-binary 2.9.13 supports Python 3.10 (wheel).
- Django REST framework 3.15.1 supports Django 4.0 (classifier).
- Django REST framework 3.15.1 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
