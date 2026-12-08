---
type: Step
action: upgrade
breaking:
  - |-
    pillow-10.0: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS (https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html)
bumps: []
edits:
  - pillow==10.4.0
lockstep: false
major:
  - pillow-10.4
n: 1
name: priya-shop-plan-1
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Pillow 8.4 → 10.4"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 11: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel). Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: wheel). Breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS. The packages declare it compatible, but your code may have to change; test this step. Major version: Pillow 8.4 → Pillow 10.4 crosses major version 9, and the graph's migration notes cover only 10 (the breaking release above): read the changelog and test this step.
BECAUSE:
  - reason: |-
      breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS
    source: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html
    target: "[[Release/pillow-10.0]]"
  - reason: Pillow 11.0 does not support Python 3.8
    source: https://pypi.org/project/pillow/11.0.0/
    target: "[[Release/pillow-11.0]]"
  - reason: Pillow 8.4 does not support Python 3.12
    source: https://pypi.org/project/pillow/8.4.0/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/pillow-8.4]]"
MOVES:
  - from: pillow-8.4
    lockstep: false
    target: "[[Release/pillow-10.4]]"
THEN:
  - "[[Step/priya-shop-plan-2]]"
---

Pin:
- pillow==10.4.0

Why now:
- Must happen before step 11: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel).
- Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: wheel).
- Breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS. The packages declare it compatible, but your code may have to change; test this step.
- Major version: Pillow 8.4 → Pillow 10.4 crosses major version 9, and the graph's migration notes cover only 10 (the breaking release above): read the changelog and test this step.

Declared compatible:
- Pillow 10.4.0 supports Python 3.8 (wheel).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
