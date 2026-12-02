---
type: Release
cycle: "5.1"
latest: 5.1.0
lts: false
name: social-auth-app-django-5.1
needs:
  - social-auth-core>=4.1.0
product: social-auth-app-django
registry_source: https://pypi.org/project/social-auth-app-django/5.1.0/
released:
  __type: date
  value: 2023-03-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/social-auth-app-django-5.2]]"
RELEASE_OF:
  - "[[Product/social-auth-app-django]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/social-auth-app-django/5.1.0/
    target: "[[Release/python-3.15]]"
---

social-auth-app-django 5.1, latest patch 5.1.0, released 2023-03-15.
