---
type: Release
cycle: "3.0"
latest: 3.0.1
lts: false
name: django-structlog-3.0
needs:
  - structlog>=21.4.0
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/3.0.1/
released:
  __type: date
  value: 2022-08-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-3.0.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-3.0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-3.0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-structlog-4.0]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    spec: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/3.0.1/
    spec: django-ipware 1.1–4.0 (any)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/3.0.1/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2, 4.0
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-6.1]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-5.0.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-5.0.2]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-6.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-7.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-8.0]]"
  - declared: django-ipware any, written when 4.x was the newest
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/django-ipware-9.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-structlog/3.0.1/
    target: "[[Release/python-3.15]]"
---

django-structlog 3.0, latest patch 3.0.1, released 2022-08-02.
