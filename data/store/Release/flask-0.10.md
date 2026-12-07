---
type: Release
cycle: "0.10"
latest: 0.10.1
lts: false
name: flask-0.10
product: flask
registry_source: https://pypi.org/project/flask/0.10.1/
released:
  __type: date
  value: 2013-06-13
COMPATIBLE_WITH:
  - evidence: changelog
    source: https://itsdangerous.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: changelog
    source: https://itsdangerous.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/itsdangerous-1.1]]"
  - evidence: changelog
    source: https://itsdangerous.palletsprojects.com/en/stable/changes/#version-2-1-0
    target: "[[Release/itsdangerous-2.0]]"
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.10.1]]"
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.10.3]]"
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.11]]"
  - evidence: changelog
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-3.0]]"
NEXT:
  - "[[Release/flask-0.11]]"
RELEASE_OF:
  - "[[Product/flask]]"
REQUIRES:
  - evidence: changelog
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    spec: itsdangerous 0.24–2.0 (itsdangerous 2.1 removed its json module, which Flask before 2.0 imports; Flask 2.0.0 is the first release for itsdangerous 2.1)
    target: "[[Product/itsdangerous]]"
  - evidence: changelog
    source: https://flask.palletsprojects.com/en/stable/changes/#version-2-0-0
    spec: Jinja2 2.10.1–3.0 (Jinja2 3.1 removed Markup and escape, which Flask before 2.0 imports from it; Flask 2.0.0 is the first release for Jinja2 3.1)
    target: "[[Product/jinja2]]"
  - evidence: none
    source: https://pypi.org/project/flask/0.10.1/
    spec: nothing about Python
    target: "[[Product/python]]"
UNDECLARED:
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.10]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.11]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.12]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.13]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.14]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.15]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.6]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.7]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.8]]"
  - declared: "nothing about Python: no requires_python, classifiers or wheels on PyPI"
    source: https://pypi.org/project/flask/0.10.1/
    target: "[[Release/python-3.9]]"
---

Flask 0.10, latest patch 0.10.1, released 2013-06-13.
