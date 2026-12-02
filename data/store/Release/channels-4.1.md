---
type: Release
cycle: "4.1"
latest: 4.1.0
lts: false
name: channels-4.1
needs:
  - asgiref<4,>=3.6.0
product: channels
registry_source: https://pypi.org/project/channels/4.1.0/
released:
  __type: date
  value: 2024-04-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/channels-4.2]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    spec: Django 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.1.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/channels/4.1.0/
    target: "[[Release/python-3.15]]"
---

Django Channels 4.1, latest patch 4.1.0, released 2024-04-03.
