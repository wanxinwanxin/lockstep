---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - flask-login==0.6.3
  - flask-mail==0.10.0
  - flask-sqlalchemy==2.5.1
  - flask-wtf==1.2.1
  - pillow==9.5.0
lockstep: false
major:
  - flask-wtf-1.2.1
  - pillow-9.5
n: 1
name: albumy-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask-Login 0.5 → 0.6, Flask-Mail 0.9 → 0.10, Flask-SQLAlchemy 2.4 → 2.5, Flask-WTF 0.14.3 → 1.2.1, Pillow 7.1 → 9.5
track: server
unchecked_pins:
  - flask-whooshee 0.7.0 declares no requirement on Flask-SQLAlchemy in its PyPI metadata (an old source release), though it needs it
untested: true
unverified: false
why: |-
  Must happen before step 4: Flask-Login 0.5.0 does not support Flask 2.2 (declares Flask 0.10–1.1 (any); evidence: requires_dist). Must happen before step 6: Flask-Mail 0.9.1 does not declare Python 3.12 (declares nothing about Python; evidence: none). Must happen before step 3: Flask-SQLAlchemy 2.4.4 does not support SQLAlchemy 1.4 (declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel). Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.1, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist). Must happen before step 4: Flask-WTF 0.14.3 does not support Flask 2.2 (declares Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-WTF 1.1.2 is the first release for Flask 3.0); evidence: wheel). Why not Flask-WTF 1.2.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.15; evidence: requires_python). Must happen before step 6: Pillow 7.1.2 does not support Python 3.12 (declares Python 3.6–3.8; evidence: wheel). Why not Pillow 10.0.1: it is a breaking release (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS), and the goal doesn't need it. Major version: Flask-WTF 0.14.3 → Flask-WTF 1.2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: Pillow 7.1 → Pillow 9.5 crosses major versions 8, 9, and the graph has no migration notes for it: read the changelog and test this step. Test this step: Flask-SQLAlchemy 2.5.1 declares Python 3.4, 3.5, 3.6, 3.7 by its classifiers only, not Python 3.8; it sets no requires_python, so pip installs it there. Every release that declares Python 3.8 is past a breaking release (Flask-SQLAlchemy 3.0), so the plan keeps it rather than make that change for a classifier.
BECAUSE:
  - reason: Flask-Login 0.5 does not support Flask 2.2
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-2.2]]"
  - reason: Flask-WTF 0.14.3 does not support Flask 2.2
    source: https://flask-wtf.readthedocs.io/en/stable/changes/#version-1-1-2
    target: "[[Release/flask-2.2]]"
  - reason: Flask-SQLAlchemy 3.0 does not support Flask 1.1
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: Flask-WTF 1.2.2 does not support Python 3.8
    source: https://pypi.org/project/flask-wtf/1.2.2/
    target: "[[Release/flask-wtf-1.2.2]]"
  - reason: |-
      breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS
    source: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html
    target: "[[Release/pillow-10.0]]"
  - reason: Flask-Mail 0.9 does not declare Python 3.12
    source: https://pypi.org/project/flask-mail/0.9.1/
    target: "[[Release/python-3.12]]"
  - reason: Pillow 7.1 does not support Python 3.12
    source: https://pypi.org/project/pillow/7.1.2/
    target: "[[Release/python-3.12]]"
  - reason: Flask-SQLAlchemy 2.5 does not declare Python 3.8; untested
    source: https://pypi.org/project/flask-sqlalchemy/2.5.1/
    target: "[[Release/python-3.8]]"
  - reason: Flask-SQLAlchemy 2.4 does not support SQLAlchemy 1.4
    source: https://flask-sqlalchemy.readthedocs.io/en/stable/changes/#version-2-5-0
    target: "[[Release/sqlalchemy-1.4]]"
FROM:
  - "[[Release/flask-login-0.5]]"
  - "[[Release/flask-mail-0.9]]"
  - "[[Release/flask-sqlalchemy-2.4]]"
  - "[[Release/flask-wtf-0.14.3]]"
  - "[[Release/pillow-7.1]]"
