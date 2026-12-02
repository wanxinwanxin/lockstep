---
type: Release
cycle: "1.13"
latest: 1.13.2
lts: false
name: cffi-1.13
product: cffi
registry_source: https://pypi.org/project/cffi/1.13.2/
released:
  __type: date
  value: 2019-10-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-2.23]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/cffi-1.14]]"
RELEASE_OF:
  - "[[Product/cffi]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/cffi/1.13.2/
    spec: pycparser 2.18–2.23 (any)
    target: "[[Product/pycparser]]"
  - evidence: wheel
    source: https://pypi.org/project/cffi/1.13.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-3.0]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-3.1]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-3.11]]"
  - declared: pycparser any, written when 2.x was the newest
    source: https://pypi.org/project/cffi/1.13.2/
    target: "[[Release/pycparser-3.12]]"
---

cffi 1.13, latest patch 1.13.2, released 2019-10-15.
