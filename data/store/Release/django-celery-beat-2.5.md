---
type: Release
cycle: "2.5"
latest: 2.5.0
lts: false
name: django-celery-beat-2.5
needs:
  - backports-zoneinfo; python_version < "3.9"
  - cron-descriptor>=1.2.32
  - python-crontab>=2.3.4
product: django-celery-beat
registry_source: https://pypi.org/project/django-celery-beat/2.5.0/
released:
  __type: date
  value: 2023-03-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/celery-5.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-1.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-1.1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-1.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2020]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/tzdata-2026]]"
NEXT:
  - "[[Release/django-celery-beat-2.6]]"
RELEASE_OF:
  - "[[Product/django-celery-beat]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: Celery 5.2–5.7 (<6.0,>=5.2.3)
    target: "[[Product/celery]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: django-timezone-field 5.0–5.1 (>=5.0)
    target: "[[Product/django-timezone-field]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: importlib-metadata 0–4.13.0 (<5.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    spec: tzdata 2020–2026 (any)
    target: "[[Product/tzdata]]"
UNDECLARED:
  - declared: django-timezone-field >=5.0, written when 5.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-6.0]]"
  - declared: django-timezone-field >=5.0, written when 5.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-6.1]]"
  - declared: django-timezone-field >=5.0, written when 5.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-7.0]]"
  - declared: django-timezone-field >=5.0, written when 5.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-7.1]]"
  - declared: django-timezone-field >=5.0, written when 5.x was the newest
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/django-timezone-field-7.2]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-celery-beat/2.5.0/
    target: "[[Release/python-3.15]]"
---

django-celery-beat 2.5, latest patch 2.5.0, released 2023-03-14.
