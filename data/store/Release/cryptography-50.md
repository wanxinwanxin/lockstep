---
type: Release
cycle: "50"
latest: 50.0.2
lts: false
name: cryptography-50
product: cryptography
registry_source: https://pypi.org/project/cryptography/50.0.2/
released:
  __type: date
  value: 2026-07-31
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/cffi-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/cffi-2.1]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/cryptography-51]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    spec: cffi 2.0–2.1 (>=2.0.0)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/50.0.2/
    spec: Python 3.9–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/50.0.2/
    spec: typing-extensions 4.13–4.16 (>=4.13.2)
    target: "[[Product/typing-extensions]]"
---

cryptography 50, latest patch 50.0.2, released 2026-07-31.
