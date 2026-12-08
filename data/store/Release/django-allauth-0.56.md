---
type: Release
breaking: django-allauth 0.56 requires allauth.account.middleware.AccountMiddleware in MIDDLEWARE
breaking_source: https://github.com/pennersr/django-allauth/blob/main/docs/release-notes/2023.rst
cycle: "0.56"
latest: 0.56.1
lts: false
name: django-allauth-0.56
product: django-allauth
registry_source: https://pypi.org/project/django-allauth/0.56.1/
released:
  __type: date
  value: 2023-09-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-allauth-0.57]]"
RELEASE_OF:
  - "[[Product/django-allauth]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-allauth/0.56.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-allauth/0.56.1/
    target: "[[Release/python-3.15]]"
---

django-allauth 0.56, latest patch 0.56.1, released 2023-09-08. Breaking release: django-allauth 0.56 requires allauth.account.middleware.AccountMiddleware in MIDDLEWARE (https://github.com/pennersr/django-allauth/blob/main/docs/release-notes/2023.rst).
