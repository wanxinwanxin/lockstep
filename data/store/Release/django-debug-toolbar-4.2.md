---
type: Release
cycle: "4.2"
latest: 4.2.0
lts: false
name: django-debug-toolbar-4.2
needs:
  - sqlparse>=0.2
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/4.2.0/
released:
  __type: date
  value: 2023-08-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-debug-toolbar-4.3]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-debug-toolbar/4.2.0/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 4.2, latest patch 4.2.0, released 2023-08-11.
