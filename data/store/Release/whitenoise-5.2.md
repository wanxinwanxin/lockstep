---
type: Release
cycle: "5.2"
latest: 5.2.0
lts: false
name: whitenoise-5.2
product: whitenoise
registry_source: https://pypi.org/project/whitenoise/5.2.0/
released:
  __type: date
  value: 2020-08-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/whitenoise-5.3]]"
RELEASE_OF:
  - "[[Product/whitenoise]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    spec: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.2.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

WhiteNoise 5.2, latest patch 5.2.0, released 2020-08-04.
