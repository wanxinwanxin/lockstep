---
type: Release
cycle: "2.11"
latest: 2.11.3
lts: false
name: jinja2-2.11
product: jinja2
registry_source: https://pypi.org/project/jinja2/2.11.3/
released:
  __type: date
  value: 2020-01-27
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/markupsafe-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/markupsafe-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/markupsafe-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/markupsafe-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/jinja2-3.0]]"
RELEASE_OF:
  - "[[Product/jinja2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.11.3/
    spec: MarkupSafe 1.0–3.0 (>=0.23)
    target: "[[Product/markupsafe]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.11.3/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/jinja2/2.11.3/
    target: "[[Release/python-3.9]]"
---

Jinja2 2.11, latest patch 2.11.3, released 2020-01-27.
