---
type: Release
cycle: "7.4"
eol:
  __type: date
  value: 2027-11-02
eol_source: https://endoflife.date/wagtail
latest: 7.4.4
lts: true
name: wagtail-7.4
product: wagtail
registry_source: https://pypi.org/project/wagtail/7.4.4/
released:
  __type: date
  value: 2026-05-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/wagtail-8.0]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/7.4.4/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/wagtail/7.4.4/
    target: "[[Release/python-3.15]]"
---

Wagtail 7.4 (LTS), latest patch 7.4.4, released 2026-05-04, end of life 2027-11-02.
