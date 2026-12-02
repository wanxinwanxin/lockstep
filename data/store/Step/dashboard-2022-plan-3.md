---
type: Step
action: upgrade
breaking: []
bumps: []
lockstep: false
major: []
n: 3
name: dashboard-2022-plan-3
outside_test: []
resolver: ok
resolver_detail: uv resolves this step's whole pin set
status: todo
summary: "Upgrade: Django REST framework 3.13 → 3.15.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 4: Django REST framework 3.13.1 does not support Django 4.1 (declares Django 2.2, 3.0, 3.1, 3.2, 4.0; evidence: classifier). Why not Django REST framework 3.15.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier).
BECAUSE:
  - reason: Django REST framework 3.13 does not support Django 4.1
    source: https://pypi.org/project/djangorestframework/3.13.1/
    target: "[[Release/django-4.1]]"
  - reason: Django REST framework 3.15.2 does not support Django 4.0
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/djangorestframework-3.15.2]]"
FROM:
  - "[[Release/djangorestframework-3.13]]"
MOVES:
  - from: djangorestframework-3.13
    lockstep: false
    target: "[[Release/djangorestframework-3.15.1]]"
THEN:
  - "[[Step/dashboard-2022-plan-4]]"
---

Why now:
- Must happen before step 4: Django REST framework 3.13.1 does not support Django 4.1 (declares Django 2.2, 3.0, 3.1, 3.2, 4.0; evidence: classifier).
- Why not Django REST framework 3.15.2: it does not support Django 4.0, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier).

Declared compatible:
- Django REST framework 3.15.1 supports Django 4.0 (classifier).
- Django REST framework 3.15.1 supports Python 3.10 (classifier).

Resolver:
- uv resolves this step's whole pin set
