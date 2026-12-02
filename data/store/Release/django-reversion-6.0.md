---
type: Release
cycle: "6.0"
latest: 6.0.0
lts: false
name: django-reversion-6.0
product: django-reversion
registry_source: https://pypi.org/project/django-reversion/6.0.0/
released:
  __type: date
  value: 2025-09-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-reversion-6.1]]"
RELEASE_OF:
  - "[[Product/django-reversion]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-reversion/6.0.0/
    spec: Django 4.2–5.2 (>=4.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-reversion/6.0.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=4.2, written when 5.x was the newest
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django >=4.2, written when 5.x was the newest
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-reversion/6.0.0/
    target: "[[Release/python-3.15]]"
---

django-reversion 6.0, latest patch 6.0.0, released 2025-09-20.
