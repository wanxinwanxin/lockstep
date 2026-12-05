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
major: []
n: 5
name: albumy-plan-5
outside_test:
  - |-
    flask-avatars 0.2.2 declares Pillow with no version, and came out in 2019-03, before Pillow 10.0, a breaking release: that says nothing about 10.4
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Pillow 9.5 → 10.4"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 6: Pillow 9.5.0 does not support Python 3.12 (declares Python 3.7–3.11; evidence: wheel). Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: wheel). Breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS. The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: |-
      breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS
    source: https://pillow.readthedocs.io/en/stable/releasenotes/10.0.0.html
    target: "[[Release/pillow-10.0]]"
  - reason: Pillow 11.0 does not support Python 3.8
    source: https://pypi.org/project/pillow/11.0.0/
    target: "[[Release/pillow-11.0]]"
  - reason: Pillow 9.5 does not support Python 3.12
    source: https://pypi.org/project/pillow/9.5.0/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/pillow-9.5]]"
MOVES:
  - from: pillow-9.5
    lockstep: false
    target: "[[Release/pillow-10.4]]"
THEN:
  - "[[Step/albumy-plan-6]]"
---

Pin:
- pillow==10.4.0

Why now:
- Must happen before step 6: Pillow 9.5.0 does not support Python 3.12 (declares Python 3.7–3.11; evidence: wheel).
- Why not Pillow 11.0.0: it does not support Python 3.8, which the stack runs at this step (it declares Python 3.9–3.13; evidence: wheel).
- Breaking release: Pillow 10 removed deprecated constants and methods, such as Image.ANTIALIAS. The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Pillow 10.4.0 supports Python 3.8 (wheel).

Test (pins outside the graph, or set aside):
- flask-avatars 0.2.2 declares Pillow with no version, and came out in 2019-03, before Pillow 10.0, a breaking release: that says nothing about 10.4

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
