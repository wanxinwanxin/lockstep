---
type: Release
breaking: |-
  Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them
breaking_source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-1-0-0
cycle: "1.0"
latest: 1.0.1
lts: false
name: werkzeug-1.0
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/1.0.1/
released:
  __type: date
  value: 2020-02-06
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.8]]"
NEXT:
  - "[[Release/werkzeug-2.0]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/werkzeug/1.0.1/
    spec: Python 3.6–3.8
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.15]]"
  - declared: Python 3.5, 3.6, 3.7, 3.8
    source: https://pypi.org/project/werkzeug/1.0.1/
    target: "[[Release/python-3.9]]"
---

Werkzeug 1.0, latest patch 1.0.1, released 2020-02-06. Breaking release: Werkzeug 1.0 removed most top-level names of the werkzeug module (werkzeug.url_encode, werkzeug.ImmutableDict: import them from werkzeug.urls and werkzeug.datastructures) and the code deprecated in 0.15; Flask-WTF before 0.14.3 imports them (https://werkzeug.palletsprojects.com/en/stable/changes/#version-1-0-0).
