---
type: Release
cycle: "0.13"
latest: 0.13.7
lts: false
name: httpcore-0.13
product: httpcore
registry_source: https://pypi.org/project/httpcore/0.13.7/
released:
  __type: date
  value: 2021-04-21
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/h11-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/h11-0.12]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/httpcore-0.14]]"
RELEASE_OF:
  - "[[Product/httpcore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    spec: anyio 3.6.2–3.7.1 (==3.*)
    target: "[[Product/anyio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    spec: h11 0.11–0.12 (<0.13,>=0.11)
    target: "[[Product/h11]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.13.7/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.13.7/
    spec: sniffio 1.0–1.3 (==1.*)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/httpcore/0.13.7/
    target: "[[Release/python-3.15]]"
---

httpcore 0.13, latest patch 0.13.7, released 2021-04-21.
