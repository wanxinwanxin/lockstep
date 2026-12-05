---
type: Step
action: upgrade
breaking: []
bumps:
  - |-
    Flask-SQLAlchemy 2.4: 2.4.1 → 2.4.4, the line's newest patch: the graph judges Flask-SQLAlchemy 2.4 by it, and that is what runs with this step; 2.4.1 may not
edits:
  - flask-sqlalchemy==2.4.4
  - sqlalchemy==1.3.24
lockstep: false
major: []
n: 3
name: albumy-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: SQLAlchemy 1.3.15 → 1.3.24"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist). Why not SQLAlchemy 1.4.54: Flask-SQLAlchemy 2.4.4, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel).
BECAUSE:
  - reason: Flask-SQLAlchemy 3.0 does not support SQLAlchemy 1.3.15
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: Flask-SQLAlchemy 2.4 does not support SQLAlchemy 1.4
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-2-5-0
    target: "[[Release/sqlalchemy-1.4]]"
FROM:
  - "[[Release/sqlalchemy-1.3.15]]"
MOVES:
  - from: sqlalchemy-1.3.15
    lockstep: false
    target: "[[Release/sqlalchemy-1.3.24]]"
THEN:
  - "[[Step/albumy-plan-4]]"
---

Pin:
- flask-sqlalchemy==2.4.4
- sqlalchemy==1.3.24

Why now:
- Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist).
- Why not SQLAlchemy 1.4.54: Flask-SQLAlchemy 2.4.4, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel).

Declared compatible:
- SQLAlchemy 1.3.24 supports Python 3.8 (wheel).
- Flask-SQLAlchemy 2.4.4 supports SQLAlchemy 1.3.24 (requires_dist).

Raises pins outside the graph:
- Flask-SQLAlchemy 2.4: 2.4.1 → 2.4.4, the line's newest patch: the graph judges Flask-SQLAlchemy 2.4 by it, and that is what runs with this step; 2.4.1 may not

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
