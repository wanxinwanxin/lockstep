---
type: Release
cycle: "1.17"
latest: 1.17.0
lts: false
name: opentelemetry-api-1.17
needs:
  - deprecated>=1.2.6
product: opentelemetry-api
registry_source: https://pypi.org/project/opentelemetry-api/1.17.0/
released:
  __type: date
  value: 2023-03-22
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/opentelemetry-api-1.18]]"
RELEASE_OF:
  - "[[Product/opentelemetry-api]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    spec: importlib-metadata none (~=6.0.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.17.0/
    target: "[[Release/python-3.15]]"
---

opentelemetry-api 1.17, latest patch 1.17.0, released 2023-03-22.
