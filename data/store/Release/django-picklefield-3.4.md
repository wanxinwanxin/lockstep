---
type: Release
cycle: "3.4"
latest: 3.4.0
lts: false
name: django-picklefield-3.4
product: django-picklefield
registry_source: https://pypi.org/project/django-picklefield/3.4.0/
released:
  __type: date
  value: 2025-11-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.14]]"
RELEASE_OF:
  - "[[Product/django-picklefield]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-picklefield/3.4.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-picklefield/3.4.0/
    target: "[[Release/python-3.15]]"
---

django-picklefield 3.4, latest patch 3.4.0, released 2025-11-27.
