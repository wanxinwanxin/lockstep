---
type: Release
breaking: |-
  Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses
breaking_source: https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0
cycle: "2.1"
latest: 2.1.2
lts: false
name: werkzeug-2.1
product: werkzeug
registry_source: https://pypi.org/project/werkzeug/2.1.2/
released:
  __type: date
  value: 2022-03-28
COMPATIBLE_WITH:
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.10]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.11]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.12]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.13]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.14]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.15]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.7]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.8]]"
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/werkzeug-2.2]]"
RELEASE_OF:
  - "[[Product/werkzeug]]"
REQUIRES:
  - evidence: requires_python
    source: https://pypi.org/project/werkzeug/2.1.2/
    spec: Python 3.7–3.15
    target: "[[Product/python]]"
---

Werkzeug 2.1, latest patch 2.1.2, released 2022-03-28. Breaking release: Werkzeug 2.1 removed the code deprecated in 2.0: safe_str_cmp (use hmac.compare_digest), the useragents parser, the request and response mixins, and the test client's tuple responses (https://werkzeug.palletsprojects.com/en/stable/changes/#version-2-1-0).
