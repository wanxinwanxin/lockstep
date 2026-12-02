---
type: Release
cycle: "1.10"
latest: 1.10.0
lts: false
name: django-two-factor-auth-1.10
needs:
  - qrcode<6.99,>=4.0.0
product: django-two-factor-auth
registry_source: https://pypi.org/project/django-two-factor-auth/1.10.0/
released:
  __type: date
  value: 2019-12-13
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-1.11]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-2.1]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-formtools-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-otp-0.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-otp-0.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-otp-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-otp-0.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-phonenumber-field-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.7]]"
NEXT:
  - "[[Release/django-two-factor-auth-1.11]]"
RELEASE_OF:
  - "[[Product/django-two-factor-auth]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    spec: Django 1.11, 2.1, 2.2, 3.0
    target: "[[Product/django]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    spec: django-formtools 2.1–2.7 (any)
    target: "[[Product/django-formtools]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    spec: django-otp 0.6–0.9 (<0.99,>=0.6.0)
    target: "[[Product/django-otp]]"
  - evidence: requires_dist
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    spec: django-phonenumber-field 1.3–3.0 (<3.99,>=1.1.0)
    target: "[[Product/django-phonenumber-field]]"
  - evidence: classifier
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-3.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-3.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-4.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-4.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-4.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-5.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-5.1]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-5.2]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-6.0]]"
  - declared: Django 1.11, 2.1, 2.2, 3.0
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/django-6.1]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7
    source: https://pypi.org/project/django-two-factor-auth/1.10.0/
    target: "[[Release/python-3.9]]"
---

django-two-factor-auth 1.10, latest patch 1.10.0, released 2019-12-13.
