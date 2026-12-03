---
type: Release
cycle: 1.0.1
latest: 1.0.1
lts: false
name: flask-restx-1.0.1
needs:
  - aniso8601==8.0.0; python_version < "3.5"
  - aniso8601>=0.82; python_version >= "3.5"
product: flask-restx
registry_source: https://pypi.org/project/flask-restx/1.0.1/
released:
  __type: date
  value: 2022-11-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-2.3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-2.5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-2.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-4.17.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-4.23.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-4.25.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/jsonschema-4.26.0]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/pytz-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-0.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-2.3]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ModuleNotFoundError: No module named 'flask.scaffold'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-1.0]]"
  - checked: 2026-12-02
    error: "ModuleNotFoundError: No module named 'flask.scaffold'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-1.1]]"
  - checked: 2026-12-02
    error: "ModuleNotFoundError: No module named 'flask.scaffold'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ModuleNotFoundError: No module named 'flask.scaffold'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-restx-1.0.6]]"
RELEASE_OF:
  - "[[Product/flask-restx]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    spec: Flask 0.10–2.3 (!=2.0.0,>=0.8)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    spec: jsonschema 2.3.0–4.26.0 (any)
    target: "[[Product/jsonschema]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/1.0.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/1.0.1/
    spec: Werkzeug 0.14–2.3 (!=2.0.0)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/python-3.9]]"
  - declared: Werkzeug !=2.0.0, written when 2.x was the newest
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug !=2.0.0, written when 2.x was the newest
    source: https://pypi.org/project/flask-restx/1.0.1/
    target: "[[Release/werkzeug-3.1]]"
---

flask-restx 1.0.1, latest patch 1.0.1, released 2022-11-01.
