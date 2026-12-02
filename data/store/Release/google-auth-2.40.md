---
type: Release
cycle: "2.40"
latest: 2.40.3
lts: false
name: google-auth-2.40
needs:
  - cachetools<6.0,>=2.0.0
  - rsa<5,>=3.1.4
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.40.3/
released:
  __type: date
  value: 2025-05-05
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/google-auth-2.41]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.40.3/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.40.3/
    spec: Python 3.7–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/google-auth/2.40.3/
    target: "[[Release/python-3.15]]"
---

google-auth 2.40, latest patch 2.40.3, released 2025-05-05.
