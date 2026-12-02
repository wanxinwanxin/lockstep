---
type: Release
cycle: "2.3"
latest: 2.3.1
lts: false
name: channels-2.3
needs:
  - asgiref~=3.2
  - daphne~=2.3
product: channels
registry_source: https://pypi.org/project/channels/2.3.1/
released:
  __type: date
  value: 2019-09-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/channels-2.4]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.3.1/
    spec: Django 1.11–2.2 (>=1.11)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.3.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-3.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-3.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-3.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-4.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-4.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-4.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-5.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-5.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-5.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-6.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/channels/2.3.1/
    target: "[[Release/python-3.9]]"
---

Django Channels 2.3, latest patch 2.3.1, released 2019-09-18.
