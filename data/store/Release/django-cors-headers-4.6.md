---
type: Release
cycle: "4.6"
latest: 4.6.0
lts: false
name: django-cors-headers-4.6
needs:
  - asgiref>=3.6
product: django-cors-headers
registry_source: https://pypi.org/project/django-cors-headers/4.6.0/
released:
  __type: date
  value: 2024-10-29
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-cors-headers-4.7]]"
RELEASE_OF:
  - "[[Product/django-cors-headers]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-cors-headers/4.6.0/
    target: "[[Release/python-3.15]]"
---

django-cors-headers 4.6, latest patch 4.6.0, released 2024-10-29.
