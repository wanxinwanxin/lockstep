---
type: Release
cycle: "3.25"
latest: 3.25.1
lts: false
name: flask-jwt-extended-3.25
product: flask-jwt-extended
registry_source: https://pypi.org/project/flask-jwt-extended/3.25.1/
released:
  __type: date
  value: 2020-11-09
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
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
NEXT:
  - "[[Release/flask-jwt-extended-4.0]]"
RELEASE_OF:
  - "[[Product/flask-jwt-extended]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://github.com/vimalloc/flask-jwt-extended/releases/tag/4.3.0
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-JWT-Extended 4.3.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-jwt-extended/3.25.1/
    target: "[[Release/python-3.9]]"
---

Flask-JWT-Extended 3.25, latest patch 3.25.1, released 2020-11-09.
