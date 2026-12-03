---
type: Release
cycle: 2.0.6
latest: 2.0.6
lts: false
name: flask-script-2.0.6
product: flask-script
registry_source: https://pypi.org/project/flask-script/2.0.6/
released:
  __type: date
  value: 2017-09-06
COMPATIBLE_WITH:
  - evidence: import-check
    source: https://flask.palletsprojects.com/en/stable/cli/
    target: "[[Release/flask-0.10]]"
  - evidence: import-check
    source: https://flask.palletsprojects.com/en/stable/cli/
    target: "[[Release/flask-0.11]]"
  - evidence: import-check
    source: https://flask.palletsprojects.com/en/stable/cli/
    target: "[[Release/flask-0.12]]"
  - evidence: import-check
    source: https://flask.palletsprojects.com/en/stable/cli/
    target: "[[Release/flask-1.0]]"
  - evidence: import-check
    source: https://flask.palletsprojects.com/en/stable/cli/
    target: "[[Release/flask-1.1]]"
RELEASE_OF:
  - "[[Product/flask-script]]"
REQUIRES:
  - evidence: import-check
    source: https://github.com/smurfix/flask-script
    spec: Flask 0.10–1.1 (Flask 2.0 removed flask._compat, which Flask-Script imports; Flask's own CLI (flask run, app.cli.command) replaces it; Flask-Script has no release for Flask 2.0)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-script/2.0.6/
    spec: Python none
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.6]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.4, 3.5
    source: https://pypi.org/project/flask-script/2.0.6/
    target: "[[Release/python-3.9]]"
---

Flask-Script 2.0.6, latest patch 2.0.6, released 2017-09-06.
