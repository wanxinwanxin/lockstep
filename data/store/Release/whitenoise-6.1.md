---
type: Release
cycle: "6.1"
latest: 6.1.0
lts: false
name: whitenoise-6.1
product: whitenoise
registry_source: https://pypi.org/project/whitenoise/6.1.0/
released:
  __type: date
  value: 2022-05-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/whitenoise-6.2]]"
RELEASE_OF:
  - "[[Product/whitenoise]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    spec: Django 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/6.1.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

WhiteNoise 6.1, latest patch 6.1.0, released 2022-05-10.
