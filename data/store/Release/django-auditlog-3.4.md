---
type: Release
cycle: "3.4"
latest: 3.4.2
lts: false
name: django-auditlog-3.4
product: django-auditlog
registry_source: https://pypi.org/project/django-auditlog/3.4.2/
released:
  __type: date
  value: 2025-12-04
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-dateutil-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-dateutil-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-dateutil-4.0]]"
RELEASE_OF:
  - "[[Product/django-auditlog]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-auditlog/3.4.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-auditlog/3.4.2/
    spec: python-dateutil 2.7–4.0 (>=2.7.0)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-auditlog/3.4.2/
    target: "[[Release/python-3.15]]"
---

django-auditlog 3.4, latest patch 3.4.2, released 2025-12-04.
