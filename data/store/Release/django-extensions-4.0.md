---
type: Release
cycle: "4.0"
latest: "4.0"
lts: false
name: django-extensions-4.0
product: django-extensions
registry_source: https://pypi.org/project/django-extensions/4.0/
released:
  __type: date
  value: 2025-04-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-extensions-4.1]]"
RELEASE_OF:
  - "[[Product/django-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    spec: Django 4.2, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-extensions/4.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.1, 5.2
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-extensions/4.0/
    target: "[[Release/python-3.15]]"
---

django-extensions 4.0, latest patch 4.0, released 2025-04-08.
