---
type: Release
breaking: |-
  Django REST framework 3.17 removed its deprecated CoreAPI support: include_docs_urls, the coreapi schemas and CoreJSONRenderer
breaking_source: https://www.django-rest-framework.org/community/release-notes/#3170
cycle: "3.17"
latest: 3.17.2
lts: false
name: djangorestframework-3.17
product: djangorestframework
registry_source: https://pypi.org/project/djangorestframework/3.17.2/
released:
  __type: date
  value: 2026-03-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/djangorestframework-3.18]]"
RELEASE_OF:
  - "[[Product/djangorestframework]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    spec: Django 4.2, 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/djangorestframework/3.17.2/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/djangorestframework/3.17.2/
    target: "[[Release/python-3.15]]"
---

Django REST framework 3.17, latest patch 3.17.2, released 2026-03-18. Breaking release: Django REST framework 3.17 removed its deprecated CoreAPI support: include_docs_urls, the coreapi schemas and CoreJSONRenderer (https://www.django-rest-framework.org/community/release-notes/#3170).
