---
type: Release
cycle: "2.3"
latest: 2.3.1
lts: false
name: django-prometheus-2.3
needs:
  - prometheus-client>=0.7
product: django-prometheus
registry_source: https://pypi.org/project/django-prometheus/2.3.1/
released:
  __type: date
  value: 2023-05-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-prometheus-2.4]]"
RELEASE_OF:
  - "[[Product/django-prometheus]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-prometheus/2.3.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-prometheus/2.3.1/
    target: "[[Release/python-3.15]]"
---

django-prometheus 2.3, latest patch 2.3.1, released 2023-05-02.
