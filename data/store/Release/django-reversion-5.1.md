---
type: Release
cycle: "5.1"
latest: 5.1.0
lts: false
name: django-reversion-5.1
product: django-reversion
registry_source: https://pypi.org/project/django-reversion/5.1.0/
released:
  __type: date
  value: 2024-08-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-reversion-6.0]]"
RELEASE_OF:
  - "[[Product/django-reversion]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/5.1.0/
    spec: Django 4.2–5.2 (>=4.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/5.1.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=4.2, written when 5.x was the newest
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-6.0]]"
  - declared: Django >=4.2, written when 5.x was the newest
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-reversion/5.1.0/
    target: "[[Release/python-3.15]]"
---

django-reversion 5.1, latest patch 5.1.0, released 2024-08-09.
