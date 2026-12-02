---
type: Release
cycle: "1.1"
latest: 1.1.0
lts: false
name: flask-marshmallow-1.1
needs:
  - marshmallow>=3.0.0
product: flask-marshmallow
registry_source: https://pypi.org/project/flask-marshmallow/1.1.0/
released:
  __type: date
  value: 2024-01-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-marshmallow-1.2]]"
RELEASE_OF:
  - "[[Product/flask-marshmallow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    spec: Flask 2.2–3.1 (>=2.2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/flask-marshmallow/1.1.0/
    target: "[[Release/python-3.15]]"
---

flask-marshmallow 1.1, latest patch 1.1.0, released 2024-01-17.
