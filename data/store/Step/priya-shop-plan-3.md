---
type: Step
action: upgrade
breaking:
  - |-
    djangorestframework-3.14: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context() (https://www.django-rest-framework.org/community/3.14-announcement/#serializersnullbooleanfield)
bumps: []
edits:
  - djangorestframework==3.15.1
lockstep: false
major: []
n: 3
name: priya-shop-plan-3
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django REST framework 3.12 → 3.15.1"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 4: Django REST framework 3.12.4 does not declare Django 4.0 (declares Django 2.2, 3.0, 3.1; evidence: classifier). Why not Django REST framework 3.15.2: it does not support Django 3.2, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier). Breaking release: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context(). The packages declare it compatible, but your code may have to change; test this step.
BECAUSE:
  - reason: Django REST framework 3.12 does not declare Django 4.0
    source: https://pypi.org/project/djangorestframework/3.12.4/
    target: "[[Release/django-4.0]]"
  - reason: |-
      breaking release: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context()
    source: https://www.django-rest-framework.org/community/3.14-announcement/#serializersnullbooleanfield
    target: "[[Release/djangorestframework-3.14]]"
  - reason: Django REST framework 3.15.2 does not support Django 3.2
    source: https://pypi.org/project/djangorestframework/3.15.2/
    target: "[[Release/djangorestframework-3.15.2]]"
FROM:
  - "[[Release/djangorestframework-3.12]]"
MOVES:
  - from: djangorestframework-3.12
    lockstep: false
    target: "[[Release/djangorestframework-3.15.1]]"
THEN:
  - "[[Step/priya-shop-plan-4]]"
---

Pin:
- djangorestframework==3.15.1

Why now:
- Must happen before step 4: Django REST framework 3.12.4 does not declare Django 4.0 (declares Django 2.2, 3.0, 3.1; evidence: classifier).
- Why not Django REST framework 3.15.2: it does not support Django 3.2, which the stack runs at this step (it declares Django 4.2, 5.0; evidence: classifier).
- Breaking release: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context(). The packages declare it compatible, but your code may have to change; test this step.

Declared compatible:
- Django REST framework 3.15.1 supports Django 3.2 (classifier).
- Django REST framework 3.15.1 supports Python 3.8 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
