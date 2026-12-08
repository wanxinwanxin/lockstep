---
type: Step
action: lockstep
breaking:
  - |-
    werkzeug-1.0: Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them (https://werkzeug.palletsprojects.com/en/stable/changes/#version-1-0-0)
  - |-
    sqlalchemy-1.4: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5 (https://docs.sqlalchemy.org/en/14/changelog/migration_14.html)
bumps: []
edits:
  - flask==1.1.4
  - sqlalchemy==1.4.54
  - werkzeug==1.0.1
lockstep: true
major: []
n: 6
name: mlh-flask-starter-plan-6
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask 1.0 → 1.1 — in lockstep with Werkzeug 0.16 → 1.0, SQLAlchemy 1.3.0 → 1.4
track: server
unchecked_pins:
  - flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Must happen before step 7: Flask 1.0.4 does not declare click 8.0 (declares click 6.7–7.1 (>=5.1); evidence: requires_dist). Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy. Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy. Breaking release: Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them. The packages declare it compatible, but your code may have to change; test this step. Breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Flask 1.0 does not declare click 8.0
    source: https://pypi.org/project/flask/1.0.4/
    target: "[[Release/click-8.0]]"
  - reason: |-
      Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/sqlalchemy-1.3.15]]"
  - reason: |-
      breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5
    source: https://docs.sqlalchemy.org/en/14/changelog/migration_14.html
    target: "[[Release/sqlalchemy-1.4]]"
  - reason: |-
      Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
    source: https://pypi.org/project/flask/1.1.4/
    target: "[[Release/werkzeug-0.16]]"
  - reason: |-
      breaking release: Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-1-0-0
    target: "[[Release/werkzeug-1.0]]"
FROM:
  - "[[Release/flask-1.0]]"
  - "[[Release/sqlalchemy-1.3.15]]"
  - "[[Release/werkzeug-0.16]]"
MOVES:
  - from: flask-1.0
    lockstep: false
    target: "[[Release/flask-1.1]]"
  - from: sqlalchemy-1.3.15
    lockstep: true
    target: "[[Release/sqlalchemy-1.4]]"
  - from: werkzeug-0.16
    lockstep: true
    target: "[[Release/werkzeug-1.0]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-7]]"
---

Pin:
- flask==1.1.4
- sqlalchemy==1.4.54
- werkzeug==1.0.1

Why now:
- Must happen before step 7: Flask 1.0.4 does not declare click 8.0 (declares click 6.7–7.1 (>=5.1); evidence: requires_dist).
- Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
- Lockstep: SQLAlchemy 1.3.15 cannot run next to the new releases — so both change in one deploy.
- Breaking release: Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: SQLAlchemy 1.4 rebuilt the ORM's internals on the 2.0-style select() and made URL objects immutable, so libraries that reach into them fail: SQLAlchemy-Utils before 0.37 (cannot import name _ColumnEntity) and Flask-SQLAlchemy before 2.5. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Flask 1.1.4 supports click 7.1 (requires_dist).
- Flask 1.1.4 supports itsdangerous 1.1 (requires_dist).
- Flask 1.1.4 supports Jinja2 2.11 (requires_dist).
- Flask 1.1.4 supports Python 3.7 (classifier).
- Flask 1.1.4 supports Werkzeug 1.0 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Flask 1.1 (requires_dist).
- Werkzeug 1.0.1 supports Python 3.7 (classifier).
- SQLAlchemy 1.4.54 supports Python 3.7 (wheel).
- alembic 1.7.7 supports SQLAlchemy 1.4 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.4 (requires_dist).

Not checked (pins outside the graph):
- flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
