---
type: Release
breaking: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package)
breaking_source: https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app
cycle: "6.0"
eol:
  __type: date
  value: 2024-08-01
eol_source: https://endoflife.date/wagtail
latest: 6.0.6
lts: false
name: wagtail-6.0
product: wagtail
registry_source: https://pypi.org/project/wagtail/6.0.6/
released:
  __type: date
  value: 2024-02-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/wagtail-6.1]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Django 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.1]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.2]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.15]]"
---

Wagtail 6.0, latest patch 6.0.6, released 2024-02-07, end of life 2024-08-01. Breaking release: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package) (https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app).
