---
type: Release
breaking: |-
  Flask-Babel 3.0 removed the locale and timezone selector decorators of the Babel object: pass the selectors to Babel() or init_app()
breaking_source: https://github.com/python-babel/flask-babel/blob/master/CHANGELOG
cycle: "3.0"
latest: 3.0.1
lts: false
name: flask-babel-3.0
needs:
  - babel<3.0.0,>=2.11.0
product: flask-babel
registry_source: https://pypi.org/project/flask-babel/3.0.1/
released:
  __type: date
  value: 2023-01-16
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/jinja2-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/pytz-2022]]"
NEXT:
  - "[[Release/flask-babel-3.1]]"
RELEASE_OF:
  - "[[Product/flask-babel]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    spec: Flask 2.0–2.3 (<3.0.0,>=2.0.0)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    spec: Jinja2 3.1 (<4.0.0,>=3.1.2)
    target: "[[Product/jinja2]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.0.1/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.0.1/
    spec: pytz 2022 (<2023.0,>=2022.7)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.0.1/
    target: "[[Release/python-3.15]]"
---

flask-babel 3.0, latest patch 3.0.1, released 2023-01-16. Breaking release: Flask-Babel 3.0 removed the locale and timezone selector decorators of the Babel object: pass the selectors to Babel() or init_app() (https://github.com/python-babel/flask-babel/blob/master/CHANGELOG).
