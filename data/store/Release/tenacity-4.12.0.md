---
type: Release
cycle: 4.12.0
latest: 4.12.0
lts: false
name: tenacity-4.12.0
needs:
  - futures>=3.0; python_version == "2.7"
  - monotonic>=0.6; python_version == "2.7"
product: tenacity
registry_source: https://pypi.org/project/tenacity/4.12.0/
released:
  __type: date
  value: 2017-10-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/tenacity-5]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/4.12.0/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/4.12.0/
    spec: six 1.11–1.17 (>=1.9.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6
    source: https://pypi.org/project/tenacity/4.12.0/
    target: "[[Release/python-3.9]]"
---

tenacity 4.12.0, latest patch 4.12.0, released 2017-10-24.
