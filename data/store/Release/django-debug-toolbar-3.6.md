---
type: Release
cycle: "3.6"
latest: 3.6.0
lts: false
name: django-debug-toolbar-3.6
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/3.6.0/
released:
  __type: date
  value: 2022-08-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-debug-toolbar-3.7]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
---

django-debug-toolbar 3.6, latest patch 3.6.0, released 2022-08-17.
