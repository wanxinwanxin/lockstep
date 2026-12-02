---
type: Release
cycle: "1.1"
latest: 1.1.1
lts: false
name: django-celery-beat-1.1
product: django-celery-beat
registry_source: https://pypi.org/project/django-celery-beat/1.1.1/
released:
  __type: date
  value: 2017-10-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/celery-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/celery-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/celery-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/celery-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/celery-4.4]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-2.0]]"
NEXT:
  - "[[Release/django-celery-beat-1.2]]"
RELEASE_OF:
  - "[[Product/django-celery-beat]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    spec: Celery 4.0–4.4 (<5.0,>=4.0)
    target: "[[Product/celery]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    spec: Python none
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.6]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/django-celery-beat/1.1.1/
    target: "[[Release/python-3.9]]"
---

django-celery-beat 1.1, latest patch 1.1.1, released 2017-10-30.
