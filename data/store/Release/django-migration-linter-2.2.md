---
type: Release
cycle: "2.2"
latest: 2.2.2
lts: false
name: django-migration-linter-2.2
needs:
  - appdirs>=1.4.3
  - enum34>=1.1.6; python_version < "3.4"
product: django-migration-linter
registry_source: https://pypi.org/project/django-migration-linter/2.2.2/
released:
  __type: date
  value: 2020-05-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/django-migration-linter-2.3]]"
RELEASE_OF:
  - "[[Product/django-migration-linter]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    spec: Django 1.11, 2.0, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    spec: six 1.14–1.17 (>=1.14.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-migration-linter/2.2.2/
    target: "[[Release/python-3.9]]"
---

django-migration-linter 2.2, latest patch 2.2.2, released 2020-05-11.
