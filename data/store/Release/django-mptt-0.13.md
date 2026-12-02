---
type: Release
cycle: "0.13"
latest: 0.13.4
lts: false
name: django-mptt-0.13
product: django-mptt
registry_source: https://pypi.org/project/django-mptt/0.13.4/
released:
  __type: date
  value: 2021-08-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-mptt-0.14]]"
RELEASE_OF:
  - "[[Product/django-mptt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    spec: Django 2.2, 3.0, 3.1, 3.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.13.4/
    spec: django-js-asset 0.1–1.2 (any)
    target: "[[Product/django-js-asset]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.13.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-6.1]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-2.0]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-2.1]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-2.2]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-3.0]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-3.1]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-4.0]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-4.1]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-4.2]]"
  - declared: django-js-asset any, written when 1.x was the newest
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/django-js-asset-5.0]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-mptt/0.13.4/
    target: "[[Release/python-3.15]]"
---

django-mptt 0.13, latest patch 0.13.4, released 2021-08-20.
