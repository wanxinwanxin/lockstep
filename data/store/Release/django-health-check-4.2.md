---
type: Release
cycle: "4.2"
latest: 4.2.2
lts: false
name: django-health-check-4.2
needs:
  - dnspython>=2.0.0
product: django-health-check
registry_source: https://pypi.org/project/django-health-check/4.2.2/
released:
  __type: date
  value: 2026-03-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-health-check-4.3]]"
RELEASE_OF:
  - "[[Product/django-health-check]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    spec: Django 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-health-check/4.2.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.2, 6.0
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-health-check/4.2.2/
    target: "[[Release/python-3.15]]"
---

django-health-check 4.2, latest patch 4.2.2, released 2026-03-19.
