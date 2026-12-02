---
type: Release
cycle: "5.4"
latest: 5.4.3
lts: false
name: django-silk-5.4
needs:
  - gprof2dot>=2017.09.19
product: django-silk
registry_source: https://pypi.org/project/django-silk/5.4.3/
released:
  __type: date
  value: 2025-06-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-silk-5.5]]"
RELEASE_OF:
  - "[[Product/django-silk]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    spec: Django 4.2, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.4.3/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-silk/5.4.3/
    target: "[[Release/python-3.15]]"
---

django-silk 5.4, latest patch 5.4.3, released 2025-06-01.
