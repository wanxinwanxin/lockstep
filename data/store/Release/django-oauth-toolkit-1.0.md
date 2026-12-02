---
type: Release
cycle: "1.0"
latest: 1.0.0
lts: false
name: django-oauth-toolkit-1.0
needs:
  - oauthlib>=2.0.1
product: django-oauth-toolkit
registry_source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
released:
  __type: date
  value: 2017-06-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/django-oauth-toolkit-1.1]]"
RELEASE_OF:
  - "[[Product/django-oauth-toolkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    spec: Django 1.10, 1.11
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    spec: Requests 2.20–2.34 (>=2.13.0)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-2.0]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.10, 1.11
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/django-oauth-toolkit/1.0.0/
    target: "[[Release/python-3.9]]"
---

django-oauth-toolkit 1.0, latest patch 1.0.0, released 2017-06-07.
