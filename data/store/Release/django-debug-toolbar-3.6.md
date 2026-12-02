---
type: Release
cycle: "3.6"
latest: 3.6.0
lts: false
name: django-debug-toolbar-3.6
needs:
  - sqlparse>=0.2.0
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
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-debug-toolbar/3.6.0/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 3.6, latest patch 3.6.0, released 2022-08-17.
