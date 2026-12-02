---
type: Release
cycle: "5"
latest: 5.1.5
lts: false
name: tenacity-5
needs:
  - futures>=3.0; python_version == "2.7"
  - monotonic>=0.6; python_version == "2.7"
product: tenacity
registry_source: https://pypi.org/project/tenacity/5.1.5/
released:
  __type: date
  value: 2018-08-20
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/tenacity-6]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/5.1.5/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/5.1.5/
    spec: six 1.11–1.17 (>=1.9.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/5.1.5/
    target: "[[Release/python-3.9]]"
---

tenacity 5, latest patch 5.1.5, released 2018-08-20.
