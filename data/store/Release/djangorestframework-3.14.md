---
type: Release
breaking: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context()
breaking_source: https://www.django-rest-framework.org/community/3.14-announcement/#serializersnullbooleanfield
cycle: "3.14"
latest: 3.14.0
lts: false
name: djangorestframework-3.14
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.14.0/
released:
  __type: date
  value: 2022-09-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/pytz-2026]]"
NEXT:
  - "[[Release/djangorestframework-3.15.1]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    spec: Django 3.0, 3.1, 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.14.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/djangorestframework/3.14.0/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.0, 3.1, 3.2, 4.0, 4.1
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/djangorestframework/3.14.0/
    target: "[[Release/python-3.15]]"
---

Django REST framework 3.14, latest patch 3.14.0, released 2022-09-22. Breaking release: Django REST framework 3.14 removed serializers.NullBooleanField (use BooleanField(allow_null=True)) and no longer calls a validator's set_context() (https://www.django-rest-framework.org/community/3.14-announcement/#serializersnullbooleanfield).
