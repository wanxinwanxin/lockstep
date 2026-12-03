---
type: Release
cycle: "1.15"
latest: "1.15"
lts: false
name: flask-compress-1.15
needs:
  - brotli; platform_python_implementation != "PyPy"
  - brotlicffi; platform_python_implementation == "PyPy"
  - zstandard; platform_python_implementation != "PyPy"
  - zstandard; platform_python_implementation == "PyPy"
product: flask-compress
registry_source: https://pypi.org/project/flask-compress/1.15/
released:
  __type: date
  value: 2024-04-25
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-compress-1.16]]"
RELEASE_OF:
  - "[[Product/flask-compress]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.15/
    spec: Flask 0.10–3.1 (any)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.15/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-compress/1.15/
    target: "[[Release/python-3.15]]"
---

Flask-Compress 1.15, latest patch 1.15, released 2024-04-25.
