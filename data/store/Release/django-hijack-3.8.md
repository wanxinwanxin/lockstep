---
type: Release
cycle: "3.8"
latest: 3.8.1
lts: false
name: django-hijack-3.8
product: django-hijack
registry_source: https://pypi.org/project/django-hijack/3.8.1/
released:
  __type: date
  value: 2026-10-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    target: "[[Release/django-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/django-hijack]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-hijack/3.8.1/
    spec: Python 3.14–3.15
    target: "[[Product/python]]"
---

django-hijack 3.8, latest patch 3.8.1, released 2026-10-10.
