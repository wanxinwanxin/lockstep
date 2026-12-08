---
type: Step
action: upgrade
breaking: []
bumps: []
edits:
  - djangorestframework==3.16.1
lockstep: false
major: []
n: 5
name: dashboard-2022-plan-5
outside_test: []
resolver: ok
resolver_detail: |-
  uv finds a version for every pin (resolution only: nothing installed or imported)
status: todo
summary: "Upgrade: Django REST framework 3.15.1 → 3.16"
track: server
unchecked_pins: []
untested: false
unverified: false
why: |-
  Must happen before step 7: Django REST framework 3.15.1 does not declare Django 5.1 (declares Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0; evidence: classifier). Why not Django REST framework 3.17.2: it is a breaking release (Django REST framework 3.17 removed its deprecated CoreAPI support: include_docs_urls, the coreapi schemas and CoreJSONRenderer), and the goal doesn't need it.
BECAUSE:
  - reason: Django REST framework 3.15.1 does not declare Django 5.1
    source: https://pypi.org/project/djangorestframework/3.15.1/
    target: "[[Release/django-5.1]]"
  - reason: |-
      breaking release: Django REST framework 3.17 removed its deprecated CoreAPI support: include_docs_urls, the coreapi schemas and CoreJSONRenderer
    source: https://www.django-rest-framework.org/community/release-notes/#3170
    target: "[[Release/djangorestframework-3.17]]"
FROM:
  - "[[Release/djangorestframework-3.15.1]]"
MOVES:
  - from: djangorestframework-3.15.1
    lockstep: false
    target: "[[Release/djangorestframework-3.16]]"
THEN:
  - "[[Step/dashboard-2022-plan-6]]"
---

Pin:
- djangorestframework==3.16.1

Why now:
- Must happen before step 7: Django REST framework 3.15.1 does not declare Django 5.1 (declares Django 3.0, 3.1, 3.2, 4.0, 4.1, 4.2, 5.0; evidence: classifier).
- Why not Django REST framework 3.17.2: it is a breaking release (Django REST framework 3.17 removed its deprecated CoreAPI support: include_docs_urls, the coreapi schemas and CoreJSONRenderer), and the goal doesn't need it.

Declared compatible:
- Django REST framework 3.16.1 supports Django 4.2 (classifier).
- Django REST framework 3.16.1 supports Python 3.10 (classifier).

Resolver:
- uv finds a version for every pin (resolution only: nothing installed or imported)
