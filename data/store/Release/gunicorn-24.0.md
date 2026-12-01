---
type: Release
cycle: "24.0"
latest: 24.0.0
lts: false
name: gunicorn-24.0
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/24.0.0/
released:
  __type: date
  value: 2026-01-23
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/gunicorn-24.1]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/24.0.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/24.0.0/
    target: "[[Release/python-3.15]]"
---

Gunicorn 24.0, latest patch 24.0.0, released 2026-01-23.
