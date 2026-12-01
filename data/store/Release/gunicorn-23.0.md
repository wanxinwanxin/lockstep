---
type: Release
cycle: "23.0"
latest: 23.0.0
lts: false
name: gunicorn-23.0
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/23.0.0/
released:
  __type: date
  value: 2024-08-10
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/gunicorn-24.0]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/23.0.0/
    spec: Python 3.7–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/gunicorn/23.0.0/
    target: "[[Release/python-3.15]]"
---

Gunicorn 23.0, latest patch 23.0.0, released 2024-08-10.
