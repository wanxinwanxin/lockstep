---
type: Release
cycle: "1.8"
latest: 1.8.0
lts: false
name: django-stubs-1.8
product: django-stubs
registry_source: https://pypi.org/project/django-stubs/1.8.0/
released:
  __type: date
  value: 2021-04-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-0.910]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-0.971]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-0.991]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/django-stubs-1.9]]"
RELEASE_OF:
  - "[[Product/django-stubs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    spec: Django 2.2, 3.0, 3.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    spec: django-stubs-ext 0.1–0.8 (any)
    target: "[[Product/django-stubs-ext]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    spec: mypy 0.910–0.991 (>=0.790)
    target: "[[Product/mypy]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/1.8.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/1.8.0/
    spec: typing-extensions 3.6–3.10 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0, 3.1
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-6.1]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-4.2.0]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-4.2.1]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-4.2.7]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-5.0.0]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-5.0.4]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-5.1]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-5.2]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-6.0]]"
  - declared: django-stubs-ext any, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/django-stubs-ext-6.1]]"
  - declared: mypy >=0.790, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-1.14.1]]"
  - declared: mypy >=0.790, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-1.19.1]]"
  - declared: mypy >=0.790, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-1.20.2]]"
  - declared: mypy >=0.790, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-1.4.1]]"
  - declared: mypy >=0.790, written when 0.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/mypy-2]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/python-3.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/django-stubs/1.8.0/
    target: "[[Release/typing-extensions-4.9]]"
---

django-stubs 1.8, latest patch 1.8.0, released 2021-04-12.
