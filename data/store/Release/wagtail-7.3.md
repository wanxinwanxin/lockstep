---
type: Release
cycle: "7.3"
eol:
  __type: date
  value: 2026-08-25
eol_source: https://endoflife.date/wagtail
latest: 7.3.4
lts: false
name: wagtail-7.3
product: wagtail
registry_source: https://pypi.org/project/wagtail/7.3.4/
released:
  __type: date
  value: 2026-02-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/wagtail-7.4]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    spec: Django 4.2, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.3.4/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.2, 6.0
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/wagtail/7.3.4/
    target: "[[Release/python-3.15]]"
---

Wagtail 7.3, latest patch 7.3.4, released 2026-02-02, end of life 2026-08-25.
