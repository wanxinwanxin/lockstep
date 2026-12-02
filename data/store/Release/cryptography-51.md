---
type: Release
cycle: "51"
latest: 51.0.0
lts: false
name: cryptography-51
product: cryptography
registry_source: https://pypi.org/project/cryptography/51.0.0/
released:
  __type: date
  value: 2026-12-02
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/cffi-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/cffi-2.1]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.15]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    target: "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/cryptography]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    spec: cffi 2.0–2.1 (>=2.0.0 or >=2.1.1)
    target: "[[Product/cffi]]"
  - evidence: wheel
    source: https://pypi.org/project/cryptography/51.0.0/
    spec: Python 3.9–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cryptography/51.0.0/
    spec: typing-extensions 4.13–4.16 (>=4.13.2)
    target: "[[Product/typing-extensions]]"
---

cryptography 51, latest patch 51.0.0, released 2026-12-02.
