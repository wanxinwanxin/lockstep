---
type: Step
action: lockstep
breaking:
  - |-
    flask-2.0: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name) (https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0)
  - |-
    werkzeug-2.1: Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses (https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0)
  - |-
    flask-sqlalchemy-3.0: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key (https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0)
  - |-
    markupsafe-2.1: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports (https://markupsafe.palletsprojects.com/en/stable/changes/#version-2-1-0)
bumps: []
edits:
  - click==8.0.4
  - flask-sqlalchemy==3.0.5
  - flask==2.2.5
  - itsdangerous==2.0.1
  - jinja2==3.0.3
  - markupsafe==2.1.5
  - werkzeug==2.2.3
lockstep: true
major:
  - click-8.0
  - itsdangerous-2.0
  - jinja2-3.0
n: 7
name: mlh-flask-starter-plan-7
outside_test:
  - |-
    mako 1.0.7 declares no requirement on MarkupSafe in its PyPI metadata (an old source release), though it needs it, and came out in 2017-07, before MarkupSafe 2.1, a breaking release: that says nothing about 2.1
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask 1.1 → 2.2 — in lockstep with click 7.1 → 8.0, itsdangerous 1.1 → 2.0, Jinja2 2.11 → 3.0, Werkzeug 1.0 → 2.2, Flask-SQLAlchemy 2.5 → 3.0, MarkupSafe 1.1 → 2.1
track: server
unchecked_pins:
  - flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Lockstep: Flask 2.2.5 does not support click 7.1 (declares click 8.0–8.5 (>=8.0); requires_dist) — so both change in one deploy. Lockstep: Flask 2.2.5 does not support itsdangerous 1.1 (declares itsdangerous 2.0–2.2 (>=2.0); requires_dist) — so both change in one deploy. Lockstep: Flask 2.2.5 does not support Jinja2 2.11 (declares Jinja2 3.0–3.1 (>=3.0); requires_dist) — so both change in one deploy. Lockstep: Flask 2.2.5 does not support Werkzeug 1.0 (declares Werkzeug 2.2–2.3 (>=2.2.2); requires_dist) — so both change in one deploy. Lockstep: Flask-SQLAlchemy 2.5.1 does not support Flask 2.2 (declares Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-SQLAlchemy 3.0.0 is the first release for Flask 3.0); wheel); Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy. Lockstep: MarkupSafe 1.1 cannot run next to the new releases — so both change in one deploy. Breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name). The packages declare it compatible, but your code may have to change; test this step. Breaking release: Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses. The packages declare it compatible, but your code may have to change; test this step. Breaking release: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key. The packages declare it compatible, but your code may have to change; test this step. Breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports. The packages declare it compatible, but your code may have to change; test this step. Major version: click 7.1 → click 8.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: itsdangerous 1.1 → itsdangerous 2.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: Jinja2 2.11 → Jinja2 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: |-
      Lockstep: Flask 2.2.5 does not support click 7.1 (declares click 8.0–8.5 (>=8.0); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/click-7.1]]"
  - reason: |-
      breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name)
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    target: "[[Release/flask-2.0]]"
  - reason: |-
      Lockstep: Flask-SQLAlchemy 2.5.1 does not support Flask 2.2 (declares Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-SQLAlchemy 3.0.0 is the first release for Flask 3.0); wheel); Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy.
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0
    target: "[[Release/flask-sqlalchemy-2.5]]"
  - reason: |-
      breaking release: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-3-0-0
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: |-
      Lockstep: Flask 2.2.5 does not support itsdangerous 1.1 (declares itsdangerous 2.0–2.2 (>=2.0); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/itsdangerous-1.1]]"
  - reason: |-
      Lockstep: Flask 2.2.5 does not support Jinja2 2.11 (declares Jinja2 3.0–3.1 (>=3.0); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask/2.2.5/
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
      Lockstep: Flask 2.2.5 does not support Werkzeug 1.0 (declares Werkzeug 2.2–2.3 (>=2.2.2); requires_dist) — so both change in one deploy.
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/werkzeug-1.0]]"
  - reason: |-
      breaking release: Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-2.1]]"
FROM:
  - "[[Release/click-7.1]]"
  - "[[Release/flask-1.1]]"
  - "[[Release/flask-sqlalchemy-2.5]]"
  - "[[Release/itsdangerous-1.1]]"
  - "[[Release/jinja2-2.11]]"
  - "[[Release/markupsafe-1.1]]"
  - "[[Release/werkzeug-1.0]]"
