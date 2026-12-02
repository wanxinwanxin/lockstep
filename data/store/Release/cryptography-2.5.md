---
type: Release
cycle: "2.5"
latest: "2.5"
lts: false
name: cryptography-2.5
needs:
  - asn1crypto>=0.21.0
  - enum34; python_version < "3"
  - ipaddress; python_version < "3"
product: cryptography
registry_source: https://pypi.org/project/cryptography/2.5/
released:
  __type: date
  value: 2018-11-12
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-1.17]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/cryptography-2.8]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    spec: cffi 1.11–1.17 (!=1.11.3,>=1.8)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.5/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.5/
    spec: six 1.11–1.17 (>=1.4.1)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: cffi !=1.11.3,>=1.8, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-2.0]]"
  - declared: cffi !=1.11.3,>=1.8, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.5/
    target: "[[Release/cffi-2.1]]"
---

cryptography 2.5, latest patch 2.5, released 2018-11-12.
