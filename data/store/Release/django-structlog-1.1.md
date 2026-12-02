---
type: Release
cycle: "1.1"
latest: 1.1.6
lts: false
name: django-structlog-1.1
product: django-structlog
registry_source: https://pypi.org/project/django-structlog/1.1.6/
released:
  __type: date
  value: 2019-04-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/django-structlog-1.2]]"
RELEASE_OF:
  - "[[Product/django-structlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    spec: Django 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-structlog/1.1.6/
    spec: django-ipware 1.1–2.1 (any)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-structlog/1.1.6/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-6.1]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-3.0.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-3.0.2]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-3.0.7]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-4.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-5.0.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-5.0.2]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-6.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-7.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-8.0]]"
  - declared: django-ipware any, written when 2.x was the newest
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/django-ipware-9.0]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-structlog/1.1.6/
    target: "[[Release/python-3.9]]"
---

django-structlog 1.1, latest patch 1.1.6, released 2019-04-17.
