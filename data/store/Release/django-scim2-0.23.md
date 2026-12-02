---
type: Release
cycle: "0.23"
latest: 0.23.0
lts: false
name: django-scim2-0.23
needs:
  - scim2-filter-parser>=0.5.0
product: django-scim2
registry_source: https://pypi.org/project/django-scim2/0.23.0/
released:
  __type: date
  value: 2026-08-12
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/django-5.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/django-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/pygments-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/pygments-2.21]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/django-scim2-0.24]]"
RELEASE_OF:
  - "[[Product/django-scim2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    spec: Django 5.2–6.0 (<6.1,>=5.2.8)
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-scim2/0.23.0/
    spec: Pygments 2.20–2.21 (<3.0.0,>=2.20.0)
    target: "[[Product/pygments]]"
  - evidence: classifier
    source: https://pypi.org/project/django-scim2/0.23.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/django-scim2/0.23.0/
    target: "[[Release/python-3.15]]"
---

django-scim2 0.23, latest patch 0.23.0, released 2026-08-12.
