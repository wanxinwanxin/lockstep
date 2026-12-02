---
type: Release
cycle: "7.0"
latest: 7.0.1
lts: false
name: django-ipware-7.0
needs:
  - python-ipware>=2.0.3
product: django-ipware
registry_source: https://pypi.org/project/django-ipware/7.0.1/
released:
  __type: date
  value: 2024-04-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-ipware-8.0]]"
RELEASE_OF:
  - "[[Product/django-ipware]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-ipware/7.0.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-ipware/7.0.1/
    target: "[[Release/python-3.15]]"
---

django-ipware 7.0, latest patch 7.0.1, released 2024-04-19.
