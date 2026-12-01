---
type: Release
cycle: "25.2"
latest: 25.2.0
lts: false
name: gunicorn-25.2
product: gunicorn
registry_source: https://pypi.org/project/gunicorn/25.2.0/
released:
  __type: date
  value: 2026-03-24
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.2.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.2.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.2.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.2.0/
    target: "[[Release/python-3.13]]"
NEXT:
  - "[[Release/gunicorn-25.3]]"
RELEASE_OF:
  - "[[Product/gunicorn]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/gunicorn/25.2.0/
    spec: Python 3.10–3.13
    target: "[[Product/python]]"
---

Gunicorn 25.2, latest patch 25.2.0, released 2026-03-24.
