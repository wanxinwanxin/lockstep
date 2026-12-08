---
type: Release
breaking: |-
  Channels 3.0 consumers are ASGI 3 single callables: routing must call Consumer.as_asgi(), and consumers that define __init__ or __call__ change
breaking_source: https://channels.readthedocs.io/en/latest/releases/3.0.0.html
cycle: 3.0.4
latest: 3.0.4
lts: false
name: channels-3.0.4
needs:
  - asgiref<4,>=3.3.1
  - daphne<4,>=3.0
product: channels
registry_source: https://pypi.org/project/channels/3.0.4/
released:
  __type: date
  value: 2020-10-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/channels-3.0.5]]"
RELEASE_OF:
  - "[[Product/channels]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/channels/3.0.4/
    spec: Django 2.2–3.2 (>=2.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/channels/3.0.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-4.0]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-4.1]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-4.2]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-5.0]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-5.1]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-5.2]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-6.0]]"
  - declared: Django >=2.2, written when 3.x was the newest
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/channels/3.0.4/
    target: "[[Release/python-3.15]]"
---

Django Channels 3.0.4, latest patch 3.0.4, released 2020-10-30. Breaking release: Channels 3.0 consumers are ASGI 3 single callables: routing must call Consumer.as_asgi(), and consumers that define __init__ or __call__ change (https://channels.readthedocs.io/en/latest/releases/3.0.0.html).
