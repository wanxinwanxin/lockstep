---
type: Release
cycle: "3.8"
latest: 3.8.1
lts: false
name: django-debug-toolbar-3.8
needs:
  - sqlparse>=0.2
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/3.8.1/
released:
  __type: date
  value: 2022-12-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-debug-toolbar-4.0]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/3.8.1/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 3.8, latest patch 3.8.1, released 2022-12-03.
