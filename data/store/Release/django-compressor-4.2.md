---
type: Release
cycle: "4.2"
latest: "4.2"
lts: false
name: django-compressor-4.2
needs:
  - rcssmin==1.1.1
  - rjsmin==1.2.1
product: django-compressor
registry_source: https://pypi.org/project/django-compressor/4.2/
released:
  __type: date
  value: 2023-01-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-appconf-1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-compressor-4.3]]"
RELEASE_OF:
  - "[[Product/django-compressor]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.2/
    spec: django-appconf 1.0.3–1.2 (>=1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.2/
    spec: Python 3.8–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10
    source: https://pypi.org/project/django-compressor/4.2/
    target: "[[Release/python-3.15]]"
---

django-compressor 4.2, latest patch 4.2, released 2023-01-06.