MOVES:
  - from: flask-login-0.5
    lockstep: false
    target: "[[Release/flask-login-0.6]]"
  - from: flask-mail-0.9
    lockstep: false
    target: "[[Release/flask-mail-0.10]]"
  - from: flask-sqlalchemy-2.4
    lockstep: false
    target: "[[Release/flask-sqlalchemy-2.5]]"
  - from: flask-wtf-0.14.3
    lockstep: false
    target: "[[Release/flask-wtf-1.2.1]]"
  - from: pillow-7.1
    lockstep: false
    target: "[[Release/pillow-9.5]]"
THEN:
  - "[[Step/albumy-plan-2]]"
---

Pin:
- flask-login==0.6.3
- flask-mail==0.10.0
- flask-sqlalchemy==2.5.1
- flask-wtf==1.2.1
- pillow==9.5.0

Why now:
- Must happen before step 4: Flask-Login 0.5.0 does not support Flask 2.2 (declares Flask 0.10–1.1 (any); evidence: requires_dist).
- Must happen before step 6: Flask-Mail 0.9.1 does not declare Python 3.12 (declares nothing about Python; evidence: none).
- Must happen before step 3: Flask-SQLAlchemy 2.4.4 does not support SQLAlchemy 1.4 (declares SQLAlchemy 1.2–1.3.24 (SQLAlchemy 1.4 made URL objects immutable, and Flask-SQLAlchemy before 2.5 assigns to them; Flask-SQLAlchemy 2.5.0 is the first release for SQLAlchemy 1.4); evidence: wheel).
- Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.1, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist).
- Must happen before step 4: Flask-WTF 0.14.3 does not support Flask 2.2 (declares Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-WTF 1.1.2 is the first release for Flask 3.0); evidence: wheel).
- Why not Flask-WTF 1.2.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.15; evidence: requires_python).
- Must happen before step 6: Pillow 7.1.2 does not support Python 3.12 (declares Python 3.6–3.8; evidence: wheel).
- Why not Pillow 10.0.1: it is a breaking release (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS), and the goal doesn't need it.
- Major version: Flask-WTF 0.14.3 → Flask-WTF 1.2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Pillow 7.1 → Pillow 9.5 crosses major versions 8, 9, and the graph has no migration notes for it: read the changelog and test this step.
- Test this step: Flask-SQLAlchemy 2.5.1 declares Python 3.4, 3.5, 3.6, 3.7 by its classifiers only, not Python 3.8; it sets no requires_python, so pip installs it there. Every release that declares Python 3.8 is past a breaking release (Flask-SQLAlchemy 3.0), so the plan keeps it rather than make that change for a classifier.

Declared compatible:
- Flask-Login 0.6.3 supports Flask 1.1 (requires_dist).
- Flask-Login 0.6.3 supports Python 3.8 (requires_python).
- Flask-Login 0.6.3 supports Werkzeug 1.0 (requires_dist).
- Flask-Mail 0.10.0 supports Flask 1.1 (requires_dist).
- Flask-Mail 0.10.0 supports Python 3.8 (requires_python).
- Flask-SQLAlchemy 2.5.1 supports Flask 1.1 (requires_dist).
- Flask-SQLAlchemy 2.5.1 with Python 3.8: not declared, but allowed by its requirements (test it).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.3.15 (requires_dist).
- Flask-WTF 1.2.1 supports Flask 1.1 (requires_dist).
- Flask-WTF 1.2.1 supports itsdangerous 1.1 (requires_dist).
- Flask-WTF 1.2.1 supports Python 3.8 (requires_python).
- Pillow 9.5.0 supports Python 3.8 (wheel).

Not checked (pins outside the graph):
- flask-whooshee 0.7.0 declares no requirement on Flask-SQLAlchemy in its PyPI metadata (an old source release), though it needs it

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
