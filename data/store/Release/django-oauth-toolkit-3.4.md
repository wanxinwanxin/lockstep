---
type: Release
cycle: "3.4"
latest: 3.4.1
lts: false
name: django-oauth-toolkit-3.4
needs:
  - jwcrypto>=1.5.0
  - oauthlib>=3.3.0
product: django-oauth-toolkit
registry_source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
released:
  __type: date
  value: 2026-07-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/requests-2.34]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-1.26.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-1.26.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/urllib3-2.8]]"
RELEASE_OF:
  - "[[Product/django-oauth-toolkit]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    spec: Requests 2.20–2.34 (>=2.13.0)
    target: "[[Product/requests]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    spec: urllib3 1.26.9–2.8 (>=1.26)
    target: "[[Product/urllib3]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-oauth-toolkit/3.4.1/
    target: "[[Release/python-3.15]]"
---

django-oauth-toolkit 3.4, latest patch 3.4.1, released 2026-07-24.
