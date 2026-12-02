---
type: Release
cycle: "0.52"
latest: 0.52.1
lts: false
name: starlette-0.52
product: starlette
registry_source: https://pypi.org/project/starlette/0.52.1/
released:
  __type: date
  value: 2026-01-18
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/anyio-4.12.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/anyio-4.16.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/anyio-4.5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/starlette-1.0]]"
RELEASE_OF:
  - "[[Product/starlette]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    spec: anyio 3.6.2–4.16.0 (<5,>=3.6.2)
    target: "[[Product/anyio]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.52.1/
    spec: Python 3.10–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.52.1/
    spec: typing-extensions 4.10–4.16 (>=4.10.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/starlette/0.52.1/
    target: "[[Release/python-3.15]]"
---

starlette 0.52, latest patch 0.52.1, released 2026-01-18.
