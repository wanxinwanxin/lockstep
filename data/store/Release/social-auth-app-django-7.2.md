---
type: Release
cycle: "7.2"
latest: 7.2.0
lts: false
name: social-auth-app-django-7.2
needs:
  - asgiref>=3.8.1
  - social-auth-core<7.0.0,>=6.2.0
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/7.2.0/
released:
  __type: date
  value: 2026-10-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/social-auth-app-django-8.0]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/7.2.0/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
---

social-auth-app-django 7.2, latest patch 7.2.0, released 2026-10-20.
