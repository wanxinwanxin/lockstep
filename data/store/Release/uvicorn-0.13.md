---
type: Release
cycle: "0.13"
latest: 0.13.4
lts: false
name: uvicorn-0.13
product: uvicorn
registry_source: https://pypi.org/project/uvicorn/0.13.4/
released:
  __type: date
  value: 2020-12-08
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/click-7.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/click-7.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/h11-0.9]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/uvicorn-0.14]]"
RELEASE_OF:
  - "[[Product/uvicorn]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    spec: click 7.0–7.1 (==7.*)
    target: "[[Product/click]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    spec: h11 0.8–0.16 (>=0.8)
    target: "[[Product/h11]]"
  - evidence: classifier
    source: https://pypi.org/project/uvicorn/0.13.4/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/uvicorn/0.13.4/
    spec: typing-extensions 3.6–3.10 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/python-3.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/uvicorn/0.13.4/
    target: "[[Release/typing-extensions-4.9]]"
---

Uvicorn 0.13, latest patch 0.13.4, released 2020-12-08.
