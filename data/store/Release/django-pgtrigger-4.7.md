---
type: Release
cycle: "4.7"
latest: 4.7.0
lts: false
name: django-pgtrigger-4.7
product: django-pgtrigger
registry_source: https://pypi.org/project/django-pgtrigger/4.7.0/
released:
  __type: date
  value: 2023-06-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-pgtrigger-4.8]]"
RELEASE_OF:
  - "[[Product/django-pgtrigger]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    spec: importlib-metadata 4.8.3–6.11.0 (>=4)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/django-6.1]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=4, written when 6.x was the newest
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-pgtrigger/4.7.0/
    target: "[[Release/python-3.15]]"
---

django-pgtrigger 4.7, latest patch 4.7.0, released 2023-06-08.
