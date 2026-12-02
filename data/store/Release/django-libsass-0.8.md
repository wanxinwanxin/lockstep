---
type: Release
cycle: "0.8"
latest: "0.8"
lts: false
name: django-libsass-0.8
needs:
  - libsass<1,>=0.7.0
product: django-libsass
registry_source: https://pypi.org/project/django-libsass/0.8/
released:
  __type: date
  value: 2020-01-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-2.4]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-libsass-0.9]]"
RELEASE_OF:
  - "[[Product/django-libsass]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.8/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.8/
    spec: django-compressor 2.2–2.4 (>=1.3)
    target: "[[Product/django-compressor]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-libsass/0.8/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-6.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-3.0]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-3.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.0]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.2]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.3]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.4]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.5]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.6]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.8/
    target: "[[Release/django-compressor-4.7]]"
---

django-libsass 0.8, latest patch 0.8, released 2020-01-06.
