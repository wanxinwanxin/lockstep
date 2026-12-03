---
type: Step
action: lockstep
breaking:
  - |-
    sqlalchemy-2.0.44: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first (https://docs.sqlalchemy.org/en/20/changelog/migration_20.html)
bumps: []
edits:
  - flask-sqlalchemy==3.1.1
  - sqlalchemy==2.0.44
lockstep: true
major: []
n: 4
name: albumy-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask-SQLAlchemy 3.0 → 3.1 — in lockstep with SQLAlchemy 1.4 → 2.0.44
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Lockstep: Flask-SQLAlchemy 3.1.1 does not support SQLAlchemy 1.4 (declares SQLAlchemy 2.0.44–2.1 (>=2.0.16); requires_dist) — so both change in one deploy. Breaking release: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: |-
      Lockstep: Flask-SQLAlchemy 3.1.1 does not support SQLAlchemy 1.4 (declares SQLAlchemy 2.0.44–2.1 (>=2.0.16); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/sqlalchemy-1.4]]"
  - reason: |-
      breaking release: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first
    source: https://docs.sqlalchemy.org/en/20/changelog/migration_20.html
    target: "[[Release/sqlalchemy-2.0.44]]"
FROM:
  - "[[Release/flask-sqlalchemy-3.0]]"
  - "[[Release/sqlalchemy-1.4]]"
MOVES:
  - from: flask-sqlalchemy-3.0
    lockstep: false
    target: "[[Release/flask-sqlalchemy-3.1]]"
  - from: sqlalchemy-1.4
    lockstep: true
    target: "[[Release/sqlalchemy-2.0.44]]"
THEN:
  - "[[Step/albumy-plan-5]]"
---

Pin:
- flask-sqlalchemy==3.1.1
- sqlalchemy==2.0.44

Why now:
- Lockstep: Flask-SQLAlchemy 3.1.1 does not support SQLAlchemy 1.4 (declares SQLAlchemy 2.0.44–2.1 (>=2.0.16); requires_dist) — so both change in one deploy.
- Breaking release: SQLAlchemy 2.0 removed the 1.x usage styles (implicit execution, string queries without text()); 1.4 warns about them first. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Flask-SQLAlchemy 3.1.1 supports Flask 2.2 (requires_dist).
- Flask-SQLAlchemy 3.1.1 supports Python 3.8 (requires_python).
- Flask-SQLAlchemy 3.1.1 supports SQLAlchemy 2.0.44 (requires_dist).
- SQLAlchemy 2.0.44 supports Python 3.8 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
