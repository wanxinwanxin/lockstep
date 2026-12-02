---
type: Release
cycle: "3.3"
latest: 3.3.5
lts: false
name: django-nested-admin-3.3
needs:
  - python-monkey-business>=1.0.0
product: django-nested-admin
registry_source: https://pypi.org/project/django-nested-admin/3.3.5/
released:
  __type: date
  value: 2020-04-19
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/django-nested-admin-3.4.0]]"
RELEASE_OF:
  - "[[Product/django-nested-admin]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    spec: Django 1.8, 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    spec: six 1.11–1.17 (any)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.8, 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-nested-admin/3.3.5/
    target: "[[Release/python-3.9]]"
---

django-nested-admin 3.3, latest patch 3.3.5, released 2020-04-19.
