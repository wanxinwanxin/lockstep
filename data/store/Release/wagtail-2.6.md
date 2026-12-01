---
type: Release
cycle: "2.6"
latest: 2.6.3
lts: false
name: wagtail-2.6
product: wagtail
registry_source: https://pypi.org/project/wagtail/2.6.3/
released:
  __type: date
  value: 2019-08-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/wagtail-2.7]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    spec: Django 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/2.6.3/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/wagtail/2.6.3/
    target: "[[Release/python-3.9]]"
---

Wagtail 2.6, latest patch 2.6.3, released 2019-08-01.
