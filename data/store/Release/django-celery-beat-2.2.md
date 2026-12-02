---
type: Release
cycle: "2.2"
latest: 2.2.1
lts: false
name: django-celery-beat-2.2
needs:
  - python-crontab>=2.3.4
product: django-celery-beat
registry_source: https://pypi.org/project/django-celery-beat/2.2.1/
released:
  __type: date
  value: 2021-01-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/celery-5.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-timezone-field-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-timezone-field-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-celery-beat-2.3]]"
RELEASE_OF:
  - "[[Product/django-celery-beat]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    spec: Celery 5.0–5.7 (<6.0,>=5.0)
    target: "[[Product/celery]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    spec: django-timezone-field 4.1–4.2 (<5.0,>=4.1.0)
    target: "[[Product/django-timezone-field]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/django-3.2]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-celery-beat/2.2.1/
    target: "[[Release/python-3.9]]"
---

django-celery-beat 2.2, latest patch 2.2.1, released 2021-01-19.
