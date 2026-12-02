---
type: Release
breaking: |-
  Flask 2.3 removed code deprecated in 2.2: before_first_request, app.json_encoder and json_decoder, and the JSON_AS_ASCII and JSON_SORT_KEYS settings
breaking_source: https://flask.palletsprojects.com/en/stable/changes/#version-2-3-0
cycle: "2.3"
latest: 2.3.3
lts: false
name: flask-2.3
needs:
  - blinker>=1.6.2
product: flask
registry_source: https://pypi.org/project/flask/2.3.3/
released:
  __type: date
  value: 2023-04-25
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-4.13.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-4.8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/jinja2-3.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/werkzeug-2.3]]"
NEXT:
  - "[[Release/flask-3.0]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    spec: click 8.1–8.5 (>=8.1.3)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    spec: importlib-metadata 3–6.11.0 (>=3.6.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    spec: itsdangerous 2.1–2.2 (>=2.1.2)
    target: "[[Product/itsdangerous]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    spec: Jinja2 3.1 (>=3.1.2)
    target: "[[Product/jinja2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.3.3/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.3.3/
    spec: Werkzeug 2.3 (>=2.3.7)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=3.6.0, written when 6.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Werkzeug >=2.3.7, written when 2.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug >=2.3.7, written when 2.x was the newest
    source: https://pypi.org/project/flask/2.3.3/
    target: "[[Release/werkzeug-3.1]]"
---

Flask 2.3, latest patch 2.3.3, released 2023-04-25. Breaking release: Flask 2.3 removed code deprecated in 2.2: before_first_request, app.json_encoder and json_decoder, and the JSON_AS_ASCII and JSON_SORT_KEYS settings (https://flask.palletsprojects.com/en/stable/changes/#version-2-3-0).
