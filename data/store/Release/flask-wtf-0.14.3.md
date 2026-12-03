---
type: Release
cycle: 0.14.3
latest: 0.14.3
lts: false
name: flask-wtf-0.14.3
product: flask-wtf
registry_source: https://pypi.org/project/flask-wtf/0.14.3/
released:
  __type: date
  value: 2020-02-06
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/itsdangerous-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.14]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.15]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-0.16]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-1.0]]"
  - evidence: wheel
    source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/werkzeug-2.0]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'safe_str_cmp' from 'werkzeug.security'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.2]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'safe_str_cmp' from 'werkzeug.security'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-2.3]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'safe_str_cmp' from 'werkzeug.security'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'safe_str_cmp' from 'werkzeug.security'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-wtf-0.15]]"
RELEASE_OF:
  - "[[Product/flask-wtf]]"
REQUIRES:
  - evidence: wheel
    source: https://flask-wtf.readthedocs.io/en/stable/changes/#version-1-1-2
    spec: Flask 0.10–1.1 (Flask 3.0 removed _app_ctx_stack and flask.Markup, which this release imports; Flask-WTF 1.1.2 is the first release for Flask 3.0)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-wtf/0.14.3/
    spec: itsdangerous 0.24–1.1 (any)
    target: "[[Product/itsdangerous]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-wtf/0.14.3/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://flask-wtf.readthedocs.io/en/stable/changes/#version-0-15-0
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-WTF 0.15.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-2.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/flask-2.1]]"
  - declared: itsdangerous any, written when 1.x was the newest
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/itsdangerous-2.0]]"
  - declared: itsdangerous any, written when 1.x was the newest
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/itsdangerous-2.1]]"
  - declared: itsdangerous any, written when 1.x was the newest
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/itsdangerous-2.2]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-wtf/0.14.3/
    target: "[[Release/python-3.9]]"
---

Flask-WTF 0.14.3, latest patch 0.14.3, released 2020-02-06.
