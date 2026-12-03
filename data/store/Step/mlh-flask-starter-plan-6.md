---
type: Step
action: lockstep
breaking: []
bumps: []
edits:
  - flask==1.1.4
  - werkzeug==1.0.1
lockstep: true
major:
  - werkzeug-1.0
n: 6
name: mlh-flask-starter-plan-6
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Flask 1.0 → 1.1 — in lockstep with Werkzeug 0.16 → 1.0"
track: server
unchecked_pins:
  - flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Must happen before step 7: Flask 1.0.4 does not declare click 8.0 (declares click 6.7–7.1 (>=5.1); evidence: requires_dist). Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy. Major version: Werkzeug 0.16 → Werkzeug 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Flask 1.0 does not declare click 8.0
    source: https://pypi.org/project/flask/1.0.4/
    target: "[[Release/click-8.0]]"
  - reason: |-
      Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
    source: https://pypi.org/project/flask/1.1.4/
    target: "[[Release/werkzeug-0.16]]"
FROM:
  - "[[Release/flask-1.0]]"
  - "[[Release/werkzeug-0.16]]"
MOVES:
  - from: flask-1.0
    lockstep: false
    target: "[[Release/flask-1.1]]"
  - from: werkzeug-0.16
    lockstep: true
    target: "[[Release/werkzeug-1.0]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-7]]"
---

Pin:
- flask==1.1.4
- werkzeug==1.0.1

Why now:
- Must happen before step 7: Flask 1.0.4 does not declare click 8.0 (declares click 6.7–7.1 (>=5.1); evidence: requires_dist).
- Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
- Major version: Werkzeug 0.16 → Werkzeug 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Flask 1.1.4 supports click 7.1 (requires_dist).
- Flask 1.1.4 supports itsdangerous 1.1 (requires_dist).
- Flask 1.1.4 supports Jinja2 2.11 (requires_dist).
- Flask 1.1.4 supports Python 3.7 (classifier).
- Flask 1.1.4 supports Werkzeug 1.0 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Flask 1.1 (requires_dist).
- Werkzeug 1.0.1 supports Python 3.7 (classifier).

Not checked (pins outside the graph):
- flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
