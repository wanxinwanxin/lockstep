---
type: Release
cycle: "0.92"
latest: 0.92.3
lts: false
name: strawberry-graphql-django-0.92
needs:
  - asgiref>=3.8
  - strawberry-graphql>=0.328.0
product: strawberry-graphql-django
registry_source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
released:
  __type: date
  value: 2026-10-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/strawberry-graphql-django-0.93]]"
RELEASE_OF:
  - "[[Product/strawberry-graphql-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/strawberry-graphql-django/0.92.3/
    target: "[[Release/python-3.15]]"
---

strawberry-graphql-django 0.92, latest patch 0.92.3, released 2026-10-01.
