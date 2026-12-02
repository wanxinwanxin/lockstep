---
type: Release
cycle: 5.4.2
latest: 5.4.2
lts: false
name: social-auth-app-django-5.4.2
needs:
  - social-auth-core>=4.4.1
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/5.4.2/
released:
  __type: date
  value: 2023-10-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/social-auth-app-django-5.4.3]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    spec: Django 3.2–5.2 (>=3.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=3.2, written when 5.x was the newest
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-6.0]]"
  - declared: Django >=3.2, written when 5.x was the newest
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/social-auth-app-django/5.4.2/
    target: "[[Release/python-3.15]]"
---

social-auth-app-django 5.4.2, latest patch 5.4.2, released 2023-10-17.
