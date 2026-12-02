---
type: Release
cycle: "6.0"
latest: 6.0.1
lts: false
name: social-auth-app-django-6.0
needs:
  - asgiref>=3.8.1
  - social-auth-core<6.0.0,>=5.0.0
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/6.0.1/
released:
  __type: date
  value: 2026-06-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/social-auth-app-django-6.1]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/social-auth-app-django/6.0.1/
    target: "[[Release/python-3.15]]"
---

social-auth-app-django 6.0, latest patch 6.0.1, released 2026-06-23.
