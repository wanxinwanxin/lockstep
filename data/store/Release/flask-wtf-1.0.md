---
type: Release
cycle: "1.0"
latest: 1.0.1
lts: false
name: flask-wtf-1.0
product: flask-wtf
registry_source: https://pypi.org/project/flask-wtf/1.0.1/
released:
  __type: date
  value: 2021-11-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/itsdangerous-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/itsdangerous-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    target: "[[Release/python-3.9]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_encode' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'url_encode' from 'werkzeug.urls'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-wtf-1.1.1]]"
RELEASE_OF:
  - "[[Product/flask-wtf]]"
REQUIRES:
  - evidence: wheel
    source: https://flask-wtf.readthedocs.io/en/stable/changes/#version-1-1-2
    spec: Flask 0.10–2.3 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-WTF 1.1.2 is the first release for Flask 3.0)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/1.0.1/
    spec: itsdangerous 0.24–2.2 (any)
    target: "[[Product/itsdangerous]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-wtf/1.0.1/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
---

Flask-WTF 1.0, latest patch 1.0.1, released 2021-11-07.
