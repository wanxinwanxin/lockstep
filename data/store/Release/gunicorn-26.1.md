---
type: Release
cycle: "26.1"
latest: 26.1.0
lts: false
name: gunicorn-26.1
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/26.1.0/
released:
  __type: date
  value: 2026-08-18
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/gunicorn-26.2]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/26.1.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/gunicorn/26.1.0/
    target: "[[Release/python-3.15]]"
---

Gunicorn 26.1, latest patch 26.1.0, released 2026-08-18.
