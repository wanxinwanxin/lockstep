---
type: Step
action: upgrade
breaking:
  - |-
    sqlalchemy-1.4: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5 (https://docs.sqlalchemy.org/en/14/changelog/migration_14.html)
bumps: []
edits:
  - sqlalchemy==1.4.54
lockstep: false
major: []
n: 3
name: albumy-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: SQLAlchemy 1.3.15 → 1.4"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist). Why not SQLAlchemy 2.0.44: Flask-SQLAlchemy 2.5.1, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.2–1.4 (>=0.8.0); evidence: requires_dist). Breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Flask-SQLAlchemy 3.0 does not support SQLAlchemy 1.3.15
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: |-
      breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5
    source: https://docs.sqlalchemy.org/en/14/changelog/migration_14.html
    target: "[[Release/sqlalchemy-1.4]]"
  - reason: Flask-SQLAlchemy 2.5 does not support SQLAlchemy 2.0.44
    source: https://pypi.org/project/flask-sqlalchemy/2.5.1/
    target: "[[Release/sqlalchemy-2.0.44]]"
FROM:
  - "[[Release/sqlalchemy-1.3.15]]"
MOVES:
  - from: sqlalchemy-1.3.15
    lockstep: false
    target: "[[Release/sqlalchemy-1.4]]"
THEN:
  - "[[Step/albumy-plan-4]]"
---

Pin:
- sqlalchemy==1.4.54

Why now:
- Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist).
- Why not SQLAlchemy 2.0.44: Flask-SQLAlchemy 2.5.1, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.2–1.4 (>=0.8.0); evidence: requires_dist).
- Breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- SQLAlchemy 1.4.54 supports Python 3.8 (wheel).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.4 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
