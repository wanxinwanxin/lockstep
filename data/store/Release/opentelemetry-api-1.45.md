---
type: Release
cycle: "1.45"
latest: 1.45.3
lts: false
name: opentelemetry-api-1.45
product: opentelemetry-api
registry_source: https://pypi.org/project/opentelemetry-api/1.45.3/
released:
  __type: date
  value: 2026-09-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/typing-extensions-4.9]]"
RELEASE_OF:
  - "[[Product/opentelemetry-api]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    spec: typing-extensions 4.5–4.16 (>=4.5.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/opentelemetry-api/1.45.3/
    target: "[[Release/python-3.15]]"
---

opentelemetry-api 1.45, latest patch 1.45.3, released 2026-09-25.
