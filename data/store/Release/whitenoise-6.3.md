---
type: Release
cycle: "6.3"
latest: 6.3.0
lts: false
name: whitenoise-6.3
product: whitenoise
registry_source: https://pypi.org/project/whitenoise/6.3.0/
released:
  __type: date
  value: 2023-01-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/whitenoise-6.4]]"
RELEASE_OF:
  - "[[Product/whitenoise]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.3.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
---

WhiteNoise 6.3, latest patch 6.3.0, released 2023-01-03.
