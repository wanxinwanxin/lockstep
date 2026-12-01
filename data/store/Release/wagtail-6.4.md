---
type: Release
cycle: "6.4"
eol:
  __type: date
  value: 2025-08-04
eol_source: https://endoflife.date/wagtail
latest: 6.4.2
lts: false
name: wagtail-6.4
product: wagtail
registry_source: https://pypi.org/project/wagtail/6.4.2/
released:
  __type: date
  value: 2025-02-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-7.0]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.4.2/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/django-5.2]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/wagtail/6.4.2/
    target: "[[Release/python-3.15]]"
---

Wagtail 6.4, latest patch 6.4.2, released 2025-02-03, end of life 2025-08-04.
