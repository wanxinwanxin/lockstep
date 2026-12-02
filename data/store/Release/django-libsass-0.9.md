---
type: Release
cycle: "0.9"
latest: "0.9"
lts: false
name: django-libsass-0.9
needs:
  - libsass<1,>=0.7.0
product: django-libsass
registry_source: https://pypi.org/project/django-libsass/0.9/
released:
  __type: date
  value: 2021-07-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-2.4]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/django-libsass]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    spec: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    spec: django-appconf 1.0.3 (==1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-libsass/0.9/
    spec: django-compressor 2.2–2.4 (>=1.3)
    target: "[[Product/django-compressor]]"
  - evidence: classifier
    source: https://pypi.org/project/django-libsass/0.9/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.9, 1.10, 1.11, 2.0, 2.1, 2.2, 3.0, 3.1, 3.2
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-6.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-3.0]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-3.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.0]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.1]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.2]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.3]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.4]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.5]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.6]]"
  - declared: django-compressor >=1.3, written when 2.x was the newest
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/django-compressor-4.7]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-libsass/0.9/
    target: "[[Release/python-3.15]]"
---

django-libsass 0.9, latest patch 0.9, released 2021-07-08.
