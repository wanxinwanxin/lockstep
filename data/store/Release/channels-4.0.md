---
type: Release
breaking: Channels 4 no longer bundles the Daphne server, which moves to its own app
breaking_source: https://channels.readthedocs.io/en/latest/releases/4.0.0.html
cycle: "4.0"
latest: 4.0.0
lts: false
name: channels-4.0
needs:
  - asgiref<4,>=3.5.0
product: channels
registry_source: https://pypi.org/project/channels/4.0.0/
released:
  __type: date
  value: 2022-10-15
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/channels-4.1]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/4.0.0/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/4.0.0/
    target: "[[Release/python-3.15]]"
---

Django Channels 4.0, latest patch 4.0.0, released 2022-10-15. Breaking release: Channels 4 no longer bundles the Daphne server, which moves to its own app (https://channels.readthedocs.io/en/latest/releases/4.0.0.html).
