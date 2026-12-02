---
type: Release
cycle: "46"
latest: 46.0.7
lts: false
name: cryptography-46
product: cryptography
registry_source: https://pypi.org/project/cryptography/46.0.7/
released:
  __type: date
  value: 2025-09-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/cffi-2.1]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/cryptography-47]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    spec: cffi 1.14–2.1 (>=1.14 or >=2.0.0)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/46.0.7/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/46.0.7/
    spec: typing-extensions 4.13–4.16 (>=4.13.2)
    target: "[[Product/typing-extensions]]"
---

cryptography 46, latest patch 46.0.7, released 2025-09-16.
