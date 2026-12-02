---
type: Release
cycle: "2.0"
latest: 2.0.0
lts: false
name: mozilla-django-oidc-2.0
product: mozilla-django-oidc
registry_source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
released:
  __type: date
  value: 2021-07-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-2.3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-2.9.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-3.2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-3.4.8]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/mozilla-django-oidc-3.0]]"
RELEASE_OF:
  - "[[Product/mozilla-django-oidc]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    spec: cryptography 2.3.1–3.4.8 (any)
    target: "[[Product/cryptography]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    spec: Django 2.2, 3.0, 3.1, 3.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    spec: Requests 2.20–2.34 (any)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-35]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-36]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-37]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-38]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-39]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-40]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-41]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-42]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-43]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-44]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-45]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-46]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-47]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-48]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-49]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-50]]"
  - declared: cryptography any, written when 3.x was the newest
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/cryptography-51]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/mozilla-django-oidc/2.0.0/
    target: "[[Release/python-3.15]]"
---

mozilla-django-oidc 2.0, latest patch 2.0.0, released 2021-07-27.
