---
type: Release
cycle: "21.0"
latest: 21.0.1
lts: false
name: gunicorn-21.0
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/21.0.1/
released:
  __type: date
  value: 2023-07-17
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/gunicorn-21.1]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/21.0.1/
    spec: Python 3.6–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/gunicorn/21.0.1/
    target: "[[Release/python-3.15]]"
---

Gunicorn 21.0, latest patch 21.0.1, released 2023-07-17.
