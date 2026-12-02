---
type: Release
cycle: "4.4"
latest: 4.4.6
lts: false
name: django-debug-toolbar-4.4
needs:
  - sqlparse>=0.2
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/4.4.6/
released:
  __type: date
  value: 2024-05-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-debug-toolbar-5.0]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    spec: Django 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-5.1]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-debug-toolbar/4.4.6/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 4.4, latest patch 4.4.6, released 2024-05-27.
