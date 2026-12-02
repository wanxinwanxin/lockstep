---
type: Release
cycle: "6.0"
latest: 6.0.0
lts: false
name: django-migration-linter-6.0
needs:
  - appdirs>=1.4.3
  - toml>=0.10.2
product: django-migration-linter
registry_source: https://pypi.org/project/django-migration-linter/6.0.0/
released:
  __type: date
  value: 2026-01-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-migration-linter-7.0]]"
RELEASE_OF:
  - "[[Product/django-migration-linter]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    spec: Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-migration-linter/6.0.0/
    target: "[[Release/python-3.15]]"
---

django-migration-linter 6.0, latest patch 6.0.0, released 2026-01-04.
