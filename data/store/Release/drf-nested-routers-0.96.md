---
type: Release
cycle: "0.96"
latest: 0.96.0
lts: false
name: drf-nested-routers-0.96
product: drf-nested-routers
registry_source: https://pypi.org/project/drf-nested-routers/0.96.0/
released:
  __type: date
  value: 2026-11-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.13]]"
RELEASE_OF:
  - "[[Product/drf-nested-routers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    spec: Django REST framework 3.17–3.18 (>=3.17.2)
    target: "[[Product/djangorestframework]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/drf-nested-routers/0.96.0/
    target: "[[Release/python-3.15]]"
---

drf-nested-routers 0.96, latest patch 0.96.0, released 2026-11-19.
