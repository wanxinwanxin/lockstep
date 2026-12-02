---
type: Release
cycle: "2.23"
latest: 2.23.4
lts: false
name: google-auth-2.23
needs:
  - cachetools<6.0,>=2.0.0
  - rsa<5,>=3.1.4
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.23.4/
released:
  __type: date
  value: 2023-09-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/google-auth-2.24]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.23.4/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.23.4/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.23.4/
    target: "[[Release/python-3.15]]"
---

google-auth 2.23, latest patch 2.23.4, released 2023-09-11.
