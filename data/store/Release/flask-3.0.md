---
type: Release
breaking: Flask 3.0 removed the code deprecated in 2.x
breaking_source: https://flask.palletsprojects.com/en/stable/changes/
cycle: "3.0"
latest: 3.0.3
lts: false
name: flask-3.0
needs:
  - blinker>=1.6.2
product: flask
registry_source: https://pypi.org/project/flask/3.0.3/
released:
  __type: date
  value: 2023-09-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/jinja2-3.1]]"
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
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/werkzeug-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/werkzeug-3.1]]"
NEXT:
  - "[[Release/flask-3.1]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    spec: click 8.1–8.5 (>=8.1.3)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    spec: importlib-metadata 3–7 (>=3.6.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    spec: itsdangerous 2.1–2.2 (>=2.1.2)
    target: "[[Product/itsdangerous]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    spec: Jinja2 3.1 (>=3.1.2)
    target: "[[Product/jinja2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/3.0.3/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/3.0.3/
    spec: Werkzeug 3.0–3.1 (>=3.0.0)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=3.6.0, written when 7.x was the newest
    source: https://pypi.org/project/flask/3.0.3/
    target: "[[Release/importlib-metadata-9.1.0]]"
---

Flask 3.0, latest patch 3.0.3, released 2023-09-30. Breaking release: Flask 3.0 removed the code deprecated in 2.x (https://flask.palletsprojects.com/en/stable/changes/).
