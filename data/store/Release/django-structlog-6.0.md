---
type: Release
cycle: "6.0"
latest: 6.0.1
lts: false
name: django-structlog-6.0
needs:
  - asgiref>=3.6.0
  - structlog>=21.4.0
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/6.0.1/
released:
  __type: date
  value: 2023-10-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-3.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-3.0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-3.0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-5.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-ipware-5.0.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-structlog-7.0]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/6.0.1/
    spec: django-ipware 1.1–5.0.2 (<6)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/6.0.1/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-structlog/6.0.1/
    target: "[[Release/python-3.15]]"
---

django-structlog 6.0, latest patch 6.0.1, released 2023-10-03.
