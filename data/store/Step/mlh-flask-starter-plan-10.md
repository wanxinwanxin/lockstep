---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - alembic==1.14.1
  - cffi==1.17.1
  - pycparser==2.23
  - python-dotenv==1.0.1
  - requests==2.32.4
lockstep: false
major:
  - python-dotenv-1.0
n: 10
name: mlh-flask-starter-plan-10
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: alembic 1.12 → 1.14, cffi 1.15 → 1.17, pycparser 2.21 → 2.23, python-dotenv 0.21 → 1.0, Requests 2.31 → 2.32.4
track: server
unchecked_pins:
  - misaka 2.1.1 declares no requirement on cffi in its PyPI metadata (an old source release), though it needs it
untested: false
unverified: false
why: |-
  Must happen before step 11: alembic 1.12.1 does not declare Python 3.12 (declares Python 3.7–3.10; evidence: classifier). Why not alembic 1.15.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier). Must happen before step 11: cffi 1.15.1 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel). Why not cffi 2.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel). Must happen before step 11: pycparser 2.21 does not declare Python 3.12 (declares Python 3.6–3.10; evidence: classifier). Why not pycparser 3.0: cffi 1.17.1, which the stack runs at this step, does not support it (it declares pycparser 2.18–2.23 (any); evidence: requires_dist). Must happen before step 11: python-dotenv 0.21.1 does not declare Python 3.12 (declares Python 3.7–3.11; evidence: classifier). Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier). Must happen before step 11: Requests 2.31.0 does not declare Python 3.12 (declares Python 3.7–3.11; evidence: classifier). Why not Requests 2.32.5: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: classifier). Major version: python-dotenv 0.21 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: alembic 1.15 does not support Python 3.8
    source: https://pypi.org/project/alembic/1.15.2/
    target: "[[Release/alembic-1.15]]"
  - reason: cffi 2.0 does not support Python 3.8
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/cffi-2.0]]"
  - reason: cffi 1.17 does not support pycparser 3.0
    source: https://pypi.org/project/cffi/1.17.1/
    target: "[[Release/pycparser-3.0]]"
  - reason: Requests 2.31 does not declare Python 3.12
    source: https://pypi.org/project/requests/2.31.0/
    target: "[[Release/python-3.12]]"
  - reason: alembic 1.12 does not declare Python 3.12
    source: https://pypi.org/project/alembic/1.12.1/
    target: "[[Release/python-3.12]]"
  - reason: cffi 1.15 does not support Python 3.12
    source: https://pypi.org/project/cffi/1.15.1/
    target: "[[Release/python-3.12]]"
  - reason: pycparser 2.21 does not declare Python 3.12
    source: https://pypi.org/project/pycparser/2.21/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 0.21 does not declare Python 3.12
    source: https://pypi.org/project/python-dotenv/0.21.1/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 1.1 does not support Python 3.8
    source: https://pypi.org/project/python-dotenv/1.1.1/
    target: "[[Release/python-dotenv-1.1]]"
  - reason: Requests 2.32.5 does not support Python 3.8
    source: https://pypi.org/project/requests/2.32.5/
    target: "[[Release/requests-2.32.5]]"
FROM:
  - "[[Release/alembic-1.12]]"
  - "[[Release/cffi-1.15]]"
  - "[[Release/pycparser-2.21]]"
  - "[[Release/python-dotenv-0.21]]"
  - "[[Release/requests-2.31]]"
MOVES:
  - from: alembic-1.12
    lockstep: false
    target: "[[Release/alembic-1.14]]"
  - from: cffi-1.15
    lockstep: false
    target: "[[Release/cffi-1.17]]"
  - from: pycparser-2.21
    lockstep: false
    target: "[[Release/pycparser-2.23]]"
  - from: python-dotenv-0.21
    lockstep: false
    target: "[[Release/python-dotenv-1.0]]"
  - from: requests-2.31
    lockstep: false
    target: "[[Release/requests-2.32.4]]"
THEN:
  - "[[Step/mlh-flask-starter-plan-11]]"
---

Pin:
- alembic==1.14.1
- cffi==1.17.1
- pycparser==2.23
- python-dotenv==1.0.1
- requests==2.32.4

Why now:
- Must happen before step 11: alembic 1.12.1 does not declare Python 3.12 (declares Python 3.7–3.10; evidence: classifier).
- Why not alembic 1.15.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
- Must happen before step 11: cffi 1.15.1 does not support Python 3.12 (declares Python 3.6–3.11; evidence: wheel).
- Why not cffi 2.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: wheel).
- Must happen before step 11: pycparser 2.21 does not declare Python 3.12 (declares Python 3.6–3.10; evidence: classifier).
- Why not pycparser 3.0: cffi 1.17.1, which the stack runs at this step, does not support it (it declares pycparser 2.18–2.23 (any); evidence: requires_dist).
- Must happen before step 11: python-dotenv 0.21.1 does not declare Python 3.12 (declares Python 3.7–3.11; evidence: classifier).
- Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
- Must happen before step 11: Requests 2.31.0 does not declare Python 3.12 (declares Python 3.7–3.11; evidence: classifier).
- Why not Requests 2.32.5: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.14; evidence: classifier).
- Major version: python-dotenv 0.21 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- alembic 1.14.1 supports Python 3.8 (classifier).
- alembic 1.14.1 supports SQLAlchemy 1.4 (requires_dist).
- cffi 1.17.1 supports pycparser 2.23 (requires_dist).
- cffi 1.17.1 supports Python 3.8 (wheel).
- pycparser 2.23 supports Python 3.8 (classifier).
- python-dotenv 1.0.1 supports Python 3.8 (classifier).
- Requests 2.32.4 supports certifi 2025.4.26 (requires_dist).
- Requests 2.32.4 supports idna 3.10 (requires_dist).
- Requests 2.32.4 supports Python 3.8 (classifier).
- Requests 2.32.4 supports urllib3 1.26.20 (requires_dist).

Not checked (pins outside the graph):
- misaka 2.1.1 declares no requirement on cffi in its PyPI metadata (an old source release), though it needs it

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
