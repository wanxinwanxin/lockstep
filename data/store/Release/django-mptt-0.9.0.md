---
type: Release
cycle: 0.9.0
latest: 0.9.0
lts: false
name: django-mptt-0.9.0
product: django-mptt
registry_source: https://pypi.org/project/django-mptt/0.9.0/
released:
  __type: date
  value: 2017-12-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-0.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/django-mptt-0.9.1]]"
RELEASE_OF:
  - "[[Product/django-mptt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.9.0/
    spec: Django 1.8, 1.11, 2.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-mptt/0.9.0/
    spec: django-js-asset 0.1 (any)
    target: "[[Product/django-js-asset]]"
  - evidence: classifier
    source: https://pypi.org/project/django-mptt/0.9.0/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.11, 2.0
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-6.1]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-1.0]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-1.1]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-1.2]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-2.0]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-2.1]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-2.2]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-3.0]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-3.1]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-4.0]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-4.1]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-4.2]]"
  - declared: django-js-asset any, written when 0.x was the newest
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/django-js-asset-5.0]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-mptt/0.9.0/
    target: "[[Release/python-3.9]]"
---

django-mptt 0.9.0, latest patch 0.9.0, released 2017-12-09.
