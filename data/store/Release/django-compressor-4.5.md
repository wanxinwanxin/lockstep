---
type: Release
cycle: "4.5"
latest: 4.5.1
lts: false
name: django-compressor-4.5
needs:
  - rcssmin==1.1.2
  - rjsmin==1.2.2
product: django-compressor
registry_source: https://pypi.org/project/django-compressor/4.5.1/
released:
  __type: date
  value: 2024-06-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-appconf-1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.12]]"
NEXT:
  - "[[Release/django-compressor-4.6]]"
RELEASE_OF:
  - "[[Product/django-compressor]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    spec: Django 4.2, 5.0, 5.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.5.1/
    spec: django-appconf 1.0.3–1.2 (>=1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.5.1/
    spec: Python 3.10–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-compressor/4.5.1/
    target: "[[Release/python-3.15]]"
---

django-compressor 4.5, latest patch 4.5.1, released 2024-06-16.
