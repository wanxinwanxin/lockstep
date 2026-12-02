---
type: Release
cycle: "3.1"
latest: 3.1.0
lts: false
name: flask-babel-3.1
needs:
  - babel>=2.12
product: flask-babel
registry_source: https://pypi.org/project/flask-babel/3.1.0/
released:
  __type: date
  value: 2023-04-07
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/flask-2.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/jinja2-3.1]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/pytz-2026]]"
FAILS_WITH:
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'locked_cached_property' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.0]]"
  - checked: 2026-12-02
    error: "ImportError: cannot import name 'locked_cached_property' from 'flask.helpers'"
    evidence: import check
    python: "3.9"
    source: data/curated/import-checks.yml
    target: "[[Release/flask-3.1]]"
NEXT:
  - "[[Release/flask-babel-4.0]]"
RELEASE_OF:
  - "[[Product/flask-babel]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    spec: Flask 2.0–2.3 (>=2.0)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    spec: Jinja2 3.1 (>=3.1)
    target: "[[Product/jinja2]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/3.1.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/3.1.0/
    spec: pytz 2022–2026 (>=2022.7)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/flask-babel/3.1.0/
    target: "[[Release/python-3.15]]"
---

flask-babel 3.1, latest patch 3.1.0, released 2023-04-07.
