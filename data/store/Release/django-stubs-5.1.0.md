---
type: Release
cycle: 5.1.0
latest: 5.1.0
lts: false
name: django-stubs-5.1.0
needs:
  - tomli; python_version < "3.11"
product: django-stubs
registry_source: https://pypi.org/project/django-stubs/5.1.0/
released:
  __type: date
  value: 2024-09-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-stubs-ext-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-stubs-ext-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/django-stubs-5.1.3]]"
RELEASE_OF:
  - "[[Product/django-stubs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    spec: Django 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    spec: django-stubs-ext 5.1–5.2 (>=5.1.0)
    target: "[[Product/django-stubs-ext]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.1.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.1.0/
    spec: typing-extensions 4.11–4.16 (>=4.11.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-6.1]]"
  - declared: django-stubs-ext >=5.1.0, written when 5.x was the newest
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-stubs-ext-6.0]]"
  - declared: django-stubs-ext >=5.1.0, written when 5.x was the newest
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/django-stubs-ext-6.1]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/django-stubs/5.1.0/
    target: "[[Release/python-3.15]]"
---

django-stubs 5.1.0, latest patch 5.1.0, released 2024-09-23.
