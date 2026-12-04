---
type: Release
breaking: PyJWT 2.0 removed ExpiredSignature, InvalidAudience and InvalidIssuer (use the ...Error names), jwt.encode() returns str, not bytes, and jwt.decode() needs an explicit algorithms list
breaking_source: https://pyjwt.readthedocs.io/en/stable/changelog.html#v2-0-0
cycle: "2.0"
latest: 2.0.1
lts: false
name: pyjwt-2.0
product: pyjwt
registry_source: https://pypi.org/project/pyjwt/2.0.1/
released:
  __type: date
  value: 2020-12-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/pyjwt-2.1]]"
RELEASE_OF:
  - "[[Product/pyjwt]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pyjwt/2.0.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/pyjwt/2.0.1/
    target: "[[Release/python-3.15]]"
---

PyJWT 2.0, latest patch 2.0.1, released 2020-12-22. Breaking release: PyJWT 2.0 removed ExpiredSignature, InvalidAudience and InvalidIssuer (use the ...Error names), jwt.encode() returns str, not bytes, and jwt.decode() needs an explicit algorithms list (https://pyjwt.readthedocs.io/en/stable/changelog.html#v2-0-0).
