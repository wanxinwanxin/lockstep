---
type: Release
cycle: "5.2"
latest: 5.2.2
lts: false
name: django-treebeard-5.2
product: django-treebeard
registry_source: https://pypi.org/project/django-treebeard/5.2.2/
released:
  __type: date
  value: 2026-06-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-treebeard-5.3]]"
RELEASE_OF:
  - "[[Product/django-treebeard]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-treebeard/5.2.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-treebeard/5.2.2/
    target: "[[Release/python-3.15]]"
---

django-treebeard 5.2, latest patch 5.2.2, released 2026-06-02.
