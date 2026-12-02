---
type: Release
cycle: "4.6"
latest: 4.6.0
lts: false
name: django-compressor-4.6
needs:
  - rcssmin>=1.2.1
  - rjsmin>=1.2.4
product: django-compressor
registry_source: https://pypi.org/project/django-compressor/4.6.0/
released:
  __type: date
  value: 2025-11-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-appconf-1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-compressor-4.7]]"
RELEASE_OF:
  - "[[Product/django-compressor]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    spec: Django 4.2, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.6.0/
    spec: django-appconf 1.0.3–1.2 (>=1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.6.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-compressor/4.6.0/
    target: "[[Release/python-3.15]]"
---

django-compressor 4.6, latest patch 4.6.0, released 2025-11-10.
