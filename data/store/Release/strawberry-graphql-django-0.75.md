---
type: Release
cycle: "0.75"
latest: 0.75.3
lts: false
name: strawberry-graphql-django-0.75
needs:
  - asgiref>=3.8
  - strawberry-graphql>=0.288.0
product: strawberry-graphql-django
registry_source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
released:
  __type: date
  value: 2026-01-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/strawberry-graphql-django-0.76]]"
RELEASE_OF:
  - "[[Product/strawberry-graphql-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/strawberry-graphql-django/0.75.3/
    target: "[[Release/python-3.15]]"
---

strawberry-graphql-django 0.75, latest patch 0.75.3, released 2026-01-27.
