---
type: Release
cycle: "27.0"
latest: 27.0.1
lts: false
name: gunicorn-27.0
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/27.0.1/
released:
  __type: date
  value: 2026-11-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.13]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/27.0.1/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/27.0.1/
    target: "[[Release/python-3.15]]"
---

Gunicorn 27.0, latest patch 27.0.1, released 2026-11-10.
