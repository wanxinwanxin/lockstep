---
type: Release
cycle: "4.2"
latest: 4.2.2
lts: false
name: channels-4.2
needs:
  - asgiref<4,>=3.6.0
product: channels
registry_source: https://pypi.org/project/channels/4.2.2/
released:
  __type: date
  value: 2024-11-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/channels-4.3]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    spec: Django 4.2, 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.2.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0, 5.1, 5.2
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/channels/4.2.2/
    target: "[[Release/python-3.15]]"
---

Django Channels 4.2, latest patch 4.2.2, released 2024-11-15.
