---
type: Release
cycle: "1.5"
latest: 1.5.0
lts: false
name: django-oauth-toolkit-1.5
needs:
  - jwcrypto>=0.8.0
  - oauthlib>=3.1.0
product: django-oauth-toolkit
registry_source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
released:
  __type: date
  value: 2021-03-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/requests-2.34]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/django-oauth-toolkit-1.6]]"
RELEASE_OF:
  - "[[Product/django-oauth-toolkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    spec: Requests 2.20–2.34 (>=2.13.0)
    target: "[[Product/requests]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    spec: six 1.11–1.17 (any)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-oauth-toolkit/1.5.0/
    target: "[[Release/python-3.15]]"
---

django-oauth-toolkit 1.5, latest patch 1.5.0, released 2021-03-22.
