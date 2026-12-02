---
type: Release
cycle: "1.0"
latest: 1.0.0
lts: false
name: django-auditlog-1.0
needs:
  - django-jsonfield-backport>=1.0.0
product: django-auditlog
registry_source: https://pypi.org/project/django-auditlog/1.0.0/
released:
  __type: date
  value: 2022-01-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/django-auditlog-2.0]]"
RELEASE_OF:
  - "[[Product/django-auditlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    spec: Django 2.2, 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/1.0.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/1.0.0/
    spec: python-dateutil 2.6–2.9 (>=2.6.0)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.2, 4.0
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil >=2.6.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.6.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/1.0.0/
    target: "[[Release/python-dateutil-4.0]]"
---

django-auditlog 1.0, latest patch 1.0.0, released 2022-01-24.