MOVES:
  - from: click-7.1
    lockstep: true
    target: "[[Release/click-8.0]]"
  - from: flask-1.1
    lockstep: false
    target: "[[Release/flask-2.2]]"
  - from: flask-sqlalchemy-2.5
    lockstep: true
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - from: itsdangerous-1.1
    lockstep: true
    target: "[[Release/itsdangerous-2.0]]"
  - from: jinja2-2.11
    lockstep: true
    target: "[[Release/jinja2-3.0]]"
  - from: markupsafe-1.1
    lockstep: true
    target: "[[Release/markupsafe-2.1]]"
  - from: werkzeug-1.0
    lockstep: true
    target: "[[Release/werkzeug-2.2]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-8]]"
---

Pin:
- click==8.0.4
- flask-sqlalchemy==3.0.5
- flask==2.2.5
- itsdangerous==2.0.1
- jinja2==3.0.3
- markupsafe==2.1.5
- werkzeug==2.2.3

Why now:
- Lockstep: Flask 2.2.5 does not support click 7.1 (declares click 8.0–8.5 (>=8.0); requires_dist) — so both change in one deploy.
- Lockstep: Flask 2.2.5 does not support itsdangerous 1.1 (declares itsdangerous 2.0–2.2 (>=2.0); requires_dist) — so both change in one deploy.
- Lockstep: Flask 2.2.5 does not support Jinja2 2.11 (declares Jinja2 3.0–3.1 (>=3.0); requires_dist) — so both change in one deploy.
- Lockstep: Flask 2.2.5 does not support Werkzeug 1.0 (declares Werkzeug 2.2–2.3 (>=2.2.2); requires_dist) — so both change in one deploy.
- Lockstep: Flask-SQLAlchemy 2.5.1 does not support Flask 2.2 (declares Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-SQLAlchemy 3.0.0 is the first release for Flask 3.0); wheel); Flask-SQLAlchemy 3.0.5 does not support Flask 1.1 (declares Flask 2.2–2.3 (>=2.2.5); requires_dist) — so both change in one deploy.
- Lockstep: MarkupSafe 1.1 cannot run next to the new releases — so both change in one deploy.
- Breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name). The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: Flask-SQLAlchemy 3.0 removed the code deprecated in 2.x, needs an active app context to use the session or engine, no longer defaults SQLALCHEMY_DATABASE_URI to an in-memory SQLite database, and renames bind to bind_key. The packages declare it compatible, but your code may have to change; test this step.
- Breaking release: MarkupSafe 2.1 removed soft_unicode (use soft_str), which Jinja2 before 3.0 imports. The packages declare it compatible, but your code may have to change; test this step.
- Major version: click 7.1 → click 8.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: itsdangerous 1.1 → itsdangerous 2.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Jinja2 2.11 → Jinja2 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Flask 2.2.5 supports click 8.0 (requires_dist).
- Flask 2.2.5 supports itsdangerous 2.0 (requires_dist).
- Flask 2.2.5 supports Jinja2 3.0 (requires_dist).
- Flask 2.2.5 supports Python 3.7 (requires_python).
- Flask 2.2.5 supports Werkzeug 2.2 (requires_dist).
- Flask-SQLAlchemy 3.0.5 supports Flask 2.2 (requires_dist).
- click 8.0.4 supports Python 3.7 (requires_python).
- itsdangerous 2.0.1 supports Python 3.7 (requires_python).
- Jinja2 3.0.3 supports MarkupSafe 2.1 (requires_dist).
- Jinja2 3.0.3 supports Python 3.7 (requires_python).
- Werkzeug 2.2.3 supports MarkupSafe 2.1 (requires_dist).
- Werkzeug 2.2.3 supports Python 3.7 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports Python 3.7 (requires_python).
- Flask-SQLAlchemy 3.0.5 supports SQLAlchemy 1.4 (requires_dist).
- MarkupSafe 2.1.5 supports Python 3.7 (wheel).

Test (pins outside the graph, or set aside):
- mako 1.0.7 declares no requirement on MarkupSafe in its PyPI metadata (an old source release), though it needs it, and came out in 2017-07, before MarkupSafe 2.1, a breaking release: that says nothing about 2.1

Not checked (pins outside the graph):
- flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
