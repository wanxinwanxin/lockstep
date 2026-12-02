---
type: Release
cycle: 3.0.5
latest: 3.0.5
lts: false
name: channels-3.0.5
needs:
  - asgiref<4,>=3.5.0
  - daphne<4,>=3.0
product: channels
registry_source: https://pypi.org/project/channels/3.0.5/
released:
  __type: date
  value: 2022-06-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/channels-4.0]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.5/
    spec: Django 2.2–4.2 (>=2.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.5/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=2.2, written when 4.x was the newest
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-5.0]]"
  - declared: Django >=2.2, written when 4.x was the newest
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-5.1]]"
  - declared: Django >=2.2, written when 4.x was the newest
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-5.2]]"
  - declared: Django >=2.2, written when 4.x was the newest
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-6.0]]"
  - declared: Django >=2.2, written when 4.x was the newest
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/channels/3.0.5/
    target: "[[Release/python-3.15]]"
---

Django Channels 3.0.5, latest patch 3.0.5, released 2022-06-24.
