---
type: Release
cycle: "1.6"
latest: 1.6.0
lts: false
name: flask-marshmallow-1.6
needs:
  - marshmallow>=4.0.0
product: flask-marshmallow
registry_source: https://pypi.org/project/flask-marshmallow/1.6.0/
released:
  __type: date
  value: 2026-11-29
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/flask-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/flask-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    target: "[[Release/python-3.15]]"
RELEASE_OF:
  - "[[Product/flask-marshmallow]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    spec: Flask 2.2–3.1 (>=2.2)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-marshmallow/1.6.0/
    spec: Python 3.11–3.15
    target: "[[Product/python]]"
---

flask-marshmallow 1.6, latest patch 1.6.0, released 2026-11-29.
