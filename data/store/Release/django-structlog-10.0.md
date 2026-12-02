---
type: Release
cycle: "10.0"
latest: 10.0.0
lts: false
name: django-structlog-10.0
needs:
  - asgiref>=3.6.0
  - structlog>=21.4.0
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/10.0.0/
released:
  __type: date
  value: 2025-10-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-ipware-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-ipware-7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-structlog-10.1]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/10.0.0/
    spec: django-ipware 6.0–7.0 (>=6.0.2)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/10.0.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-6.1]]"
  - declared: django-ipware >=6.0.2, written when 7.x was the newest
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-ipware-8.0]]"
  - declared: django-ipware >=6.0.2, written when 7.x was the newest
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/django-ipware-9.0]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-structlog/10.0.0/
    target: "[[Release/python-3.15]]"
---

django-structlog 10.0, latest patch 10.0.0, released 2025-10-22.
