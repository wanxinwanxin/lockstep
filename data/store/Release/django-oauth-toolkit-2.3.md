---
type: Release
cycle: "2.3"
latest: 2.3.0
lts: false
name: django-oauth-toolkit-2.3
needs:
  - jwcrypto>=0.8.0
  - oauthlib>=3.1.0
product: django-oauth-toolkit
registry_source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
released:
  __type: date
  value: 2023-05-31
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/django-oauth-toolkit-2.4]]"
RELEASE_OF:
  - "[[Product/django-oauth-toolkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    spec: Django 2.2, 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    spec: Requests 2.20–2.34 (>=2.13.0)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: Django 2.2, 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-oauth-toolkit/2.3.0/
    target: "[[Release/python-3.15]]"
---

django-oauth-toolkit 2.3, latest patch 2.3.0, released 2023-05-31.
