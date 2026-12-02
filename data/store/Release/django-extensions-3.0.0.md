---
type: Release
cycle: 3.0.0
latest: 3.0.0
lts: false
name: django-extensions-3.0.0
needs:
  - typing; python_version < "3.5"
product: django-extensions
registry_source: https://pypi.org/project/django-extensions/3.0.0/
released:
  __type: date
  value: 2020-06-29
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/django-extensions-3.0.9]]"
RELEASE_OF:
  - "[[Product/django-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    spec: Django 1.11, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/3.0.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-extensions/3.0.0/
    spec: six 1.11–1.17 (>=1.2)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-extensions/3.0.0/
    target: "[[Release/python-3.9]]"
---

django-extensions 3.0.0, latest patch 3.0.0, released 2020-06-29.
