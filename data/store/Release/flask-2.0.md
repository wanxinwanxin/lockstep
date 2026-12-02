---
type: Release
breaking: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name)
breaking_source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
cycle: "2.0"
latest: 2.0.3
lts: false
name: flask-2.0
product: flask
registry_source: https://pypi.org/project/flask/2.0.3/
released:
  __type: date
  value: 2021-05-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/click-8.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/itsdangerous-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/jinja2-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/jinja2-3.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/werkzeug-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/werkzeug-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/werkzeug-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    target: "[[Release/werkzeug-2.3]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_quote' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/werkzeug-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_quote' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/werkzeug-3.1]]"
NEXT:
  - "[[Release/flask-2.1]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    spec: click 7.1–8.5 (>=7.1.2)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    spec: itsdangerous 2.0–2.2 (>=2.0)
    target: "[[Product/itsdangerous]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    spec: Jinja2 3.0–3.1 (>=3.0)
    target: "[[Product/jinja2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask/2.0.3/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask/2.0.3/
    spec: Werkzeug 2.0–2.3 (>=2.0)
    target: "[[Product/werkzeug]]"
---

Flask 2.0, latest patch 2.0.3, released 2021-05-11. Breaking release: Flask 2.0 drops Python 2 and 3.5, moves to Werkzeug 2 and Jinja 3, and renames send_file parameters (attachment_filename becomes download_name) (https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0).
