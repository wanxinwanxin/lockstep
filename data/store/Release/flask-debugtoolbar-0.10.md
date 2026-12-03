---
type: Release
cycle: "0.10"
latest: 0.10.1
lts: false
name: flask-debugtoolbar-0.10
product: flask-debugtoolbar
registry_source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
released:
  __type: date
  value: 2015-04-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/itsdangerous-0.24]]"
  - evidence: wheel
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.10.1]]"
  - evidence: wheel
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.10.3]]"
  - evidence: wheel
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-2.11]]"
  - evidence: wheel
    source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
    target: "[[Release/jinja2-3.0]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-0.16]]"
NEXT:
  - "[[Release/flask-debugtoolbar-0.11]]"
RELEASE_OF:
  - "[[Product/flask-debugtoolbar]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    spec: Flask 0.10–0.12 (>=0.8)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    spec: itsdangerous 0.24 (any)
    target: "[[Product/itsdangerous]]"
  - evidence: wheel
    source: https://github.com/pallets-eco/flask-debugtoolbar/blob/main/CHANGES.rst
    spec: Jinja2 2.10.1–3.0 (Jinja2 3.1 removed jinja2.ext.with_, which Flask-DebugToolbar before 0.12 loads into its own environment; Flask-DebugToolbar 0.13.1 is the first release for Jinja2 3.1)
    target: "[[Product/jinja2]]"
  - evidence: requires_python
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    spec: Werkzeug 0.14–0.16 (any)
    target: "[[Product/werkzeug]]"
UNDECLARED:
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-1.0]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-1.1]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-2.0]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-2.1]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-2.2]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-2.3]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=0.8, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/flask-3.1]]"
  - declared: itsdangerous any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/itsdangerous-1.1]]"
  - declared: itsdangerous any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/itsdangerous-2.0]]"
  - declared: itsdangerous any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/itsdangerous-2.1]]"
  - declared: itsdangerous any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/itsdangerous-2.2]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-1.0]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-2.0]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-2.1]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-2.2]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-2.3]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-3.0]]"
  - declared: Werkzeug any, written when 0.x was the newest
    source: https://pypi.org/project/flask-debugtoolbar/0.10.1/
    target: "[[Release/werkzeug-3.1]]"
---

Flask-DebugToolbar 0.10, latest patch 0.10.1, released 2015-04-18.
