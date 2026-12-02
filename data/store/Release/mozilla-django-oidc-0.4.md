---
type: Release
cycle: "0.4"
latest: 0.4.2
lts: false
name: mozilla-django-oidc-0.4
product: mozilla-django-oidc
registry_source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
released:
  __type: date
  value: 2017-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/mozilla-django-oidc-0.5]]"
RELEASE_OF:
  - "[[Product/mozilla-django-oidc]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    spec: cryptography none (<1.9)
    target: "[[Product/cryptography]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    spec: Django 1.8, 1.10, 1.11
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    spec: Requests 2.20–2.34 (any)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-2.0]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-2.1]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-2.2]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.10, 1.11
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/mozilla-django-oidc/0.4.2/
    target: "[[Release/python-3.9]]"
---

mozilla-django-oidc 0.4, latest patch 0.4.2, released 2017-10-24.
