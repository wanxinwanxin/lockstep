---
type: Release
cycle: "41"
latest: 41.0.7
lts: false
name: cryptography-41
product: cryptography
registry_source: https://pypi.org/project/cryptography/41.0.7/
released:
  __type: date
  value: 2023-05-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-1.17]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/cryptography-42]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/41.0.7/
    spec: cffi 1.12–1.17 (>=1.12)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/41.0.7/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: cffi >=1.12, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-2.0]]"
  - declared: cffi >=1.12, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/41.0.7/
    target: "[[Release/cffi-2.1]]"
---

cryptography 41, latest patch 41.0.7, released 2023-05-30.
