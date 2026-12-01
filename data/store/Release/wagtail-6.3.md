---
type: Release
cycle: "6.3"
eol:
  __type: date
  value: 2026-05-01
eol_source: https://endoflife.date/wagtail
latest: 6.3.8
lts: true
name: wagtail-6.3
product: wagtail
registry_source: https://pypi.org/project/wagtail/6.3.8/
released:
  __type: date
  value: 2024-11-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-6.4]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.3.8/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/django-5.2]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/wagtail/6.3.8/
    target: "[[Release/python-3.15]]"
---

Wagtail 6.3 (LTS), latest patch 6.3.8, released 2024-11-01, end of life 2026-05-01.
