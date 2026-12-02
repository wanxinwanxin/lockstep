---
type: Release
cycle: "0.20"
latest: 0.20.0
lts: false
name: django-mptt-0.20
product: django-mptt
registry_source: https://pypi.org/project/django-mptt/0.20.0/
released:
  __type: date
  value: 2026-10-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-js-asset-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-js-asset-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-js-asset-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-mptt-0.21]]"
RELEASE_OF:
  - "[[Product/django-mptt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.20.0/
    spec: django-js-asset 4.0–4.2 (>=4.0)
    target: "[[Product/django-js-asset]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.20.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: django-js-asset >=4.0, written when 4.x was the newest
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/django-js-asset-5.0]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-mptt/0.20.0/
    target: "[[Release/python-3.15]]"
---

django-mptt 0.20, latest patch 0.20.0, released 2026-10-20.
