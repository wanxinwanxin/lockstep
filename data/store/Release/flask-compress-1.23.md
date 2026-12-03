---
type: Release
cycle: "1.23"
latest: "1.23"
lts: false
name: flask-compress-1.23
needs:
  - backports-zstd; python_version < "3.14"
  - brotli; platform_python_implementation != "PyPy"
  - brotlicffi; platform_python_implementation == "PyPy"
product: flask-compress
registry_source: https://pypi.org/project/flask-compress/1.23/
released:
  __type: date
  value: 2025-11-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-compress-1.24]]"
RELEASE_OF:
  - "[[Product/flask-compress]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-compress/1.23/
    spec: Flask 0.10–3.1 (any)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-compress/1.23/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/flask-compress/1.23/
    target: "[[Release/python-3.15]]"
---

Flask-Compress 1.23, latest patch 1.23, released 2025-11-06.
