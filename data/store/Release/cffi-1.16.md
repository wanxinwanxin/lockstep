---
type: Release
cycle: "1.16"
latest: 1.16.0
lts: false
name: cffi-1.16
product: cffi
registry_source: https://pypi.org/project/cffi/1.16.0/
released:
  __type: date
  value: 2023-09-28
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-2.23]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/python-3.10]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/python-3.11]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/python-3.12]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/cffi-1.17]]"
RELEASE_OF:
  - "[[Product/cffi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.16.0/
    spec: pycparser 2.18–2.23 (any)
    target: "[[Product/pycparser]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.16.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-3.0]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-3.1]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-3.11]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.16.0/
    target: "[[Release/pycparser-3.12]]"
---

cffi 1.16, latest patch 1.16.0, released 2023-09-28.
