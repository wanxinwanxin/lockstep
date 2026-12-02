---
type: Release
cycle: "3.2"
latest: 3.2.1
lts: false
name: django-auditlog-3.2
product: django-auditlog
registry_source: https://pypi.org/project/django-auditlog/3.2.1/
released:
  __type: date
  value: 2025-06-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/django-auditlog-3.3]]"
RELEASE_OF:
  - "[[Product/django-auditlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.2.1/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.2.1/
    spec: python-dateutil 2.7–2.9 (>=2.7.0)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil >=2.7.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.7.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/3.2.1/
    target: "[[Release/python-dateutil-4.0]]"
---

django-auditlog 3.2, latest patch 3.2.1, released 2025-06-26.
