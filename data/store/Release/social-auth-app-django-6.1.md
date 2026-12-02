---
type: Release
cycle: "6.1"
latest: 6.1.0
lts: false
name: social-auth-app-django-6.1
needs:
  - asgiref>=3.8.1
  - social-auth-core<6.0.0,>=5.2.0
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/6.1.0/
released:
  __type: date
  value: 2026-09-30
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/social-auth-app-django-7.0]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/social-auth-app-django/6.1.0/
    target: "[[Release/python-3.15]]"
---

social-auth-app-django 6.1, latest patch 6.1.0, released 2026-09-30.
