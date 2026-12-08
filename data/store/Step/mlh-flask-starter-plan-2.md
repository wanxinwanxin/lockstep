---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - gunicorn==21.2.0
  - jinja2==2.11.3
  - psycopg2==2.9.8
  - pycparser==2.21
  - python-dotenv==0.20.0
lockstep: false
major:
  - gunicorn-21.2
n: 2
name: mlh-flask-starter-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Gunicorn 19.9 → 21.2, Jinja2 2.10.1 → 2.11, psycopg2 (source build) 2.7.3.2 → 2.9.8, pycparser 2.19 → 2.21, python-dotenv 0.10.1 → 0.20
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 5: Gunicorn 19.9.0 does not declare Python 3.7 (declares Python 3.6; evidence: classifier). Why not Gunicorn 22.0.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Must happen before step 5: Jinja2 2.10.1 does not declare Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Jinja2 2.10.2 is the first release for Python 3.10); evidence: changelog). Why not Jinja2 3.0.3: Flask 1.0.4, which the stack runs at this step, does not support it (it declares Jinja2 2.10.1–2.11 (Jinja2 3.1 removed Markup and escape, which Flask before 2.0 imports from it; Flask 2.0.0 is the first release for Jinja2 3.1); evidence: changelog). Must happen before step 5: psycopg2 (source build) 2.7.4 does not support Python 3.7 (declares Python 3.6; evidence: wheel). Why not psycopg2 (source build) 2.9.9: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Must happen before step 5: pycparser 2.19 does not declare Python 3.7 (declares Python 3.6; evidence: classifier). Why not pycparser 2.22: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier). Must happen before step 5: python-dotenv 0.10.2 does not declare Python 3.7 (declares Python 3.6; evidence: classifier). Why not python-dotenv 0.21.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier). Major version: Gunicorn 19.9 → Gunicorn 21.2 crosses major versions 20, 21, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Gunicorn 22.0 does not support Python 3.6
    source: https://pypi.org/project/gunicorn/22.0.0/
    target: "[[Release/gunicorn-22.0]]"
  - reason: Flask 1.0 does not support Jinja2 3.0
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    target: "[[Release/jinja2-3.0]]"
  - reason: psycopg2 (source build) 2.9.9 does not support Python 3.6
    source: https://pypi.org/project/psycopg2/2.9.9/
    target: "[[Release/psycopg2-2.9.9]]"
  - reason: pycparser 2.22 does not support Python 3.6
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/pycparser-2.22]]"
  - reason: Gunicorn 19.9 does not declare Python 3.7
    source: https://pypi.org/project/gunicorn/19.9.0/
    target: "[[Release/python-3.7]]"
  - reason: Jinja2 2.10.1 does not declare Python 3.7
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-2-10-2
    target: "[[Release/python-3.7]]"
  - reason: psycopg2 (source build) 2.7.4 does not support Python 3.7
    source: https://pypi.org/project/psycopg2/2.7.4/
    target: "[[Release/python-3.7]]"
  - reason: pycparser 2.19 does not declare Python 3.7
    source: https://pypi.org/project/pycparser/2.19/
    target: "[[Release/python-3.7]]"
  - reason: python-dotenv 0.10.2 does not declare Python 3.7
    source: https://pypi.org/project/python-dotenv/0.10.2/
    target: "[[Release/python-3.7]]"
  - reason: python-dotenv 0.21 does not support Python 3.6
    source: https://pypi.org/project/python-dotenv/0.21.1/
    target: "[[Release/python-dotenv-0.21]]"
FROM:
  - "[[Release/gunicorn-19.9]]"
  - "[[Release/jinja2-2.10.1]]"
  - "[[Release/psycopg2-2.7.4]]"
  - "[[Release/pycparser-2.19]]"
  - "[[Release/python-dotenv-0.10.2]]"
MOVES:
  - from: gunicorn-19.9
    lockstep: false
    target: "[[Release/gunicorn-21.2]]"
  - from: jinja2-2.10.1
    lockstep: false
    target: "[[Release/jinja2-2.11]]"
  - from: psycopg2-2.7.4
    lockstep: false
    target: "[[Release/psycopg2-2.9.8]]"
  - from: pycparser-2.19
    lockstep: false
    target: "[[Release/pycparser-2.21]]"
  - from: python-dotenv-0.10.2
    lockstep: false
    target: "[[Release/python-dotenv-0.20]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-3]]"
---

Pin:
- gunicorn==21.2.0
- jinja2==2.11.3
- psycopg2==2.9.8
- pycparser==2.21
- python-dotenv==0.20.0

Why now:
- Must happen before step 5: Gunicorn 19.9.0 does not declare Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not Gunicorn 22.0.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Must happen before step 5: Jinja2 2.10.1 does not declare Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Jinja2 2.10.2 is the first release for Python 3.10); evidence: changelog).
- Why not Jinja2 3.0.3: Flask 1.0.4, which the stack runs at this step, does not support it (it declares Jinja2 2.10.1–2.11 (Jinja2 3.1 removed Markup and escape, which Flask before 2.0 imports from it; Flask 2.0.0 is the first release for Jinja2 3.1); evidence: changelog).
- Must happen before step 5: psycopg2 (source build) 2.7.4 does not support Python 3.7 (declares Python 3.6; evidence: wheel).
- Why not psycopg2 (source build) 2.9.9: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Must happen before step 5: pycparser 2.19 does not declare Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not pycparser 2.22: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier).
- Must happen before step 5: python-dotenv 0.10.2 does not declare Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not python-dotenv 0.21.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier).
- Major version: Gunicorn 19.9 → Gunicorn 21.2 crosses major versions 20, 21, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Gunicorn 21.2.0 supports Python 3.6 (classifier).
- Jinja2 2.11.3 supports MarkupSafe 1.1 (requires_dist).
- Jinja2 2.11.3 supports Python 3.6 (classifier).
- Flask 1.0.4 supports Jinja2 2.11 (requires_dist).
- psycopg2 (source build) 2.9.8 supports Python 3.6 (classifier).
- pycparser 2.21 supports Python 3.6 (classifier).
- cffi 1.15.1 supports pycparser 2.21 (requires_dist).
- python-dotenv 0.20.0 supports Python 3.6 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
