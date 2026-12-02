---
type: Release
cycle: "4.1"
latest: 4.1.1
lts: false
name: django-structlog-4.1
needs:
  - structlog>=21.4.0
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/4.1.1/
released:
  __type: date
  value: 2023-02-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-3.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-3.0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-3.0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-structlog-5.0]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/4.1.1/
    spec: django-ipware 1.1–4.0 (any)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/4.1.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-6.1]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-5.0.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-5.0.2]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-6.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-7.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-8.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/django-ipware-9.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-structlog/4.1.1/
    target: "[[Release/python-3.15]]"
---

django-structlog 4.1, latest patch 4.1.1, released 2023-02-06.
