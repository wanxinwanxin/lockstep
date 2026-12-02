---
type: Release
cycle: 2.10.1
latest: 2.10.1
lts: false
name: jinja2-2.10.1
product: jinja2
registry_source: https://pypi.org/project/jinja2/2.10.1/
released:
  __type: date
  value: 2017-11-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-1.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/markupsafe-3.0]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.6]]"
NEXT:
  - "[[Release/jinja2-2.10.3]]"
RELEASE_OF:
  - "[[Product/jinja2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/2.10.1/
    spec: MarkupSafe 1.0–3.0 (>=0.23)
    target: "[[Product/markupsafe]]"
  - evidence: classifier
    source: https://pypi.org/project/jinja2/2.10.1/
    spec: Python 3.6
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.7]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.8]]"
  - declared: Python 3.3, 3.4, 3.5, 3.6
    source: https://pypi.org/project/jinja2/2.10.1/
    target: "[[Release/python-3.9]]"
---

Jinja2 2.10.1, latest patch 2.10.1, released 2017-11-08.
