---
type: Release
cycle: "1.20"
latest: 1.20.3
lts: false
name: drf-yasg-1.20
needs:
  - coreapi>=2.3.3
  - coreschema>=0.0.4
  - inflection>=0.3.1
  - ruamel-yaml>=0.16.13
  - uritemplate>=3.0.0
product: drf-yasg
registry_source: https://pypi.org/project/drf-yasg/1.20.3/
released:
  __type: date
  value: 2020-10-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.15.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-21]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/drf-yasg-1.21.10]]"
RELEASE_OF:
  - "[[Product/drf-yasg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    spec: Django REST framework 3.10–3.18 (>=3.10.3)
    target: "[[Product/djangorestframework]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    spec: packaging 21 (>=21.0)
    target: "[[Product/packaging]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.20.3/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.20.3/
    spec: pytz 2021–2026 (>=2021.1)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-3.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/django-6.1]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-22]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-23]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-25]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging >=21.0, written when 21.x was the newest
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-yasg/1.20.3/
    target: "[[Release/python-3.15]]"
---

drf-yasg 1.20, latest patch 1.20.3, released 2020-10-25.
