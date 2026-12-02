---
type: Release
cycle: "6.1"
latest: 6.1.2
lts: false
name: django-stubs-6.1
product: django-stubs
registry_source: https://pypi.org/project/django-stubs/6.1.2/
released:
  __type: date
  value: 2026-08-12
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/django-6.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/django-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/django-stubs-ext-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/django-stubs-ext-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/django-stubs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    spec: Django 5.2, 6.0, 6.1
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    spec: django-stubs-ext 6.0–6.1 (>=6.0.2)
    target: "[[Product/django-stubs-ext]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.1.2/
    spec: Python 3.11–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.1.2/
    spec: typing-extensions 4.11–4.16 (>=4.11.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-stubs/6.1.2/
    target: "[[Release/python-3.15]]"
---

django-stubs 6.1, latest patch 6.1.2, released 2026-08-12.
