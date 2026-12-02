---
type: Release
cycle: "2.1"
latest: 2.1.7
lts: false
name: channels-2.1
needs:
  - asgiref~=2.3
  - daphne~=2.2
product: channels
registry_source: https://pypi.org/project/channels/2.1.7/
released:
  __type: date
  value: 2018-04-12
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/channels-2.2]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/2.1.7/
    spec: Django 1.11–2.2 (>=1.11)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/2.1.7/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-3.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-3.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-3.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-4.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-4.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-4.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-5.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-5.1]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-5.2]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-6.0]]"
  - declared: Django >=1.11, written when 2.x was the newest
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/channels/2.1.7/
    target: "[[Release/python-3.9]]"
---

Django Channels 2.1, latest patch 2.1.7, released 2018-04-12.
