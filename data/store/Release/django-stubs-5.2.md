---
type: Release
cycle: "5.2"
latest: 5.2.9
lts: false
name: django-stubs-5.2
needs:
  - tomli; python_full_version < "3.11"
product: django-stubs
registry_source: https://pypi.org/project/django-stubs/5.2.9/
released:
  __type: date
  value: 2025-04-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-5.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-stubs-ext-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/django-stubs-6.0]]"
RELEASE_OF:
  - "[[Product/django-stubs]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    spec: Django 5.0, 5.1, 5.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    spec: django-stubs-ext 5.2 (>=5.2.9)
    target: "[[Product/django-stubs-ext]]"
  - evidence: classifier
    source: https://pypi.org/project/django-stubs/5.2.9/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-stubs/5.2.9/
    spec: typing-extensions 4.11–4.16 (>=4.11.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-6.0]]"
  - declared: Django 5.0, 5.1, 5.2
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-6.1]]"
  - declared: django-stubs-ext >=5.2.9, written when 5.x was the newest
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-stubs-ext-6.0]]"
  - declared: django-stubs-ext >=5.2.9, written when 5.x was the newest
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/django-stubs-ext-6.1]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-stubs/5.2.9/
    target: "[[Release/python-3.15]]"
---

django-stubs 5.2, latest patch 5.2.9, released 2025-04-26.
