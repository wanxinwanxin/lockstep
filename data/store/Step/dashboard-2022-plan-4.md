---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - djangorestframework==3.17.2
lockstep: false
major: []
n: 4
name: dashboard-2022-plan-4
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django REST framework 3.15.1 → 3.17"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 6: Django REST framework 3.15.1 does not support Django 5.1 (declares Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0; evidence: classifier). Why not Django REST framework 3.18.3: it does not support Django 4.2, which the stack runs at this step (it declares Django 5.2, 6.0, 6.1; evidence: classifier).
BECAUSE:
  - reason: Django REST framework 3.15.1 does not support Django 5.1
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-5.1]]"
  - reason: Django REST framework 3.18 does not support Django 4.2
    source: https://pypi.org/project/djangorestframework/3.18.3/
    target: "[[Release/djangorestframework-3.18]]"
FROM:
  - "[[Release/djangorestframework-3.15.1]]"
MOVES:
  - from: djangorestframework-3.15.1
    lockstep: false
    target: "[[Release/djangorestframework-3.17]]"
THEN:
  - "[[Step/dashboard-2022-plan-5]]"
---

Pin:
- djangorestframework==3.17.2

Why now:
- Must happen before step 6: Django REST framework 3.15.1 does not support Django 5.1 (declares Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0; evidence: classifier).
- Why not Django REST framework 3.18.3: it does not support Django 4.2, which the stack runs at this step (it declares Django 5.2, 6.0, 6.1; evidence: classifier).

Declared compatible:
- Django REST framework 3.17.2 supports Django 4.2 (classifier).
- Django REST framework 3.17.2 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
