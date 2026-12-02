---
type: Release
cycle: "0.21"
latest: 0.21.0
lts: false
name: django-scim2-0.21
needs:
  - scim2-filter-parser>=0.5.0
product: django-scim2
registry_source: https://pypi.org/project/django-scim2/0.21.0/
released:
  __type: date
  value: 2026-07-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/django-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/pygments-2.20]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-scim2-0.22]]"
RELEASE_OF:
  - "[[Product/django-scim2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.21.0/
    spec: Django 4.2 (==4.2.30)
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.21.0/
    spec: Pygments 2.20 (==2.20.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.21.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-scim2/0.21.0/
    target: "[[Release/python-3.15]]"
---

django-scim2 0.21, latest patch 0.21.0, released 2026-07-01.
