---
type: Release
cycle: "0.3"
latest: 0.3.0
lts: false
name: flask-restx-0.3
needs:
  - aniso8601==8.0.0; python_version < "3.5"
  - aniso8601>=0.82; python_version >= "3.5"
  - enum34; python_version < "3.4"
product: flask-restx
registry_source: https://pypi.org/project/flask-restx/0.3.0/
released:
  __type: date
  value: 2021-04-01
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-2.3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-2.5.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-2.6.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/pytz-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/six-1.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-0.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-1.0]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.1]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.2]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.3]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name '_endpoint_from_view_func' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-restx-0.4]]"
RELEASE_OF:
  - "[[Product/flask-restx]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: Flask 0.10–1.1 (>=0.8)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: jsonschema 2.3.0–3 (any)
    target: "[[Product/jsonschema]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: six 1.11–1.17 (>=1.3.0)
    target: "[[Product/six]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restx/0.3.0/
    spec: Werkzeug 0.14–1.0 (any)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: jsonschema any, written when 3.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-4.17.3]]"
  - declared: jsonschema any, written when 3.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-4.23.0]]"
  - declared: jsonschema any, written when 3.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-4.25.1]]"
  - declared: jsonschema any, written when 3.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/jsonschema-4.26.0]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/python-3.9]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-2.0]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-2.1]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-2.2]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-2.3]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug any, written when 1.x was the newest
    source: https://pypi.org/project/flask-restx/0.3.0/
    target: "[[Release/werkzeug-3.1]]"
---

flask-restx 0.3, latest patch 0.3.0, released 2021-04-01.
