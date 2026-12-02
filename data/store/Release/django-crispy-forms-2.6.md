---
type: Release
cycle: "2.6"
latest: "2.6"
lts: false
name: django-crispy-forms-2.6
product: django-crispy-forms
registry_source: https://pypi.org/project/django-crispy-forms/2.6/
released:
  __type: date
  value: 2026-03-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-crispy-forms-2.7]]"
RELEASE_OF:
  - "[[Product/django-crispy-forms]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.6/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-crispy-forms/2.6/
    target: "[[Release/python-3.15]]"
---

django-crispy-forms 2.6, latest patch 2.6, released 2026-03-01.
