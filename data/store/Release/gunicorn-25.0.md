---
type: Release
cycle: "25.0"
latest: 25.0.3
lts: false
name: gunicorn-25.0
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/25.0.3/
released:
  __type: date
  value: 2026-02-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-21]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-22]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-23]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-24.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-24.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-25]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-26.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-26.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/packaging-26.4]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/gunicorn-25.1]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/gunicorn/25.0.3/
    spec: packaging 16–26.4 (any)
    target: "[[Product/packaging]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.0.3/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/25.0.3/
    target: "[[Release/python-3.15]]"
---

Gunicorn 25.0, latest patch 25.0.3, released 2026-02-01.
