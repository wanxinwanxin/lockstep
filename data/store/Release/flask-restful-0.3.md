---
type: Release
cycle: "0.3"
latest: 0.3.10
lts: false
name: flask-restful-0.3
needs:
  - aniso8601>=0.82
product: flask-restful
registry_source: https://pypi.org/project/flask-restful/0.3.10/
released:
  __type: date
  value: 2014-11-23
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-2.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-2.3]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2017]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2018]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2019]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2020.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2020.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2021]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2022]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2023]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2024]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2025]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/pytz-2026]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/six-1.17]]"
RELEASE_OF:
  - "[[Product/flask-restful]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    spec: Flask 0.10–2.3 (>=0.8)
    target: "[[Product/flask]]"
  - evidence: classifier
    source: https://pypi.org/project/flask-restful/0.3.10/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    spec: pytz 2017–2026 (any)
    target: "[[Product/pytz]]"
  - evidence: requires_dist
    source: https://pypi.org/project/flask-restful/0.3.10/
    spec: six 1.11–1.17 (>=1.3.0)
    target: "[[Product/six]]"
UNDECLARED:
  - declared: Flask >=0.8, written when 2.x was the newest
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-3.0]]"
  - declared: Flask >=0.8, written when 2.x was the newest
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/flask-3.1]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.4, 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/flask-restful/0.3.10/
    target: "[[Release/python-3.9]]"
---

Flask-RESTful 0.3, latest patch 0.3.10, released 2014-11-23.
