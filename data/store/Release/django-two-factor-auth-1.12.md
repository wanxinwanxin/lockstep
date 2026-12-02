---
type: Release
cycle: "1.12"
latest: 1.12.1
lts: false
name: django-two-factor-auth-1.12
needs:
  - qrcode<6.99,>=4.0.0
product: django-two-factor-auth
registry_source: https://pypi.org/project/django-two-factor-auth/1.12.1/
released:
  __type: date
  value: 2020-07-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-formtools-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-otp-0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-otp-0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-otp-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-otp-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-phonenumber-field-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/django-two-factor-auth-1.13]]"
RELEASE_OF:
  - "[[Product/django-two-factor-auth]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    spec: Django 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    spec: django-formtools 2.1–2.7 (any)
    target: "[[Product/django-formtools]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    spec: django-otp 0.6–0.9 (<0.99,>=0.6.0)
    target: "[[Product/django-otp]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    spec: django-phonenumber-field 1.3–3.0 (<3.99,>=1.1.0)
    target: "[[Product/django-phonenumber-field]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-3.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-3.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-4.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-4.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-4.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-5.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-5.1]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-5.2]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-6.0]]"
  - declared: Django 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/django-two-factor-auth/1.12.1/
    target: "[[Release/python-3.9]]"
---

django-two-factor-auth 1.12, latest patch 1.12.1, released 2020-07-08.
