---
type: Release
cycle: "8.0"
eol:
  __type: date
  value: 2027-02-02
eol_source: https://endoflife.date/wagtail
latest: 8.0.1
lts: false
name: wagtail-8.0
product: wagtail
registry_source: https://pypi.org/project/wagtail/8.0.1/
released:
  __type: date
  value: 2026-08-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/wagtail-8.1]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/8.0.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/wagtail/8.0.1/
    target: "[[Release/python-3.15]]"
---

Wagtail 8.0, latest patch 8.0.1, released 2026-08-25, end of life 2027-02-02.
