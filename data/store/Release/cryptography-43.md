---
type: Release
cycle: "43"
latest: 43.0.3
lts: false
name: cryptography-43
product: cryptography
registry_source: https://pypi.org/project/cryptography/43.0.3/
released:
  __type: date
  value: 2024-07-20
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-1.17]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/cryptography-44]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/43.0.3/
    spec: cffi 1.12–1.17 (>=1.12)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/43.0.3/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: cffi >=1.12, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-2.0]]"
  - declared: cffi >=1.12, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/43.0.3/
    target: "[[Release/cffi-2.1]]"
---

cryptography 43, latest patch 43.0.3, released 2024-07-20.
