---
type: Release
cycle: "3.21"
latest: 3.21.0
lts: false
name: flask-jwt-extended-3.21
product: flask-jwt-extended
registry_source: https://pypi.org/project/flask-jwt-extended/3.21.0/
released:
  __type: date
  value: 2019-08-03
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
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
  - "[[Release/flask-jwt-extended-3.22]]"
RELEASE_OF:
  - "[[Product/flask-jwt-extended]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    spec: Python 3.6
    target: "[[Product/python]]"
  - evidence: wheel
    source: https://github.com/vimalloc/flask-jwt-extended/releases/tag/4.3.0
    spec: Werkzeug 0.14–2.0 (Werkzeug 2.1 removed werkzeug.security.safe_str_cmp, which this release imports; Flask-JWT-Extended 4.3.0 is the first release for Werkzeug 2.1)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5, 3.6
    source: https://pypi.org/project/flask-jwt-extended/3.21.0/
    target: "[[Release/python-3.9]]"
---

Flask-JWT-Extended 3.21, latest patch 3.21.0, released 2019-08-03.
