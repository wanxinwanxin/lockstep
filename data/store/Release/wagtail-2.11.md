---
type: Release
cycle: "2.11"
latest: 2.11.9
lts: false
name: wagtail-2.11
product: wagtail
registry_source: https://pypi.org/project/wagtail/2.11.9/
released:
  __type: date
  value: 2020-11-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/wagtail-2.12]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.11.9/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/wagtail/2.11.9/
    target: "[[Release/python-3.9]]"
---

Wagtail 2.11, latest patch 2.11.9, released 2020-11-03.
