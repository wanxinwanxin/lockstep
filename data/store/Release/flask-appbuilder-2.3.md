---
type: Release
cycle: "2.3"
latest: 2.3.4
lts: false
name: flask-appbuilder-2.3
needs:
  - apispec<2,>=1.1.1
  - colorama<1,>=0.3.9
  - email-validator<2,>=1.0.5
  - flask-openid<2,>=1.2.5
  - marshmallow-enum<2,>=1.4.1
  - marshmallow-sqlalchemy<1,>=0.16.1
  - marshmallow<3.0.0,>=2.18.0
  - prison<1.0.0,>=0.1.3
  - sqlalchemy-utils<1,>=0.32.21
product: flask-appbuilder
registry_source: https://pypi.org/project/flask-appbuilder/2.3.4/
released:
  __type: date
  value: 2020-03-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/click-6.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/click-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/click-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-babel-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-jwt-extended-3.25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-login-0.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-sqlalchemy-2.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-sqlalchemy-2.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-wtf-0.14.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-wtf-0.14.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/flask-wtf-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/jsonschema-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-1.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-dateutil-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-dateutil-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-dateutil-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-dateutil-2.9]]"
NEXT:
  - "[[Release/flask-appbuilder-3.0]]"
RELEASE_OF:
  - "[[Product/flask-appbuilder]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: click 6.7–7.1 (<8,>=6.7)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Flask 0.12–1.1 (<2,>=0.12)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: flask-babel 1.0 (<2,>=1)
    target: "[[Product/flask-babel]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Flask-JWT-Extended 3.18–3.25 (<4,>=3.18)
    target: "[[Product/flask-jwt-extended]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Flask-Login 0.4 (<0.5,>=0.3)
    target: "[[Product/flask-login]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Flask-SQLAlchemy 2.4–2.5 (<3,>=2.4)
    target: "[[Product/flask-sqlalchemy]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Flask-WTF 0.14.2–0.15 (<1,>=0.14.2)
    target: "[[Product/flask-wtf]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: jsonschema 3 (<4,>=3.0.1)
    target: "[[Product/jsonschema]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: PyJWT 1.7 (>=1.7.1)
    target: "[[Product/pyjwt]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    spec: python-dateutil 2.6–2.9 (<3,>=2.3)
    target: "[[Product/python-dateutil]]"
UNDECLARED:
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.0]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.1]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.10]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.11]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.12]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.13]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.14]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.15]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.2]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.3]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.4]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.5]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.6]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.7]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.8]]"
  - declared: PyJWT >=1.7.1, written when 1.x was the newest
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/pyjwt-2.9]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.6, 3.7
    source: https://pypi.org/project/flask-appbuilder/2.3.4/
    target: "[[Release/python-3.9]]"
---

flask-appbuilder 2.3, latest patch 2.3.4, released 2020-03-17.
