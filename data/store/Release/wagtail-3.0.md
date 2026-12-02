---
type: Release
breaking: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change
breaking_source: https://docs.wagtail.org/en/stable/releases/3.0.html
cycle: "3.0"
eol:
  __type: date
  value: 2022-11-01
eol_source: https://endoflife.date/wagtail
latest: 3.0.3
lts: false
name: wagtail-3.0
needs:
  - anyascii>=0.1.5
  - beautifulsoup4<4.10,>=4.8
  - django-modelcluster<7.0,>=6.0
  - django-permissionedforms<1.0,>=0.1
  - draftjs-exporter<3.0,>=2.1.5
  - html5lib<2,>=0.999
  - l18n>=2018.5
  - tablib>=0.14.0
  - telepath<1,>=0.1.1
  - willow<1.5,>=1.4
  - xlsxwriter<4.0,>=1.2.8
product: wagtail
registry_source: https://pypi.org/project/wagtail/3.0.3/
released:
  __type: date
  value: 2022-05-16
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-3.2]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-filter-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-filter-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-filter-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-filter-21.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-taggit-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-taggit-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-treebeard-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-treebeard-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-treebeard-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/django-treebeard-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.15.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.15.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/djangorestframework-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-6.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/pillow-9.5]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.26]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.27]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.28]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.29]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.30]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.31]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.32.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.32.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.33]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/requests-2.34]]"
NEXT:
  - "[[Release/wagtail-4.0]]"
RELEASE_OF:
  - "[[Product/wagtail]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Django 3.2, 4.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: django-filter 2.2–21.1 (<22,>=2.2)
    target: "[[Product/django-filter]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: django-taggit 2.0–2.1 (<3.0,>=2.0)
    target: "[[Product/django-taggit]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: django-treebeard 4.5–4.8 (<5.0,>=4.5.1)
    target: "[[Product/django-treebeard]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Django REST framework 3.11–3.18 (<4.0,>=3.11.1)
    target: "[[Product/djangorestframework]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Pillow 6.0–9.5 (<10.0.0,>=4.0.0)
    target: "[[Product/pillow]]"
  - evidence: classifier
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Python 3.7–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/wagtail/3.0.3/
    spec: Requests 2.20–2.34 (<3.0,>=2.11.1)
    target: "[[Product/requests]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/wagtail/3.0.3/
    target: "[[Release/python-3.15]]"
---

Wagtail 3.0, latest patch 3.0.3, released 2022-05-16, end of life 2022-11-01. Breaking release: Wagtail 3.0 renamed its modules (wagtail.core becomes wagtail), so imports change (https://docs.wagtail.org/en/stable/releases/3.0.html).
