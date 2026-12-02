---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - alembic==1.7.7
  - certifi==2025.4.26
  - cffi==1.15.1
  - click==7.1.2
  - flask-sqlalchemy==2.5.1
  - flask==1.1.4
  - gunicorn==21.2.0
  - idna==3.10
  - jinja2==2.11.3
  - psycopg2==2.9.8
  - pycparser==2.21
  - python-dotenv==0.20.0
  - requests==2.27.1
  - six==1.17.0
  - sqlalchemy==1.4.54
  - urllib3==1.26.20
  - werkzeug==0.16.1
lockstep: false
major:
  - gunicorn-21.2
  - idna-3.10
n: 1
name: mlh-flask-starter-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: alembic 1.0 → 1.7, certifi 2018 → 2025.4.26, cffi 1.11 → 1.15, click 7.0 → 7.1, Flask-SQLAlchemy 2.3 → 2.5, Gunicorn 19.9 → 21.2, Jinja2 2.10.1 → 2.11, psycopg2 (source build) 2.7.4 → 2.9.8, pycparser 2.19 → 2.21, python-dotenv 0.10.2 → 0.20, Requests 2.21 → 2.27, six 1.12 → 1.17, SQLAlchemy 1.3.15 → 1.4, Werkzeug 0.14 → 0.16, Flask 1.0 → 1.1, idna 2.8 → 3.10, urllib3 1.24 → 1.26.20
track: server
unchecked_pins:
  - flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports
