---
type: Release
cycle: "4.4"
latest: "4.4"
lts: false
name: django-compressor-4.4
needs:
  - rcssmin==1.1.1
  - rjsmin==1.2.1
product: django-compressor
registry_source: https://pypi.org/project/django-compressor/4.4/
released:
  __type: date
  value: 2023-06-27
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-appconf-1.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-compressor-4.5]]"
RELEASE_OF:
  - "[[Product/django-compressor]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    spec: Django 3.2, 4.0, 4.1, 4.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-compressor/4.4/
    spec: django-appconf 1.0.3–1.2 (>=1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: classifier
    source: https://pypi.org/project/django-compressor/4.4/
    spec: Python 3.8–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1, 4.2
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-compressor/4.4/
    target: "[[Release/python-3.15]]"
---

django-compressor 4.4, latest patch 4.4, released 2023-06-27.
