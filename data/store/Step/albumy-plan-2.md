---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - six==1.17.0
lockstep: false
major: []
n: 2
name: albumy-plan-2
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: six 1.14 → 1.17"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 6: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).
BECAUSE:
  - reason: six 1.14 does not support Python 3.12
    source: https://github.com/benjaminp/six/blob/main/CHANGES
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/six-1.14]]"
MOVES:
  - from: six-1.14
    lockstep: false
    target: "[[Release/six-1.17]]"
THEN:
  - "[[Step/albumy-plan-3]]"
---

Pin:
- six==1.17.0

Why now:
- Must happen before step 6: six 1.14.0 does not support Python 3.12 (declares Python 3.6–3.11 (Python 3.12 removed the find_module() fallback that six's six.moves importer relies on before 1.16.0; six 1.16.0 is the first release for Python 3.12); evidence: changelog).

Declared compatible:
- six 1.17.0 supports Python 3.8 (requires_python).
- python-dateutil 3.0.0 supports six 1.17 (requires_dist).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