untested: false
unverified: false
why: |-
  Must happen before step 2: alembic 1.0.11 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not alembic 1.8.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.10; evidence: classifier). Must happen before step 5: certifi 2018.11.29 does not support Python 3.8 (declares Python 3.6–3.7; evidence: classifier). Why not certifi 2025.11.12: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.14; evidence: classifier). Must happen before step 5: cffi 1.11.5 does not support Python 3.8 (declares Python 3.6–3.7; evidence: wheel). Why not cffi 1.16.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: wheel). Must happen before step 4: Flask 2.2.5 does not support click 7.0 (declares click 8.0–8.5 (>=8.0); evidence: requires_dist). Why not click 8.0.4: Flask 1.1.4, which the stack runs at this step, does not support it (it declares click 6.7–7.1 (<8.0,>=5.1); evidence: requires_dist). Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.1, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist). Must happen before step 2: Gunicorn 19.9.0 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not Gunicorn 22.0.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Must happen before step 2: Jinja2 2.10.1 does not support Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Jinja2 2.10.2 is the first release for Python 3.10); evidence: changelog). Why not Jinja2 3.0.3: Flask 1.1.4, which the stack runs at this step, does not support it (it declares Jinja2 2.10.1–2.11 (<3.0,>=2.10.1); evidence: requires_dist). Must happen before step 2: psycopg2 (source build) 2.7.4 does not support Python 3.7 (declares Python 3.6; evidence: wheel). Why not psycopg2 (source build) 2.9.9: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Must happen before step 2: pycparser 2.19 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not pycparser 2.22: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier). Must happen before step 2: python-dotenv 0.10.2 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not python-dotenv 0.21.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier). Why not Requests 2.28.2: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier). Must happen before step 7: six 1.12.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog). Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist). Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist). Must happen before step 2: Werkzeug 0.14.1 does not support Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Werkzeug 0.15.0 is the first release for Python 3.10); evidence: changelog). Must happen before step 3: Flask 1.0.4 does not support Werkzeug 1.0 (declares Werkzeug 0.14–0.16 (>=0.14); evidence: requires_dist). Why not Flask 2.0.3: Flask-SQLAlchemy 2.5.1, which the stack runs at this step, does not support it (it declares Flask 1.0–1.1 (>=0.10); evidence: requires_dist). Must happen before step 2: idna 2.8 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not idna 3.11: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.14; evidence: classifier). Must happen before step 2: urllib3 1.24.3 does not support Python 3.7 (declares Python 3.6; evidence: classifier). Why not urllib3 2.0.7: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier). Major version: Gunicorn 19.9 → Gunicorn 21.2 crosses major versions 20, 21, and the graph has no migration notes for it: read the changelog and test this step. Major version: idna 2.8 → idna 3.10 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: alembic 1.8 does not support Python 3.6
    source: https://pypi.org/project/alembic/1.8.1/
    target: "[[Release/alembic-1.8]]"
  - reason: certifi 2025.11.12 does not support Python 3.6
    source: https://pypi.org/project/certifi/2025.11.12/
    target: "[[Release/certifi-2025.11.12]]"
  - reason: cffi 1.16 does not support Python 3.6
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/cffi-1.16]]"
  - reason: Flask 1.1 does not support click 8.0
    source: https://pypi.org/project/flask/1.1.4/
    target: "[[Release/click-8.0]]"
  - reason: Flask-SQLAlchemy 2.5 does not support Flask 2.0
    source: https://pypi.org/project/flask-sqlalchemy/2.5.1/
    target: "[[Release/flask-2.0]]"
  - reason: Flask 2.2 does not support click 7.0
    source: https://pypi.org/project/flask/2.2.5/
    target: "[[Release/flask-2.2]]"
  - reason: Flask-SQLAlchemy 3.0 does not support Flask 1.1
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: Flask-SQLAlchemy 3.0 does not support SQLAlchemy 1.3.15
    source: https://pypi.org/project/flask-sqlalchemy/3.0.5/
    target: "[[Release/flask-sqlalchemy-3.0]]"
  - reason: Gunicorn 22.0 does not support Python 3.6
    source: https://pypi.org/project/gunicorn/22.0.0/
    target: "[[Release/gunicorn-22.0]]"
  - reason: idna 3.11 does not support Python 3.6
    source: https://pypi.org/project/idna/3.11/
    target: "[[Release/idna-3.11]]"
  - reason: Flask 1.1 does not support Jinja2 3.0
    source: https://pypi.org/project/flask/1.1.4/
    target: "[[Release/jinja2-3.0]]"
  - reason: psycopg2 (source build) 2.9.9 does not support Python 3.6
    source: https://pypi.org/project/psycopg2/2.9.9/
    target: "[[Release/psycopg2-2.9.9]]"
  - reason: pycparser 2.22 does not support Python 3.6
    source: https://pypi.org/project/pycparser/2.22/
    target: "[[Release/pycparser-2.22]]"
  - reason: six 1.12 does not support Python 3.12
    source: https://github.com/benjaminp/six/blob/main/CHANGES
    target: "[[Release/python-3.12]]"
  - reason: Gunicorn 19.9 does not support Python 3.7
    source: https://pypi.org/project/gunicorn/19.9.0/
    target: "[[Release/python-3.7]]"
  - reason: Jinja2 2.10.1 does not support Python 3.7
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-2-10-2
    target: "[[Release/python-3.7]]"
  - reason: Werkzeug 0.14 does not support Python 3.7
    source: https://pypi.org/project/Werkzeug/0.15.0/
    target: "[[Release/python-3.7]]"
  - reason: alembic 1.0 does not support Python 3.7
    source: https://pypi.org/project/alembic/1.0.11/
    target: "[[Release/python-3.7]]"
  - reason: idna 2.8 does not support Python 3.7
    source: https://pypi.org/project/idna/2.8/
    target: "[[Release/python-3.7]]"
  - reason: psycopg2 (source build) 2.7.4 does not support Python 3.7
    source: https://pypi.org/project/psycopg2/2.7.4/
    target: "[[Release/python-3.7]]"
  - reason: pycparser 2.19 does not support Python 3.7
    source: https://pypi.org/project/pycparser/2.19/
    target: "[[Release/python-3.7]]"
  - reason: python-dotenv 0.10.2 does not support Python 3.7
    source: https://pypi.org/project/python-dotenv/0.10.2/
    target: "[[Release/python-3.7]]"
  - reason: urllib3 1.24 does not support Python 3.7
    source: https://pypi.org/project/urllib3/1.24.3/
    target: "[[Release/python-3.7]]"
  - reason: certifi 2018 does not support Python 3.8
    source: https://pypi.org/project/certifi/2018.11.29/
    target: "[[Release/python-3.8]]"
  - reason: cffi 1.11 does not support Python 3.8
    source: https://pypi.org/project/cffi/1.11.5/
    target: "[[Release/python-3.8]]"
  - reason: python-dotenv 0.21 does not support Python 3.6
    source: https://pypi.org/project/python-dotenv/0.21.1/
    target: "[[Release/python-dotenv-0.21]]"
  - reason: Requests 2.28 does not support Python 3.6
    source: https://pypi.org/project/requests/2.28.2/
    target: "[[Release/requests-2.28]]"
  - reason: alembic 1.7 does not support SQLAlchemy 2.0.44
    source: https://pypi.org/project/alembic/1.7.7/
    target: "[[Release/sqlalchemy-2.0.44]]"
  - reason: urllib3 2.0 does not support Python 3.6
    source: https://pypi.org/project/urllib3/2.0.7/
    target: "[[Release/urllib3-2.0]]"
  - reason: Flask 1.0 does not support Werkzeug 1.0
    source: https://pypi.org/project/flask/1.0.4/
    target: "[[Release/werkzeug-1.0]]"
