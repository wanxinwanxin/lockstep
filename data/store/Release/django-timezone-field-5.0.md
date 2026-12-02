---
type: Release
cycle: "5.0"
latest: "5.0"
lts: false
name: django-timezone-field-5.0
needs:
  - backports-zoneinfo<0.3.0,>=0.2.1; python_version < "3.9"
product: django-timezone-field
registry_source: https://pypi.org/project/django-timezone-field/5.0/
released:
  __type: date
  value: 2022-02-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/django-timezone-field-5.1]]"
RELEASE_OF:
  - "[[Product/django-timezone-field]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    spec: Django 2.2, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.0/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-timezone-field/5.0/
    target: "[[Release/python-3.15]]"
---

django-timezone-field 5.0, latest patch 5.0, released 2022-02-09.
