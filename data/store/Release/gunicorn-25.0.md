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
