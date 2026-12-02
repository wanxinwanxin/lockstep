---
type: Release
cycle: "5.5"
latest: 5.5.2
lts: false
name: django-silk-5.5
needs:
  - gprof2dot>=2017.09.19
product: django-silk
registry_source: https://pypi.org/project/django-silk/5.5.2/
released:
  __type: date
  value: 2026-03-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/django-silk-5.6]]"
RELEASE_OF:
  - "[[Product/django-silk]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    spec: Django 4.2, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.5.2/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-silk/5.5.2/
    target: "[[Release/django-6.1]]"
---

django-silk 5.5, latest patch 5.5.2, released 2026-03-08.
