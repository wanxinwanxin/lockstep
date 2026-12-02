---
type: Release
cycle: "6.2"
latest: 6.2.0
lts: false
name: django-debug-toolbar-6.2
needs:
  - sqlparse>=0.2
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/6.2.0/
released:
  __type: date
  value: 2026-01-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-debug-toolbar-6.3]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    spec: Django 4.2, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-debug-toolbar/6.2.0/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 6.2, latest patch 6.2.0, released 2026-01-20.
