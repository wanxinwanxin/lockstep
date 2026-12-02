---
type: Release
cycle: "6.0"
latest: 6.0.9
lts: false
name: django-stubs-6.0
needs:
  - tomli; python_full_version < "3.11"
product: django-stubs
registry_source: https://pypi.org/project/django-stubs/6.0.9/
released:
  __type: date
  value: 2026-03-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-stubs-ext-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-stubs-ext-6.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/django-stubs-6.1]]"
RELEASE_OF:
  - "[[Product/django-stubs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    spec: Django 5.0, 5.1, 5.2, 6.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    spec: django-stubs-ext 6.0–6.1 (>=6.0.2)
    target: "[[Product/django-stubs-ext]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/6.0.9/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/6.0.9/
    spec: typing-extensions 4.11–4.16 (>=4.11.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 5.0, 5.1, 5.2, 6.0
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-stubs/6.0.9/
    target: "[[Release/python-3.15]]"
---

django-stubs 6.0, latest patch 6.0.9, released 2026-03-17.
