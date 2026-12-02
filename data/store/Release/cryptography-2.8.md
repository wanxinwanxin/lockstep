---
type: Release
cycle: "2.8"
latest: "2.8"
lts: false
name: cryptography-2.8
needs:
  - enum34; python_version < "3"
  - ipaddress; python_version < "3"
product: cryptography
registry_source: https://pypi.org/project/cryptography/2.8/
released:
  __type: date
  value: 2019-02-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-1.17]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/cryptography-2.9.2]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    spec: cffi 1.11–1.17 (!=1.11.3,>=1.8)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.8/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.8/
    spec: six 1.11–1.17 (>=1.4.1)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: cffi !=1.11.3,>=1.8, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-2.0]]"
  - declared: cffi !=1.11.3,>=1.8, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.8/
    target: "[[Release/cffi-2.1]]"
---

cryptography 2.8, latest patch 2.8, released 2019-02-27.
