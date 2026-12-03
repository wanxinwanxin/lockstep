---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - flask-wtf==1.2.1
  - pillow==9.5.0
  - python-dateutil==3.0.0
  - python-dotenv==1.0.1
  - six==1.17.0
lockstep: false
major:
  - flask-wtf-1.2.1
  - pillow-9.5
  - python-dateutil-3.0
  - python-dotenv-1.0
n: 3
name: albumy-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: Flask-WTF 0.15 → 1.2.1, Pillow 7.1 → 9.5, python-dateutil 2.8 → 3.0, python-dotenv 0.12 → 1.0, six 1.14 → 1.17
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 5: Flask-WTF 0.15.1 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Why not Flask-WTF 1.2.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.15; evidence: requires_python). Must happen before step 5: Pillow 7.1.2 does not support Python 3.12 (declares Python 3.6–3.8; evidence: wheel). Why not Pillow 10.0.1: it is a breaking release (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS), and the goal doesn't need it. Must happen before step 5: python-dateutil 2.8.2 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Why not python-dateutil 4.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.11–3.15; evidence: classifier). Must happen before step 5: python-dotenv 0.12.0 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier). Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier). Must happen before step 5: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog). Major version: Flask-WTF 0.15 → Flask-WTF 1.2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: Pillow 7.1 → Pillow 9.5 crosses major versions 8, 9, and the graph has no migration notes for it: read the changelog and test this step. Major version: python-dateutil 2.8 → python-dateutil 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: python-dotenv 0.12 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: Flask-WTF 1.2.2 does not support Python 3.8
    source: https://pypi.org/project/flask-wtf/1.2.2/
    target: "[[Release/flask-wtf-1.2.2]]"
  - reason: |-
      breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS
    source: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html
    target: "[[Release/pillow-10.0]]"
  - reason: Flask-WTF 0.15 does not support Python 3.12
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.12]]"
  - reason: Pillow 7.1 does not support Python 3.12
    source: https://pypi.org/project/pillow/7.1.2/
    target: "[[Release/python-3.12]]"
  - reason: python-dateutil 2.8 does not support Python 3.12
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 0.12 does not support Python 3.12
    source: https://pypi.org/project/python-dotenv/0.12.0/
    target: "[[Release/python-3.12]]"
  - reason: six 1.14 does not support Python 3.12
    source: https://github.com/benjaminp/six/blob/main/CHANGES
    target: "[[Release/python-3.12]]"
  - reason: python-dateutil 4.0 does not support Python 3.8
    source: https://pypi.org/project/python-dateutil/4.0.0/
    target: "[[Release/python-dateutil-4.0]]"
  - reason: python-dotenv 1.1 does not support Python 3.8
    source: https://pypi.org/project/python-dotenv/1.1.1/
    target: "[[Release/python-dotenv-1.1]]"
FROM:
  - "[[Release/flask-wtf-0.15]]"
  - "[[Release/pillow-7.1]]"
  - "[[Release/python-dateutil-2.8]]"
  - "[[Release/python-dotenv-0.12]]"
  - "[[Release/six-1.14]]"
MOVES:
  - from: flask-wtf-0.15
    lockstep: false
    target: "[[Release/flask-wtf-1.2.1]]"
  - from: pillow-7.1
    lockstep: false
    target: "[[Release/pillow-9.5]]"
  - from: python-dateutil-2.8
    lockstep: false
    target: "[[Release/python-dateutil-3.0]]"
  - from: python-dotenv-0.12
    lockstep: false
    target: "[[Release/python-dotenv-1.0]]"
  - from: six-1.14
    lockstep: false
    target: "[[Release/six-1.17]]"
THEN:
  - "[[Step/albumy-plan-4]]"
---

Pin:
- flask-wtf==1.2.1
- pillow==9.5.0
- python-dateutil==3.0.0
- python-dotenv==1.0.1
- six==1.17.0

Why now:
- Must happen before step 5: Flask-WTF 0.15.1 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Why not Flask-WTF 1.2.2: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.15; evidence: requires_python).
- Must happen before step 5: Pillow 7.1.2 does not support Python 3.12 (declares Python 3.6–3.8; evidence: wheel).
- Why not Pillow 10.0.1: it is a breaking release (Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS), and the goal doesn't need it.
- Must happen before step 5: python-dateutil 2.8.2 does not support Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Why not python-dateutil 4.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.11–3.15; evidence: classifier).
- Must happen before step 5: python-dotenv 0.12.0 does not support Python 3.12 (declares Python 3.6–3.8; evidence: classifier).
- Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
- Must happen before step 5: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).
- Major version: Flask-WTF 0.15 → Flask-WTF 1.2.1 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: Pillow 7.1 → Pillow 9.5 crosses major versions 8, 9, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: python-dateutil 2.8 → python-dateutil 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: python-dotenv 0.12 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- Flask-WTF 1.2.1 supports Flask 2.2 (requires_dist).
- Flask-WTF 1.2.1 supports itsdangerous 2.0 (requires_dist).
- Flask-WTF 1.2.1 supports Python 3.8 (requires_python).
- Pillow 9.5.0 supports Python 3.8 (wheel).
- python-dateutil 3.0.0 supports Python 3.8 (classifier).
- python-dateutil 3.0.0 supports six 1.17 (requires_dist).
- python-dotenv 1.0.1 supports Python 3.8 (classifier).
- six 1.17.0 supports Python 3.8 (requires_python).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
