---
type: Release
cycle: "0.5"
latest: 0.5.0
lts: false
name: flask-login-0.5
product: flask-login
registry_source: https://pypi.org/project/flask-login/0.5.0/
released:
  __type: date
  value: 2020-02-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-1.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.7]]"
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
  - "[[Release/flask-login-0.6]]"
RELEASE_OF:
  - "[[Product/flask-login]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-login/0.5.0/
    spec: Flask 0.10–1.1 (any)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-login/0.5.0/
    spec: Python 3.6–3.7
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://github.com/maxcountryman/flask-login/blob/main/CHANGES.md
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-Login 0.6.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-2.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/flask-2.1]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.5, 3.6, 3.7
    source: https://pypi.org/project/flask-login/0.5.0/
    target: "[[Release/python-3.9]]"
---

Flask-Login 0.5, latest patch 0.5.0, released 2020-02-09.
