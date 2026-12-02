---
type: Release
cycle: "0.16"
latest: 0.16.0
lts: false
name: starlette-0.16
needs:
  - contextlib2>=21.6.0; python_version < "3.7"
product: starlette
registry_source: https://pypi.org/project/starlette/0.16.0/
released:
  __type: date
  value: 2021-07-19
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/anyio-3.6.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/anyio-3.7.1]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/starlette-0.17]]"
RELEASE_OF:
  - "[[Product/starlette]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    spec: anyio 3.6.2–3.7.1 (<4,>=3.0.0)
    target: "[[Product/anyio]]"
  - evidence: classifier
    source: https://pypi.org/project/starlette/0.16.0/
    spec: Python 3.6–3.10
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/starlette/0.16.0/
    spec: typing-extensions 3.6–3.10 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9, 3.10
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/python-3.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/starlette/0.16.0/
    target: "[[Release/typing-extensions-4.9]]"
---

starlette 0.16, latest patch 0.16.0, released 2021-07-19.
