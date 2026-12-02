---
type: Release
cycle: "2.5"
latest: 2.5.1
lts: false
name: django-pgtrigger-2.5
needs:
  - django-pgconnection>=1.0.1
product: django-pgtrigger
registry_source: https://pypi.org/project/django-pgtrigger/2.5.1/
released:
  __type: date
  value: 2022-07-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-pgtrigger-3.1]]"
RELEASE_OF:
  - "[[Product/django-pgtrigger]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    spec: Django 2.0–4.2 (>=2)
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    spec: importlib-metadata 4.8.3–4.13.0 (>=4)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=2, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-5.0]]"
  - declared: Django >=2, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-5.1]]"
  - declared: Django >=2, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-5.2]]"
  - declared: Django >=2, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-6.0]]"
  - declared: Django >=2, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/django-6.1]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-5]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=4, written when 4.x was the newest
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-pgtrigger/2.5.1/
    target: "[[Release/python-3.15]]"
---

django-pgtrigger 2.5, latest patch 2.5.1, released 2022-07-30.
