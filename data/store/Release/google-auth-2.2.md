---
type: Release
cycle: "2.2"
latest: 2.2.1
lts: false
name: google-auth-2.2
needs:
  - cachetools<5.0,>=2.0.0
  - rsa<5,>=3.1.4
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.2.1/
released:
  __type: date
  value: 2021-09-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/google-auth-2.3]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.2.1/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.2.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/google-auth/2.2.1/
    target: "[[Release/python-3.15]]"
---

google-auth 2.2, latest patch 2.2.1, released 2021-09-27.
