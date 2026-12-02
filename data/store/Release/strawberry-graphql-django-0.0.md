---
type: Release
cycle: "0.0"
latest: 0.0.6
lts: false
name: strawberry-graphql-django-0.0
needs:
  - strawberry-graphql>=0.42
product: strawberry-graphql-django
registry_source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
released:
  __type: date
  value: 2020-10-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/strawberry-graphql-django-0.1]]"
RELEASE_OF:
  - "[[Product/strawberry-graphql-django]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    spec: Django 3.1–3.2 (<4.0,>=3.1)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    spec: Python 3.7–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9
    source: https://pypi.org/project/strawberry-graphql-django/0.0.6/
    target: "[[Release/python-3.15]]"
---

strawberry-graphql-django 0.0, latest patch 0.0.6, released 2020-10-30.
