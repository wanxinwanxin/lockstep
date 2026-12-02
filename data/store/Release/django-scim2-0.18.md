---
type: Release
cycle: "0.18"
latest: 0.18.0
lts: false
name: django-scim2-0.18
needs:
  - scim2-filter-parser>=0.3.5
product: django-scim2
registry_source: https://pypi.org/project/django-scim2/0.18.0/
released:
  __type: date
  value: 2022-11-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-scim2-0.19]]"
RELEASE_OF:
  - "[[Product/django-scim2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.18.0/
    spec: Django 3.2–4.2 (>=3.2)
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.18.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django >=3.2, written when 4.x was the newest
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-5.0]]"
  - declared: Django >=3.2, written when 4.x was the newest
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-5.1]]"
  - declared: Django >=3.2, written when 4.x was the newest
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-5.2]]"
  - declared: Django >=3.2, written when 4.x was the newest
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-6.0]]"
  - declared: Django >=3.2, written when 4.x was the newest
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-scim2/0.18.0/
    target: "[[Release/python-3.15]]"
---

django-scim2 0.18, latest patch 0.18.0, released 2022-11-04.
