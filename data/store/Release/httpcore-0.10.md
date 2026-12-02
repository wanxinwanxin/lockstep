---
type: Release
cycle: "0.10"
latest: 0.10.2
lts: false
name: httpcore-0.10
product: httpcore
registry_source: https://pypi.org/project/httpcore/0.10.2/
released:
  __type: date
  value: 2020-08-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/h11-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/h11-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/httpcore-0.11]]"
RELEASE_OF:
  - "[[Product/httpcore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    spec: h11 0.8–0.9 (<0.10,>=0.8)
    target: "[[Product/h11]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.10.2/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.10.2/
    spec: sniffio 1.0–1.3 (==1.*)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.10.2/
    target: "[[Release/python-3.9]]"
---

httpcore 0.10, latest patch 0.10.2, released 2020-08-07.
