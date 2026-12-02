---
type: Release
cycle: "2.4"
latest: 2.4.1
lts: false
name: django-prometheus-2.4
needs:
  - prometheus-client>=0.7
product: django-prometheus
registry_source: https://pypi.org/project/django-prometheus/2.4.1/
released:
  __type: date
  value: 2025-06-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-prometheus-2.5]]"
RELEASE_OF:
  - "[[Product/django-prometheus]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.4.1/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-prometheus/2.4.1/
    target: "[[Release/python-3.15]]"
---

django-prometheus 2.4, latest patch 2.4.1, released 2025-06-18.
