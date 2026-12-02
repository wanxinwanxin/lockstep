---
type: Release
cycle: 4.3.7
latest: 4.3.7
lts: false
name: django-import-export-4.3.7
needs:
  - diff-match-patch==20241021
  - tablib>=3.7.0
product: django-import-export
registry_source: https://pypi.org/project/django-import-export/4.3.7/
released:
  __type: date
  value: 2024-11-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-import-export-4.3.14]]"
RELEASE_OF:
  - "[[Product/django-import-export]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-import-export/4.3.7/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-import-export/4.3.7/
    target: "[[Release/python-3.15]]"
---

django-import-export 4.3.7, latest patch 4.3.7, released 2024-11-19.
