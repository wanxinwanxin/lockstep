---
type: Release
cycle: "5.1"
latest: 5.1.0
lts: false
name: whitenoise-5.1
product: whitenoise
registry_source: https://pypi.org/project/whitenoise/5.1.0/
released:
  __type: date
  value: 2020-05-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/whitenoise-5.2]]"
RELEASE_OF:
  - "[[Product/whitenoise]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    spec: Django 1.11, 2.0, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/whitenoise/5.1.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
---

WhiteNoise 5.1, latest patch 5.1.0, released 2020-05-20.
