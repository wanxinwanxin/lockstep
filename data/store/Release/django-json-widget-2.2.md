---
type: Release
cycle: "2.2"
latest: 2.2.0
lts: false
name: django-json-widget-2.2
product: django-json-widget
registry_source: https://pypi.org/project/django-json-widget/2.2.0/
released:
  __type: date
  value: 2026-11-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/django-5.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/django-5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/python-3.13]]"
RELEASE_OF:
  - "[[Product/django-json-widget]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    spec: Django 5.0, 5.2
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-json-widget/2.2.0/
    spec: Python 3.11–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 5.0, 5.2
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 5.0, 5.2
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.11, 3.12, 3.13
    source: https://pypi.org/project/django-json-widget/2.2.0/
    target: "[[Release/python-3.15]]"
---

django-json-widget 2.2, latest patch 2.2.0, released 2026-11-13.
