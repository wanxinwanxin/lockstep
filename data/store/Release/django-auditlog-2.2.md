---
type: Release
cycle: "2.2"
latest: 2.2.2
lts: false
name: django-auditlog-2.2
product: django-auditlog
registry_source: https://pypi.org/project/django-auditlog/2.2.2/
released:
  __type: date
  value: 2022-11-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/django-auditlog-2.3]]"
RELEASE_OF:
  - "[[Product/django-auditlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/2.2.2/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/2.2.2/
    spec: python-dateutil 2.7–2.9 (>=2.7.0)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-3.15]]"
  - declared: python-dateutil >=2.7.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-dateutil-3.0]]"
  - declared: python-dateutil >=2.7.0, written when 2.x was the newest
    source: https://pypi.org/project/django-auditlog/2.2.2/
    target: "[[Release/python-dateutil-4.0]]"
---

django-auditlog 2.2, latest patch 2.2.2, released 2022-11-07.
