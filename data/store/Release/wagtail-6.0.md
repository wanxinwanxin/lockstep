---
type: Release
breaking: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package)
breaking_source: https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app
cycle: "6.0"
eol:
  __type: date
  value: 2024-08-01
eol_source: https://endoflife.date/wagtail
latest: 6.0.6
lts: false
name: wagtail-6.0
needs:
  - anyascii>=0.1.5
  - beautifulsoup4<4.13,>=4.8
  - django-modelcluster<7.0,>=6.2.1
  - django-permissionedforms<1.0,>=0.1
  - draftjs-exporter<6.0,>=2.1.5
  - html5lib<2,>=0.999
  - l18n>=2018.5
  - laces<0.2,>=0.1
  - openpyxl<4.0,>=3.0.10
  - telepath<1,>=0.3.1
  - willow<2,>=1.6.2
product: wagtail
registry_source: https://pypi.org/project/wagtail/6.0.6/
released:
  __type: date
  value: 2024-02-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-4.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-filter-23.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-filter-23.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-filter-23.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-taggit-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-taggit-5.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-treebeard-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-treebeard-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-treebeard-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-treebeard-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.15.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-10.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-10.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-10.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-10.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-9.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-9.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-9.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/pillow-9.5]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/wagtail-6.1]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Django 4.2, 5.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: django-filter 23.3–23.5 (<24,>=23.3)
    target: "[[Product/django-filter]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: django-taggit 4.0–5.0 (<5.1,>=4.0)
    target: "[[Product/django-taggit]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: django-treebeard 4.5–4.8 (<5.0,>=4.5.1)
    target: "[[Product/django-treebeard]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Django REST framework 3.11–3.18 (<4.0,>=3.11.1)
    target: "[[Product/djangorestframework]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Pillow 9.1–10.4 (<11.0.0,>=9.1.0)
    target: "[[Product/pillow]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/6.0.6/
    spec: Requests 2.20–2.34 (<3.0,>=2.11.1)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.1]]"
  - declared: Django 4.2, 5.0
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/django-5.2]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/wagtail/6.0.6/
    target: "[[Release/python-3.15]]"
---

Wagtail 6.0, latest patch 6.0.6, released 2024-02-07, end of life 2024-08-01. Breaking release: Wagtail 6.0 removed the ModelAdmin app (now the separate wagtail-modeladmin package) (https://docs.wagtail.org/en/stable/releases/6.0.html#removal-of-modeladmin-app).
