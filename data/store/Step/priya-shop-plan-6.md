---
type: Step
action: upgrade
lockstep: false
n: 6
name: priya-shop-plan-6
status: todo
summary: "Upgrade: Pillow 8.4 → 12.3"
track: server
untested: false
why: |-
  Must happen before step 9: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel).
BECAUSE:
  - reason: Pillow 8.4 does not support Python 3.12
    source: https://pypi.org/project/pillow/8.4.0/
    target: "[[Release/python-3.12]]"
FROM:
  - "[[Release/pillow-8.4]]"
MOVES:
  - from: pillow-8.4
    lockstep: false
    target: "[[Release/pillow-12.3]]"
THEN:
  - "[[Step/priya-shop-plan-7]]"
---

Why now:
- Must happen before step 9: Pillow 8.4.0 does not support Python 3.12 (declares Python 3.6–3.10; evidence: wheel).

Safe because:
- Pillow 12.3.0 supports Python 3.10 (wheel).
