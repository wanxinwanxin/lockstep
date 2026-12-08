---
type: Release
breaking: |-
  Jinja2 3.1 removed the code deprecated in 3.0: Markup and escape (import them from MarkupSafe), contextfunction and contextfilter (use pass_context), and the with and autoescape extensions
breaking_source: https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0
cycle: "3.1"
latest: 3.1.6
lts: false
name: jinja2-3.1
product: jinja2
registry_source: https://pypi.org/project/jinja2/3.1.6/
released:
  __type: date
  value: 2022-03-24
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/markupsafe-2.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/markupsafe-3.0]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    target: "[[Release/python-3.9]]"
RELEASE_OF:
  - "[[Product/jinja2]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/jinja2/3.1.6/
    spec: MarkupSafe 2.0–3.0 (>=2.0)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/jinja2/3.1.6/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
---

Jinja2 3.1, latest patch 3.1.6, released 2022-03-24. Breaking release: Jinja2 3.1 removed the code deprecated in 3.0: Markup and escape (import them from MarkupSafe), contextfunction and contextfilter (use pass_context), and the with and autoescape extensions (https://jinja.palletsprojects.com/en/stable/changes/#version-3-1-0).
