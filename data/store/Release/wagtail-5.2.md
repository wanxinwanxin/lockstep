---
type: Release
cycle: "5.2"
eol:
  __type: date
  value: 2025-05-06
eol_source: https://endoflife.date/wagtail
latest: 5.2.8
lts: true
name: wagtail-5.2
product: wagtail
registry_source: https://pypi.org/project/wagtail/5.2.8/
released:
  __type: date
  value: 2023-11-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-6.0]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    spec: Django 3.2, 4.1, 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.2.8/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.2.8/
    target: "[[Release/python-3.15]]"
---

Wagtail 5.2 (LTS), latest patch 5.2.8, released 2023-11-01, end of life 2025-05-06.
