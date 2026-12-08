---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - python-dateutil==3.0.0
  - python-dotenv==1.0.1
  - six==1.17.0
lockstep: false
major:
  - python-dateutil-3.0
  - python-dotenv-1.0
n: 2
name: albumy-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: |-
  Upgrade: python-dateutil 2.8 → 3.0, python-dotenv 0.12 → 1.0, six 1.14 → 1.17
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 6: python-dateutil 2.8.2 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier). Why not python-dateutil 4.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.11–3.15; evidence: classifier). Must happen before step 6: python-dotenv 0.12.0 does not declare Python 3.12 (declares Python 3.6–3.8; evidence: classifier). Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier). Must happen before step 6: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog). Major version: python-dateutil 2.8 → python-dateutil 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step. Major version: python-dotenv 0.12 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
BECAUSE:
  - reason: python-dateutil 2.8 does not declare Python 3.12
    source: https://pypi.org/project/python-dateutil/2.8.2/
    target: "[[Release/python-3.12]]"
  - reason: python-dotenv 0.12 does not declare Python 3.12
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
  - "[[Release/python-dateutil-2.8]]"
  - "[[Release/python-dotenv-0.12]]"
  - "[[Release/six-1.14]]"
MOVES:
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
  - "[[Step/albumy-plan-3]]"
---

Pin:
- python-dateutil==3.0.0
- python-dotenv==1.0.1
- six==1.17.0

Why now:
- Must happen before step 6: python-dateutil 2.8.2 does not declare Python 3.12 (declares Python 3.6–3.9; evidence: classifier).
- Why not python-dateutil 4.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.11–3.15; evidence: classifier).
- Must happen before step 6: python-dotenv 0.12.0 does not declare Python 3.12 (declares Python 3.6–3.8; evidence: classifier).
- Why not python-dotenv 1.1.1: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: classifier).
- Must happen before step 6: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).
- Major version: python-dateutil 2.8 → python-dateutil 3.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.
- Major version: python-dotenv 0.12 → python-dotenv 1.0 is a new major version, and the graph has no migration notes for it: read the changelog and test this step.

Declared compatible:
- python-dateutil 3.0.0 supports Python 3.8 (classifier).
- python-dateutil 3.0.0 supports six 1.17 (requires_dist).
- python-dotenv 1.0.1 supports Python 3.8 (classifier).
- six 1.17.0 supports Python 3.8 (requires_python).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
