---
type: Release
breaking: |-
  django-crispy-forms 2.0 removed its bundled template packs (Bootstrap 2, 3 and 4, and uni-form): install crispy-bootstrap3, crispy-bootstrap4 or crispy-bootstrap5 and add it to INSTALLED_APPS, or its templates aren't found (TemplateDoesNotExist)
breaking_source: https://github.com/django-crispy-forms/django-crispy-forms/blob/main/CHANGELOG.md#20a1-2023-01-18
cycle: "2.0"
latest: "2.0"
lts: false
name: django-crispy-forms-2.0
product: django-crispy-forms
registry_source: https://pypi.org/project/django-crispy-forms/2.0/
released:
  __type: date
  value: 2023-02-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-4.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-4.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/django-crispy-forms-2.1]]"
RELEASE_OF:
  - "[[Product/django-crispy-forms]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    spec: Django 3.2, 4.0, 4.1
    target: "[[Product/django]]"
  - evidence: classifier
    source: https://pypi.org/project/django-crispy-forms/2.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 3.2, 4.0, 4.1
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/django-crispy-forms/2.0/
    target: "[[Release/python-3.15]]"
---

django-crispy-forms 2.0, latest patch 2.0, released 2023-02-13. Breaking release: django-crispy-forms 2.0 removed its bundled template packs (Bootstrap 2, 3 and 4, and uni-form): install crispy-bootstrap3, crispy-bootstrap4 or crispy-bootstrap5 and add it to INSTALLED_APPS, or its templates aren't found (TemplateDoesNotExist) (https://github.com/django-crispy-forms/django-crispy-forms/blob/main/CHANGELOG.md#20a1-2023-01-18).
