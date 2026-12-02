---
type: Release
cycle: "0.20"
latest: 0.20.2
lts: false
name: drf-spectacular-0.20
needs:
  - inflection>=0.3.1
  - uritemplate>=2.0.0
product: drf-spectacular
registry_source: https://pypi.org/project/drf-spectacular/0.20.2/
released:
  __type: date
  value: 2021-10-01
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.15.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-2.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-4.17.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-4.23.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-4.25.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/jsonschema-4.26.0]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-5.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-5.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-6.0.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-6.0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/pyyaml-6.0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/drf-spectacular-0.21]]"
RELEASE_OF:
  - "[[Product/drf-spectacular]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: Django 2.2, 3.1, 3.2
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: Django REST framework 3.10–3.18 (>=3.10)
    target: "[[Product/djangorestframework]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: jsonschema 2.6.0–4.26.0 (>=2.6.0)
    target: "[[Product/jsonschema]]"
  - evidence: classifier
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: PyYAML 5.1–6.0.4 (>=5.1)
    target: "[[Product/pyyaml]]"
  - evidence: requires_dist
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    spec: typing-extensions 3.6–3.10 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.1, 3.2
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/python-3.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/drf-spectacular/0.20.2/
    target: "[[Release/typing-extensions-4.9]]"
---

drf-spectacular 0.20, latest patch 0.20.2, released 2021-10-01.
