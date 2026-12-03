---
type: Release
cycle: "2.0"
latest: 2.0.0
lts: false
name: flask-babel-2.0
needs:
  - babel>=2.3
product: flask-babel
registry_source: https://pypi.org/project/flask-babel/2.0.0/
released:
  __type: date
  value: 2020-08-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/jinja2-2.10.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/jinja2-2.10.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/jinja2-2.11]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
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
  - "[[Release/flask-babel-3.0]]"
RELEASE_OF:
  - "[[Product/flask-babel]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    spec: Flask 0.10–1.1 (any)
    target: "[[Product/flask]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    spec: Jinja2 2.10.1–2.11 (>=2.5)
    target: "[[Product/jinja2]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-babel/2.0.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-babel/2.0.0/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
UNDECLARED:
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-2.0]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-2.1]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-2.2]]"
  - declared: Flask any, written when 1.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/flask-2.3]]"
  - declared: Jinja2 >=2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/jinja2-3.0]]"
  - declared: Jinja2 >=2.5, written when 2.x was the newest
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/jinja2-3.1]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/flask-babel/2.0.0/
    target: "[[Release/python-3.15]]"
---

flask-babel 2.0, latest patch 2.0.0, released 2020-08-27.
