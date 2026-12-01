---
type: Release
cycle: "4.1"
eol:
  __type: date
  value: 2024-02-01
eol_source: https://endoflife.date/wagtail
latest: 4.1.9
lts: true
name: wagtail-4.1
product: wagtail
registry_source: https://pypi.org/project/wagtail/4.1.9/
released:
  __type: date
  value: 2022-11-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-4.2]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/4.1.9/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/4.1.9/
    target: "[[Release/python-3.15]]"
---

Wagtail 4.1 (LTS), latest patch 4.1.9, released 2022-11-01, end of life 2024-02-01.
