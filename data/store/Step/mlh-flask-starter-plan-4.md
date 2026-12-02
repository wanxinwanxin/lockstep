---
type: Step
action: lockstep
breaking:
  - |-
    flask-2.0: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name) (https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0)
  - |-
    markupsafe-2.1: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports (https://markupsafe.palletsprojects.com/en/stable/changes/#version-2-1-0)
bumps: []
edits:
  - click==8.1.8
  - flask-sqlalchemy==3.0.5
  - flask==2.2.5
  - itsdangerous==2.1.2
  - jinja2==3.1.6
  - markupsafe==2.1.5
  - werkzeug==2.2.3
lockstep: true
major:
  - flask-sqlalchemy-3.0
  - click-8.1
  - itsdangerous-2.1
  - jinja2-3.1
  - werkzeug-2.2
n: 4
name: mlh-flask-starter-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask-SQLAlchemy 2.5 → 3.0 — in lockstep with Flask 1.1 → 2.2, click 7.1 → 8.1, itsdangerous 1.1 → 2.1, Jinja2 2.11 → 3.1, Werkzeug 0.16 → 2.2, MarkupSafe 1.1 → 2.1
track: server
unchecked_pins:
  - flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Why not Flask-SQLAlchemy 3.1.1: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.15; evidence: requires_python). Lockstep: Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy. Lockstep: click 7.1 cannot run next to the new releases — so both change in one deploy. Lockstep: itsdangerous 1.1 cannot run next to the new releases — so both change in one deploy. Lockstep: Jinja2 2.11 cannot run next to the new releases — so both change in one deploy. Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy. Lockstep: MarkupSafe 1.1 cannot run next to the new releases — so both change in one deploy. Breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name). The packages declare it compatible, but your code may have to change; test this step. Breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports. The packages declare it compatible, but your code may have to change; test this step. Major version: Flask-SQLAlchemy 2.5 → Flask-SQLAlchemy 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: click 7.1 → click 8.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: itsdangerous 1.1 → itsdangerous 2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: Jinja2 2.11 → Jinja2 3.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: Werkzeug 0.16 → Werkzeug 2.2 crosses major versions 1, 2, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: |-
      Lockstep: click 7.1 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/click-7.1]]"
  - reason: |-
      Lockstep: Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-1.1]]"
  - reason: |-
      breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name)
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    target: "[[Release/flask-2.0]]"
  - reason: Flask-SQLAlchemy 3.1 does not support Python 3.7
    source: https://pypi.org/project/flask-sqlalchemy/3.1.1/
    target: "[[Release/flask-sqlalchemy-3.1]]"
  - reason: |-
      Lockstep: itsdangerous 1.1 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/itsdangerous-1.1]]"
  - reason: |-
      Lockstep: Jinja2 2.11 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/jinja2-2.11]]"
  - reason: |-
      Lockstep: MarkupSafe 1.1 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/markupsafe-1.1]]"
  - reason: |-
      breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports
    source: https://markupsafe.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/markupsafe-2.1]]"
  - reason: |-
      Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
    source: ""
    target: "[[Release/werkzeug-0.16]]"
FROM:
  - "[[Release/click-7.1]]"
  - "[[Release/flask-1.1]]"
  - "[[Release/flask-sqlalchemy-2.5]]"
  - "[[Release/itsdangerous-1.1]]"
  - "[[Release/jinja2-2.11]]"
  - "[[Release/markupsafe-1.1]]"
  - "[[Release/werkzeug-0.16]]"
MOVES:
  - from: click-7.1
    lockstep: true
    target: "[[Release/click-8.1]]"
  - from: flask-1.1
    lockstep: true
    target: "[[Release/flask-2.2]]"
  - from: flask-sqlalchemy-2.5
    lockstep: false
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - from: itsdangerous-1.1
    lockstep: true
    target: "[[Release/itsdangerous-2.1]]"
  - from: jinja2-2.11
    lockstep: true
    target: "[[Release/jinja2-3.1]]"
  - from: markupsafe-1.1
    lockstep: true
    target: "[[Release/markupsafe-2.1]]"
  - from: werkzeug-0.16
    lockstep: true
    target: "[[Release/werkzeug-2.2]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-5]]"
---

Pin:
- click==8.1.8
- flask-sqlalchemy==3.0.5
- flask==2.2.5
- itsdangerous==2.1.2
- jinja2==3.1.6
- markupsafe==2.1.5
- werkzeug==2.2.3

Why now:
- Why not Flask-SQLAlchemy 3.1.1: it does not support Python 3.7, which the stack runs at this step (it declares Python 3.8–3.15; evidence: requires_python).
- Lockstep: Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy.
- Lockstep: click 7.1 cannot run next to the new releases — so both change in one deploy.
- Lockstep: itsdangerous 1.1 cannot run next to the new releases — so both change in one deploy.
- Lockstep: Jinja2 2.11 cannot run next to the new releases — so both change in one deploy.
- Lockstep: Werkzeug 0.16 cannot run next to the new releases — so both change in one deploy.
- Lockstep: MarkupSafe 1.1 cannot run next to the new releases — so both change in one deploy.
- Breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name). The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports. The packages declare it compatible, but your code may have to change; test this step.
- Major version: Flask-SQLAlchemy 2.5 → Flask-SQLAlchemy 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: click 7.1 → click 8.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: itsdangerous 1.1 → itsdangerous 2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Jinja2 2.11 → Jinja2 3.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Werkzeug 0.16 → Werkzeug 2.2 crosses major versions 1, 2, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Flask-SQLAlchemy 3.0.5 supports Flask 2.2 (requires_dist).
- Flask-SQLAlchemy 3.0.5 supports Python 3.7 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports SQLAlchemy 1.4 (requires_dist).
- Flask 2.2.5 supports click 8.1 (requires_dist).
- Flask 2.2.5 supports itsdangerous 2.1 (requires_dist).
- Flask 2.2.5 supports Jinja2 3.1 (requires_dist).
- Flask 2.2.5 supports Python 3.7 (requires_python).
- Flask 2.2.5 supports Werkzeug 2.2 (requires_dist).
- click 8.1.8 supports Python 3.7 (requires_python).
- itsdangerous 2.1.2 supports Python 3.7 (requires_python).
- Jinja2 3.1.6 supports MarkupSafe 2.1 (requires_dist).
- Jinja2 3.1.6 supports Python 3.7 (requires_python).
- Werkzeug 2.2.3 supports MarkupSafe 2.1 (requires_dist).
- Werkzeug 2.2.3 supports Python 3.7 (requires_python).
- MarkupSafe 2.1.5 supports Python 3.7 (wheel).

Not checked (pins outside the graph):
- flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
