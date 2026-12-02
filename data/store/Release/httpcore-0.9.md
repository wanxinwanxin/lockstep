---
type: Release
cycle: "0.9"
latest: 0.9.1
lts: false
name: httpcore-0.9
needs:
  - h2==3.*
product: httpcore
registry_source: https://pypi.org/project/httpcore/0.9.1/
released:
  __type: date
  value: 2020-05-21
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/h11-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/h11-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/sniffio-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/sniffio-1.3]]"
NEXT:
  - "[[Release/httpcore-0.10]]"
RELEASE_OF:
  - "[[Product/httpcore]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    spec: h11 0.8–0.9 (<0.10,>=0.8)
    target: "[[Product/h11]]"
  - evidence: classifier
    source: https://pypi.org/project/httpcore/0.9.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/httpcore/0.9.1/
    spec: sniffio 1.0–1.3 (==1.*)
    target: "[[Product/sniffio]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.6, 3.7, 3.8
    source: https://pypi.org/project/httpcore/0.9.1/
    target: "[[Release/python-3.9]]"
---

httpcore 0.9, latest patch 0.9.1, released 2020-05-21.
