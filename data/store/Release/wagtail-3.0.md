---
type: Release
breaking: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change
breaking_source: https://docs.wagtail.org/en/stable/releases/3.0.html
cycle: "3.0"
eol:
  __type: date
  value: 2022-11-01
eol_source: https://endoflife.date/wagtail
latest: 3.0.3
lts: false
name: wagtail-3.0
product: wagtail
registry_source: https://pypi.org/project/wagtail/3.0.3/
released:
  __type: date
  value: 2022-05-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-4.0]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Django 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.15]]"
---

Wagtail 3.0, latest patch 3.0.3, released 2022-05-16, end of life 2022-11-01. Breaking release: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change (https://docs.wagtail.org/en/stable/releases/3.0.html).
