---
type: Step
action: upgrade
lockstep: false
n: 1
name: priya-shop-plan-1
status: todo
summary: "Upgrade: Pillow 8.4 → 10.4"
track: server
untested: false
why: |-
  Must happen before step 14: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel).
BECAUSE:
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

Why now:
- Must happen before step 14: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel).

Safe because:
- Pillow 10.4.0 supports Python 3.8 (wheel).
