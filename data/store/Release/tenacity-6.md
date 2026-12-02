---
type: Release
cycle: "6"
latest: 6.3.1
lts: false
name: tenacity-6
needs:
  - futures>=3.0; python_version == "2.7"
  - monotonic>=0.6; python_version == "2.7"
  - typing>=3.7.4.1; python_version == "2.7"
product: tenacity
registry_source: https://pypi.org/project/tenacity/6.3.1/
released:
  __type: date
  value: 2019-11-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/six-1.17]]"
NEXT:
  - "[[Release/tenacity-7]]"
RELEASE_OF:
  - "[[Product/tenacity]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/tenacity/6.3.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/tenacity/6.3.1/
    spec: six 1.11–1.17 (>=1.9.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/tenacity/6.3.1/
    target: "[[Release/python-3.9]]"
---

tenacity 6, latest patch 6.3.1, released 2019-11-06.
