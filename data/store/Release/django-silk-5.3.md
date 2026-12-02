---
type: Release
cycle: "5.3"
latest: 5.3.2
lts: false
name: django-silk-5.3
needs:
  - gprof2dot>=2017.09.19
product: django-silk
registry_source: https://pypi.org/project/django-silk/5.3.2/
released:
  __type: date
  value: 2024-11-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-silk-5.4]]"
RELEASE_OF:
  - "[[Product/django-silk]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-silk/5.3.2/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-silk/5.3.2/
    target: "[[Release/python-3.15]]"
---

django-silk 5.3, latest patch 5.3.2, released 2024-11-03.
