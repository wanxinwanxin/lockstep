---
type: Release
cycle: "1.17"
latest: "1.17"
lts: false
name: flask-compress-1.17
needs:
  - brotli; platform_python_implementation != "PyPy"
  - brotlicffi; platform_python_implementation == "PyPy"
  - zstandard; platform_python_implementation != "PyPy"
  - zstandard; platform_python_implementation == "PyPy"
product: flask-compress
registry_source: https://pypi.org/project/flask-compress/1.17/
released:
  __type: date
  value: 2024-10-14
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-compress-1.18]]"
RELEASE_OF:
  - "[[Product/flask-compress]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.17/
    spec: Flask 0.10–3.1 (any)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.17/
    spec: Python 3.9–3.13
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/flask-compress/1.17/
    target: "[[Release/python-3.15]]"
---

Flask-Compress 1.17, latest patch 1.17, released 2024-10-14.
