---
type: Release
breaking: |-
  Django REST framework 3.9 removed APIView.exclude_from_schema and the exclude_from_schema argument of @api_view: use schema = None or @schema(None)
breaking_source: https://www.django-rest-framework.org/community/3.9-announcement/#exclude_from_schema
cycle: "3.9"
latest: 3.9.4
lts: false
name: djangorestframework-3.9
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.9.4/
released:
  __type: date
  value: 2018-10-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-2.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/djangorestframework-3.10]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    spec: Django 1.11, 2.0, 2.1, 2.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.9.4/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-3.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.0, 2.1, 2.2
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/djangorestframework/3.9.4/
    target: "[[Release/python-3.9]]"
---

Django REST framework 3.9, latest patch 3.9.4, released 2018-10-18. Breaking release: Django REST framework 3.9 removed APIView.exclude_from_schema and the exclude_from_schema argument of @api_view: use schema = None or @schema(None) (https://www.django-rest-framework.org/community/3.9-announcement/#exclude_from_schema).
