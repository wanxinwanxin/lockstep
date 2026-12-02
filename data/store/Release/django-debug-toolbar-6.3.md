---
type: Release
cycle: "6.3"
latest: 6.3.0
lts: false
name: django-debug-toolbar-6.3
needs:
  - sqlparse>=0.2
product: django-debug-toolbar
registry_source: https://pypi.org/project/django-debug-toolbar/6.3.0/
released:
  __type: date
  value: 2026-04-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-debug-toolbar-7.0]]"
RELEASE_OF:
  - "[[Product/django-debug-toolbar]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    spec: Django 4.2, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-debug-toolbar/6.3.0/
    target: "[[Release/python-3.15]]"
---

django-debug-toolbar 6.3, latest patch 6.3.0, released 2026-04-02.
