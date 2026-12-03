---
type: Release
cycle: "0.15"
latest: 0.15.1
lts: false
name: flask-wtf-0.15
product: flask-wtf
registry_source: https://pypi.org/project/flask-wtf/0.15.1/
released:
  __type: date
  value: 2021-05-25
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/itsdangerous-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/itsdangerous-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/itsdangerous-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/itsdangerous-2.2]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.15.1/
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
  - "[[Release/flask-wtf-1.0]]"
RELEASE_OF:
  - "[[Product/flask-wtf]]"
REQUIRES:
  - evidence: wheel
    source: https://flask-wtf.readthedocs.io/en/stable/changes/#version-1-1-2
    spec: Flask 0.10–2.3 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-WTF 1.1.2 is the first release for Flask 3.0)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.15.1/
    spec: itsdangerous 0.24–2.2 (any)
    target: "[[Product/itsdangerous]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.15.1/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-wtf/0.15.1/
    target: "[[Release/python-3.15]]"
---

Flask-WTF 0.15, latest patch 0.15.1, released 2021-05-25.
