---
type: Release
cycle: "1.22"
latest: 1.22.0
lts: false
name: opentelemetry-api-1.22
needs:
  - deprecated>=1.2.6
product: opentelemetry-api
registry_source: https://pypi.org/project/opentelemetry-api/1.22.0/
released:
  __type: date
  value: 2023-12-15
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/opentelemetry-api-1.23]]"
RELEASE_OF:
  - "[[Product/opentelemetry-api]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    spec: importlib-metadata 6.7.0–6.11.0 (<7.0,>=6.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.22.0/
    target: "[[Release/python-3.15]]"
---

opentelemetry-api 1.22, latest patch 1.22.0, released 2023-12-15.
