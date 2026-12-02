---
type: Release
cycle: "2.0"
latest: 2.0.0
lts: false
name: django-celery-beat-2.0
needs:
  - python-crontab>=2.3.4
product: django-celery-beat
registry_source: https://pypi.org/project/django-celery-beat/2.0.0/
released:
  __type: date
  value: 2020-02-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-4.4]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-timezone-field-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-timezone-field-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-timezone-field-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-celery-beat-2.1]]"
RELEASE_OF:
  - "[[Product/django-celery-beat]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    spec: Celery 4.0–4.4 (any)
    target: "[[Product/celery]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    spec: Django 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    spec: django-timezone-field 4.0–4.2 (<5.0,>=4.0)
    target: "[[Product/django-timezone-field]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.0]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.1]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.2]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.3]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.4]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.5]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.6]]"
  - declared: Celery any, written when 4.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/celery-5.7]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.0.0/
    target: "[[Release/python-3.9]]"
---

django-celery-beat 2.0, latest patch 2.0.0, released 2020-02-29.
