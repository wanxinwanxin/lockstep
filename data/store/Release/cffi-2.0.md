---
type: Release
cycle: "2.0"
latest: 2.0.0
lts: false
name: cffi-2.0
product: cffi
registry_source: https://pypi.org/project/cffi/2.0.0/
released:
  __type: date
  value: 2025-09-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-2.23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/pycparser-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.13]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.14]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/cffi-2.1]]"
RELEASE_OF:
  - "[[Product/cffi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/2.0.0/
    spec: pycparser 2.18–3.12 (any)
    target: "[[Product/pycparser]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/2.0.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
---

cffi 2.0, latest patch 2.0.0, released 2025-09-08.
