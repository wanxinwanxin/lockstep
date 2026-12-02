---
type: Release
cycle: "3.0"
latest: 3.0.3
lts: false
name: jinja2-3.0
product: jinja2
registry_source: https://pypi.org/project/jinja2/3.0.3/
released:
  __type: date
  value: 2021-05-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/markupsafe-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.6]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/jinja2-3.1]]"
RELEASE_OF:
  - "[[Product/jinja2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.0.3/
    spec: MarkupSafe 2.0–2.1 (>=2.0)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.0.3/
    spec: Python 3.6–3.15
    target: "[[Product/python]]"
UNDECLARED:
  - declared: MarkupSafe >=2.0, written when 2.x was the newest
    source: https://pypi.org/project/jinja2/3.0.3/
    target: "[[Release/markupsafe-3.0]]"
---

Jinja2 3.0, latest patch 3.0.3, released 2021-05-11.