FROM:
  - "[[Release/alembic-1.0]]"
  - "[[Release/certifi-2018]]"
  - "[[Release/cffi-1.11]]"
  - "[[Release/click-7.0]]"
  - "[[Release/flask-1.0]]"
  - "[[Release/flask-sqlalchemy-2.3]]"
  - "[[Release/gunicorn-19.9]]"
  - "[[Release/idna-2.8]]"
  - "[[Release/jinja2-2.10.1]]"
  - "[[Release/psycopg2-2.7.4]]"
  - "[[Release/pycparser-2.19]]"
  - "[[Release/python-dotenv-0.10.2]]"
  - "[[Release/requests-2.21]]"
  - "[[Release/six-1.12]]"
  - "[[Release/sqlalchemy-1.3.15]]"
  - "[[Release/urllib3-1.24]]"
  - "[[Release/werkzeug-0.14]]"
MOVES:
  - from: alembic-1.0
    lockstep: false
    target: "[[Release/alembic-1.7]]"
  - from: certifi-2018
    lockstep: false
    target: "[[Release/certifi-2025.4.26]]"
  - from: cffi-1.11
    lockstep: false
    target: "[[Release/cffi-1.15]]"
  - from: click-7.0
    lockstep: false
    target: "[[Release/click-7.1]]"
  - from: flask-1.0
    lockstep: false
    target: "[[Release/flask-1.1]]"
  - from: flask-sqlalchemy-2.3
    lockstep: false
    target: "[[Release/flask-sqlalchemy-2.5]]"
  - from: gunicorn-19.9
    lockstep: false
    target: "[[Release/gunicorn-21.2]]"
  - from: idna-2.8
    lockstep: false
    target: "[[Release/idna-3.10]]"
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
  - from: requests-2.21
    lockstep: false
    target: "[[Release/requests-2.27]]"
  - from: six-1.12
    lockstep: false
    target: "[[Release/six-1.17]]"
  - from: sqlalchemy-1.3.15
    lockstep: false
    target: "[[Release/sqlalchemy-1.4]]"
  - from: urllib3-1.24
    lockstep: false
    target: "[[Release/urllib3-1.26.20]]"
  - from: werkzeug-0.14
    lockstep: false
    target: "[[Release/werkzeug-0.16]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-2]]"
---

Pin:
- alembic==1.7.7
- certifi==2025.4.26
- cffi==1.15.1
- click==7.1.2
- flask-sqlalchemy==2.5.1
- flask==1.1.4
- gunicorn==21.2.0
- idna==3.10
- jinja2==2.11.3
- psycopg2==2.9.8
- pycparser==2.21
- python-dotenv==0.20.0
- requests==2.27.1
- six==1.17.0
- sqlalchemy==1.4.54
- urllib3==1.26.20
- werkzeug==0.16.1

