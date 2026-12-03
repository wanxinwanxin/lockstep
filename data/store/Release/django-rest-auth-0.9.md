---
type: Release
cycle: "0.9"
latest: 0.9.5
lts: false
name: django-rest-auth-0.9
product: django-rest-auth
registry_source: https://pypi.org/project/django-rest-auth/0.9.5/
released:
  __type: date
  value: 2016-12-22
COMPATIBLE_WITH:
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-1.11]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-2.0]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-2.1]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-2.2]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-3.0]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-3.1]]"
  - evidence: import-check
    source: https://docs.djangoproject.com/en/4.0/releases/4.0/#features-removed-in-4-0
    target: "[[Release/django-3.2]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/django-rest-auth]]"
REQUIRES:
  - evidence: import-check
    source: https://github.com/Tivix/django-rest-auth
    spec: Django 1.11–3.2 (Django 4.0 removed django.conf.urls.url() and ugettext_lazy(), which django-rest-auth imports; django-rest-auth has no release for Django 4.0)
    target: "[[Product/django]]"
  - evidence: requires_python
    source: https://pypi.org/project/django-rest-auth/0.9.5/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
---

django-rest-auth 0.9, latest patch 0.9.5, released 2016-12-22.
