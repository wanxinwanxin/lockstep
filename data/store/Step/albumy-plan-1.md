---
type: Step
action: lockstep
breaking: []
bumps:
  - |-
    Flask-SQLAlchemy 2.4: 2.4.1 → 2.4.4, the line's newest patch: the graph judges Flask-SQLAlchemy 2.4 by it, and that is what runs with this step; 2.4.1 may not
edits:
  - flask-login==0.6.3
  - flask-sqlalchemy==2.4.4
  - flask-wtf==0.15.1
  - sqlalchemy==1.3.24
lockstep: true
major: []
n: 1
name: albumy-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask-Login 0.5 → 0.6 — in lockstep with SQLAlchemy 1.3.15 → 1.3.24, Flask-WTF 0.14.3 → 0.15
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 2: Flask-Login 0.5.0 does not support Flask 2.2 (declares Flask 0.10–1.1 (any); evidence: requires_dist). Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy. Lockstep: Flask-WTF 0.14.3 cannot run next to the new releases — so both change in one deploy.
BECAUSE:
  - reason: Flask-Login 0.5 does not support Flask 2.2
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-2.2]]"
  - reason: |-
      Lockstep: Flask-WTF 0.14.3 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/flask-wtf-0.14.3]]"
  - reason: |-
      Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/sqlalchemy-1.3.15]]"
FROM:
  - "[[Release/flask-login-0.5]]"
  - "[[Release/flask-wtf-0.14.3]]"
  - "[[Release/sqlalchemy-1.3.15]]"
MOVES:
  - from: flask-login-0.5
    lockstep: false
    target: "[[Release/flask-login-0.6]]"
  - from: flask-wtf-0.14.3
    lockstep: true
    target: "[[Release/flask-wtf-0.15]]"
  - from: sqlalchemy-1.3.15
    lockstep: true
    target: "[[Release/sqlalchemy-1.3.24]]"
THEN:
  - "[[Step/albumy-plan-2]]"
---

Pin:
- flask-login==0.6.3
- flask-sqlalchemy==2.4.4
- flask-wtf==0.15.1
- sqlalchemy==1.3.24

Why now:
- Must happen before step 2: Flask-Login 0.5.0 does not support Flask 2.2 (declares Flask 0.10–1.1 (any); evidence: requires_dist).
- Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy.
- Lockstep: Flask-WTF 0.14.3 cannot run next to the new releases — so both change in one deploy.

Declared compatible:
- Flask-Login 0.6.3 supports Flask 1.1 (requires_dist).
- Flask-Login 0.6.3 supports Python 3.8 (requires_python).
- Flask-Login 0.6.3 supports Werkzeug 1.0 (requires_dist).
- SQLAlchemy 1.3.24 supports Python 3.8 (wheel).
- Flask-SQLAlchemy 2.4.4 supports SQLAlchemy 1.3.24 (requires_dist).
- Flask-WTF 0.15.1 supports Flask 1.1 (requires_dist).
- Flask-WTF 0.15.1 supports itsdangerous 1.1 (requires_dist).
- Flask-WTF 0.15.1 supports Python 3.8 (classifier).

Raises pins outside the graph:
- Flask-SQLAlchemy 2.4: 2.4.1 → 2.4.4, the line's newest patch: the graph judges Flask-SQLAlchemy 2.4 by it, and that is what runs with this step; 2.4.1 may not

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
