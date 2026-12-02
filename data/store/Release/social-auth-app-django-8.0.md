---
type: Release
cycle: "8.0"
latest: 8.0.0
lts: false
name: social-auth-app-django-8.0
needs:
  - asgiref>=3.8.1
  - social-auth-core<8.0.0,>=7.0.0
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/8.0.0/
released:
  __type: date
  value: 2026-11-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    target: "[[Release/python-3.15]]"
NEXT:
  - "[[Release/social-auth-app-django-8.1]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/8.0.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

social-auth-app-django 8.0, latest patch 8.0.0, released 2026-11-09.
