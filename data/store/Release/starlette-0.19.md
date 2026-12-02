---
type: Release
cycle: "0.19"
latest: 0.19.1
lts: false
name: starlette-0.19
needs:
  - contextlib2>=21.6.0; python_version < "3.7"
product: starlette
registry_source: https://pypi.org/project/starlette/0.19.1/
released:
  __type: date
  value: 2022-03-09
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/anyio-4.12.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/anyio-4.16.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/anyio-4.5.2]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/starlette-0.20]]"
RELEASE_OF:
  - "[[Product/starlette]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    spec: anyio 3.6.2–4.16.0 (<5,>=3.4.0)
    target: "[[Product/anyio]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.19.1/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.19.1/
    spec: typing-extensions 3.10–4.16 (>=3.10.0)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.19.1/
    target: "[[Release/python-3.15]]"
---

starlette 0.19, latest patch 0.19.1, released 2022-03-09.
