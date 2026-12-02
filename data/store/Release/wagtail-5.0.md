---
type: Release
breaking: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...)
breaking_source: https://docs.wagtail.org/en/stable/releases/5.0.html#removal-of-deprecated-features
cycle: "5.0"
eol:
  __type: date
  value: 2023-11-01
eol_source: https://endoflife.date/wagtail
latest: 5.0.5
lts: false
name: wagtail-5.0
product: wagtail
registry_source: https://pypi.org/project/wagtail/5.0.5/
released:
  __type: date
  value: 2023-05-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-5.1]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    spec: Django 3.2, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/5.0.5/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/wagtail/5.0.5/
    target: "[[Release/python-3.15]]"
---

Wagtail 5.0, latest patch 5.0.5, released 2023-05-02, end of life 2023-11-01. Breaking release: Wagtail 5.0 removed the module paths deprecated in 3.0 (wagtail.core, wagtail.admin.edit_handlers, ...) (https://docs.wagtail.org/en/stable/releases/5.0.html#removal-of-deprecated-features).
