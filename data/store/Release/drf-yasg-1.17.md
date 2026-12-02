---
type: Release
cycle: "1.17"
latest: 1.17.1
lts: false
name: drf-yasg-1.17
needs:
  - coreapi>=2.3.3
  - coreschema>=0.0.4
  - inflection>=0.3.1
  - ruamel-yaml>=0.15.34
  - uritemplate>=3.0.0
product: drf-yasg
registry_source: https://pypi.org/project/drf-yasg/1.17.1/
released:
  __type: date
  value: 2019-10-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.15.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/djangorestframework-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-20]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/drf-yasg-1.20]]"
RELEASE_OF:
  - "[[Product/drf-yasg]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    spec: Django 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    spec: Django REST framework 3.8–3.18 (>=3.8)
    target: "[[Product/djangorestframework]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    spec: packaging 16–20 (any)
    target: "[[Product/packaging]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-yasg/1.17.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-yasg/1.17.1/
    spec: six 1.11–1.17 (>=1.10.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/django-6.1]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-21]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-22]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-23]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-24.0]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-24.2]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-25]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-26.2]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-26.3]]"
  - declared: packaging any, written when 20.x was the newest
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/packaging-26.4]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/drf-yasg/1.17.1/
    target: "[[Release/python-3.9]]"
---

drf-yasg 1.17, latest patch 1.17.1, released 2019-10-02.
