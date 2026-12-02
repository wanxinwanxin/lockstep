---
type: Release
cycle: 2.3.1
latest: 2.3.1
lts: false
name: cryptography-2.3.1
needs:
  - asn1crypto>=0.21.0
  - enum34; python_version < "3"
  - ipaddress; python_version < "3"
product: cryptography
registry_source: https://pypi.org/project/cryptography/2.3.1/
released:
  __type: date
  value: 2017-07-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-2.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-2.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-2.9]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/cryptography-2.5]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    spec: cffi 1.11–1.17 (!=1.11.3,>=1.7)
    target: "[[Product/cffi]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    spec: idna 2.6–2.10 (>=2.1)
    target: "[[Product/idna]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/2.3.1/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/2.3.1/
    spec: six 1.11–1.17 (>=1.4.1)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: cffi !=1.11.3,>=1.7, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-2.0]]"
  - declared: cffi !=1.11.3,>=1.7, written when 1.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/cffi-2.1]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.0]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.1]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.10]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.11]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.12]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.13]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.14]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.15]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.16]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.17]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.18]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.19]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.2]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.20]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.3]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.4]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.5]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.6]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.7]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.8]]"
  - declared: idna >=2.1, written when 2.x was the newest
    source: https://pypi.org/project/cryptography/2.3.1/
    target: "[[Release/idna-3.9]]"
---

cryptography 2.3.1, latest patch 2.3.1, released 2017-07-17.
