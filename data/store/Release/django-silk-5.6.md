---
type: Release
cycle: "5.6"
latest: 5.6.0
lts: false
name: django-silk-5.6
needs:
  - gprof2dot>=2017.09.19
product: django-silk
registry_source: https://pypi.org/project/django-silk/5.6.0/
released:
  __type: date
  value: 2026-09-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-silk]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.6.0/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

django-silk 5.6, latest patch 5.6.0, released 2026-09-12.
