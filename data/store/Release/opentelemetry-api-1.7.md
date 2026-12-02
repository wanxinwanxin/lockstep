---
type: Release
cycle: "1.7"
latest: 1.7.1
lts: false
name: opentelemetry-api-1.7
needs:
  - aiocontextvars; python_version < "3.7"
  - deprecated>=1.2.6
product: opentelemetry-api
registry_source: https://pypi.org/project/opentelemetry-api/1.7.1/
released:
  __type: date
  value: 2021-11-11
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/opentelemetry-api-1.8]]"
RELEASE_OF:
  - "[[Product/opentelemetry-api]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/opentelemetry-api/1.7.1/
    target: "[[Release/python-3.15]]"
---

opentelemetry-api 1.7, latest patch 1.7.1, released 2021-11-11.
