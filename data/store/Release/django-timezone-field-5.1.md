---
type: Release
cycle: "5.1"
latest: "5.1"
lts: false
name: django-timezone-field-5.1
needs:
  - backports-zoneinfo<0.3.0,>=0.2.1; python_version < "3.9"
product: django-timezone-field
registry_source: https://pypi.org/project/django-timezone-field/5.1/
released:
  __type: date
  value: 2023-06-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/django-timezone-field-6.0]]"
RELEASE_OF:
  - "[[Product/django-timezone-field]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    spec: Django 2.2, 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-timezone-field/5.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-timezone-field/5.1/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-timezone-field/5.1/
    target: "[[Release/python-3.15]]"
---

django-timezone-field 5.1, latest patch 5.1, released 2023-06-18.
