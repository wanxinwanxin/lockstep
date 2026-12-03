---
type: Release
cycle: "0.4"
latest: 0.4.1
lts: false
name: flask-login-0.4
product: flask-login
registry_source: https://pypi.org/project/flask-login/0.4.1/
released:
  __type: date
  value: 2016-10-26
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.6]]"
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
NEXT:
  - "[[Release/flask-login-0.5]]"
RELEASE_OF:
  - "[[Product/flask-login]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flask-login/0.4.1/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://github.com/maxcountryman/flask-login/blob/main/CHANGES.md
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-Login 0.6.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-login/0.4.1/
    target: "[[Release/python-3.9]]"
---

Flask-Login 0.4, latest patch 0.4.1, released 2016-10-26.
