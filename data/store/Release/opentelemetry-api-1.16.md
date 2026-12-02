---
type: Release
cycle: "1.16"
latest: 1.16.0
lts: false
name: opentelemetry-api-1.16
needs:
  - deprecated>=1.2.6
product: opentelemetry-api
registry_source: https://pypi.org/project/opentelemetry-api/1.16.0/
released:
  __type: date
  value: 2023-02-17
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-6.11.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-6.7.0]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/opentelemetry-api-1.17]]"
RELEASE_OF:
  - "[[Product/opentelemetry-api]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    spec: importlib-metadata 5–6.11.0 (>=5.0.0)
    target: "[[Product/importlib-metadata]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    spec: Python 3.7–3.11
    target: "[[Product/python]]"
UNDECLARED:
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-10]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-7]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-8.5.0]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-8.7.1]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-8.9.0]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-9.0.1]]"
  - declared: importlib-metadata >=5.0.0, written when 6.x was the newest
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/importlib-metadata-9.1.0]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.7, 3.8, 3.9, 3.10, 3.11
    source: https://pypi.org/project/opentelemetry-api/1.16.0/
    target: "[[Release/python-3.15]]"
---

opentelemetry-api 1.16, latest patch 1.16.0, released 2023-02-17.
