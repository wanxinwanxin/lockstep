---
type: Release
breaking: |-
  Werkzeug 3.0 removed the code deprecated in 2.3, such as most of werkzeug.urls (url_quote, url_encode, url_parse: use urllib.parse)
breaking_source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-3-0-0
cycle: "3.0"
latest: 3.0.6
lts: false
name: werkzeug-3.0
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/3.0.6/
released:
  __type: date
  value: 2023-09-30
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/markupsafe-2.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/markupsafe-3.0]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/werkzeug-3.1]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/werkzeug/3.0.6/
    spec: MarkupSafe 2.1–3.0 (>=2.1.1)
    target: "[[Product/markupsafe]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/3.0.6/
    spec: Python 3.8–3.15
    target: "[[Product/python]]"
---

Werkzeug 3.0, latest patch 3.0.6, released 2023-09-30. Breaking release: Werkzeug 3.0 removed the code deprecated in 2.3, such as most of werkzeug.urls (url_quote, url_encode, url_parse: use urllib.parse) (https://werkzeug.palletsprojects.com/en/stable/changes/#version-3-0-0).
