---
type: Release
cycle: "5.6"
latest: 5.6.0
lts: false
name: social-auth-app-django-5.6
needs:
  - social-auth-core~=4.4
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/5.6.0/
released:
  __type: date
  value: 2025-10-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/social-auth-app-django-5.7]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    spec: Django 5.1–5.2 (>=5.1)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=5.1, written when 5.x was the newest
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/django-6.0]]"
  - declared: Django >=5.1, written when 5.x was the newest
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/social-auth-app-django/5.6.0/
    target: "[[Release/python-3.15]]"
---

social-auth-app-django 5.6, latest patch 5.6.0, released 2025-10-09.
