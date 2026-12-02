---
type: Release
cycle: "7.0"
latest: 7.0.0
lts: false
name: django-migration-linter-7.0
needs:
  - appdirs>=1.4.3
product: django-migration-linter
registry_source: https://pypi.org/project/django-migration-linter/7.0.0/
released:
  __type: date
  value: 2026-11-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-migration-linter]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-migration-linter/7.0.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

django-migration-linter 7.0, latest patch 7.0.0, released 2026-11-15.
