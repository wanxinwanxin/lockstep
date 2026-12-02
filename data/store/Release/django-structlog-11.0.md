---
type: Release
cycle: "11.0"
latest: 11.0.0
lts: false
name: django-structlog-11.0
needs:
  - asgiref>=3.6.0
  - structlog>=21.4.0
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/11.0.0/
released:
  __type: date
  value: 2026-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-ipware-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-ipware-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-ipware-8.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/11.0.0/
    spec: django-ipware 6.0–8.0 (>=6.0.2)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/11.0.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: django-ipware >=6.0.2, written when 8.x was the newest
    source: https://pypi.org/project/django-structlog/11.0.0/
    target: "[[Release/django-ipware-9.0]]"
---

django-structlog 11.0, latest patch 11.0.0, released 2026-10-24.
