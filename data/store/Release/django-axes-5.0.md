---
type: Release
cycle: "5.0"
latest: 5.0.20
lts: false
name: django-axes-5.0
product: django-axes
registry_source: https://pypi.org/project/django-axes/5.0.20/
released:
  __type: date
  value: 2019-05-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-appconf-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-axes-5.1]]"
RELEASE_OF:
  - "[[Product/django-axes]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    spec: Django 1.11, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    spec: django-appconf 1.0.3–1.2 (>=1.0.3)
    target: "[[Product/django-appconf]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-axes/5.0.20/
    spec: django-ipware 2.0–2.1 (>=2.0.2)
    target: "[[Product/django-ipware]]"
  - evidence: classifier
    source: https://pypi.org/project/django-axes/5.0.20/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.1, 2.2
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-6.1]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-3.0.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-3.0.2]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-3.0.7]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-4.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-5.0.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-5.0.2]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-6.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-7.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-8.0]]"
  - declared: django-ipware >=2.0.2, written when 2.x was the newest
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/django-ipware-9.0]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-axes/5.0.20/
    target: "[[Release/python-3.9]]"
---

django-axes 5.0, latest patch 5.0.20, released 2019-05-01.
