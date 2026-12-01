---
type: Release
breaking: Flask 3.0 removed the code deprecated in 2.x
breaking_source: https://flask.palletsprojects.com/en/stable/changes/
cycle: "3.0"
latest: 3.0.3
lts: false
name: flask-3.0
product: flask
registry_source: https://pypi.org/project/flask/3.0.3/
released:
  __type: date
  value: 2023-09-30
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/flask-3.1]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
---

Flask 3.0, latest patch 3.0.3, released 2023-09-30. Breaking release: Flask 3.0 removed the code deprecated in 2.x (https://flask.palletsprojects.com/en/stable/changes/).
