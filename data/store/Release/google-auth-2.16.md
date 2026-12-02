---
type: Release
cycle: "2.16"
latest: 2.16.3
lts: false
name: google-auth-2.16
needs:
  - cachetools<6.0,>=2.0.0
  - enum34>=1.1.10; python_version < "3.4"
  - rsa<4.6; python_version < "3.6"
  - rsa<5,>=3.1.4; python_version >= "3.6"
product: google-auth
registry_source: https://pypi.org/project/google-auth/2.16.3/
released:
  __type: date
  value: 2023-01-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/pyasn1-modules-0.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/pyasn1-modules-0.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/pyasn1-modules-0.4]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/google-auth-2.17]]"
RELEASE_OF:
  - "[[Product/google-auth]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    spec: pyasn1-modules 0.2–0.4 (>=0.2.1)
    target: "[[Product/pyasn1-modules]]"
  - evidence: classifier
    source: https://pypi.org/project/google-auth/2.16.3/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/google-auth/2.16.3/
    spec: six 1.11–1.17 (>=1.9.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/google-auth/2.16.3/
    target: "[[Release/python-3.15]]"
---

google-auth 2.16, latest patch 2.16.3, released 2023-01-09.
