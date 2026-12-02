---
type: Release
cycle: "1.4"
latest: 1.4.0
lts: false
name: flask-marshmallow-1.4
needs:
  - marshmallow>=3.0.0
product: flask-marshmallow
registry_source: https://pypi.org/project/flask-marshmallow/1.4.0/
released:
  __type: date
  value: 2026-02-04
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.14]]"
NEXT:
  - "[[Release/flask-marshmallow-1.5]]"
RELEASE_OF:
  - "[[Product/flask-marshmallow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    spec: Flask 2.2–3.1 (>=2.2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/flask-marshmallow/1.4.0/
    target: "[[Release/python-3.15]]"
---

flask-marshmallow 1.4, latest patch 1.4.0, released 2026-02-04.