Why now:
- Must happen before step 2: alembic 1.0.11 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not alembic 1.8.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.10; evidence: classifier).
- Must happen before step 5: certifi 2018.11.29 does not support Python 3.8 (declares Python 3.6–3.7; evidence: classifier).
- Why not certifi 2025.11.12: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.14; evidence: classifier).
- Must happen before step 5: cffi 1.11.5 does not support Python 3.8 (declares Python 3.6–3.7; evidence: wheel).
- Why not cffi 1.16.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: wheel).
- Must happen before step 4: Flask 2.2.5 does not support click 7.0 (declares click 8.0–8.5 (>=8.0); evidence: requires_dist).
- Why not click 8.0.4: Flask 1.1.4, which the stack runs at this step, does not support it (it declares click 6.7–7.1 (<8.0,>=5.1); evidence: requires_dist).
- Why not Flask-SQLAlchemy 3.0.5: it does not support Flask 1.1, which the stack runs at this step (it declares Flask 2.2–2.3 (>=2.2.5); evidence: requires_dist).
- Must happen before step 2: Gunicorn 19.9.0 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not Gunicorn 22.0.0: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Must happen before step 2: Jinja2 2.10.1 does not support Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Jinja2 2.10.2 is the first release for Python 3.10); evidence: changelog).
- Why not Jinja2 3.0.3: Flask 1.1.4, which the stack runs at this step, does not support it (it declares Jinja2 2.10.1–2.11 (<3.0,>=2.10.1); evidence: requires_dist).
- Must happen before step 2: psycopg2 (source build) 2.7.4 does not support Python 3.7 (declares Python 3.6; evidence: wheel).
- Why not psycopg2 (source build) 2.9.9: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Must happen before step 2: pycparser 2.19 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not pycparser 2.22: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.12; evidence: classifier).
- Must happen before step 2: python-dotenv 0.10.2 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not python-dotenv 0.21.1: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier).
- Why not Requests 2.28.2: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.11; evidence: classifier).
- Must happen before step 7: six 1.12.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).
- Must happen before step 4: Flask-SQLAlchemy 3.0.5 does not support SQLAlchemy 1.3.15 (declares SQLAlchemy 1.4–2.1 (>=1.4.18); evidence: requires_dist).
- Why not SQLAlchemy 2.0.44: alembic 1.7.7, which the stack runs at this step, does not support it (it declares SQLAlchemy 1.3.15–1.4 (>=1.3.0); evidence: requires_dist).
- Must happen before step 2: Werkzeug 0.14.1 does not support Python 3.7 (declares Python 3.6 (Python 3.10 removed the collections aliases of the abstract base classes (collections.Mapping and others), which it imports; Werkzeug 0.15.0 is the first release for Python 3.10); evidence: changelog).
- Must happen before step 3: Flask 1.0.4 does not support Werkzeug 1.0 (declares Werkzeug 0.14–0.16 (>=0.14); evidence: requires_dist).
- Why not Flask 2.0.3: Flask-SQLAlchemy 2.5.1, which the stack runs at this step, does not support it (it declares Flask 1.0–1.1 (>=0.10); evidence: requires_dist).
- Must happen before step 2: idna 2.8 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not idna 3.11: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.8–3.14; evidence: classifier).
- Must happen before step 2: urllib3 1.24.3 does not support Python 3.7 (declares Python 3.6; evidence: classifier).
- Why not urllib3 2.0.7: it does not support Python 3.6, which the stack runs at this step (it declares Python 3.7–3.12; evidence: classifier).
- Major version: Gunicorn 19.9 → Gunicorn 21.2 crosses major versions 20, 21, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: idna 2.8 → idna 3.10 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- alembic 1.7.7 supports Python 3.6 (classifier).
- alembic 1.7.7 supports SQLAlchemy 1.4 (requires_dist).
- certifi 2025.4.26 supports Python 3.6 (classifier).
- Requests 2.27.1 supports certifi 2025.4.26 (requires_dist).
- cffi 1.15.1 supports pycparser 2.21 (requires_dist).
- cffi 1.15.1 supports Python 3.6 (wheel).
- click 7.1.2 supports Python 3.6 (requires_python).
- Flask 1.1.4 supports click 7.1 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Flask 1.1 (requires_dist).
- Flask-SQLAlchemy 2.5.1 supports Python 3.6 (classifier).
- Flask-SQLAlchemy 2.5.1 supports SQLAlchemy 1.4 (requires_dist).
- Gunicorn 21.2.0 supports Python 3.6 (classifier).
- Jinja2 2.11.3 supports MarkupSafe 1.1 (requires_dist).
- Jinja2 2.11.3 supports Python 3.6 (classifier).
- Flask 1.1.4 supports Jinja2 2.11 (requires_dist).
- psycopg2 (source build) 2.9.8 supports Python 3.6 (classifier).
- pycparser 2.21 supports Python 3.6 (classifier).
- python-dotenv 0.20.0 supports Python 3.6 (classifier).
- Requests 2.27.1 supports idna 3.10 (requires_dist).
- Requests 2.27.1 supports Python 3.6 (classifier).
- Requests 2.27.1 supports urllib3 1.26.20 (requires_dist).
- six 1.17.0 supports Python 3.6 (requires_python).
- SQLAlchemy 1.4.54 supports Python 3.6 (wheel).
- Werkzeug 0.16.1 supports Python 3.6 (classifier).
- Flask 1.1.4 supports Werkzeug 0.16 (requires_dist).
- Flask 1.1.4 supports itsdangerous 1.1 (requires_dist).
- Flask 1.1.4 supports Python 3.6 (classifier).
- idna 3.10 supports Python 3.6 (classifier).
- urllib3 1.26.20 supports Python 3.6 (classifier).

Not checked (pins outside the graph):
- flask-misaka 1.0.0 is a Flask package that doesn't say which versions it supports

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
