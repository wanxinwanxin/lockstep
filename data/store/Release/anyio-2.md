---
type: Release
cycle: "2"
latest: 2.2.0
lts: false
name: anyio-2
needs:
  - async-generator; python_version < "3.7"
  - dataclasses; python_version < "3.7"
product: anyio
registry_source: https://pypi.org/project/anyio/2.2.0/
released:
  __type: date
  value: 2020-09-11
COMPATIBLE_WITH:
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-2.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-2.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-2.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.0]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.17]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.18]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.19]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.20]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.4]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.5]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/idna-3.9]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.6]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.7]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/sniffio-1.1]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/sniffio-1.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/sniffio-1.3]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-3.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-3.7.2]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/anyio-3.6.2]]"
RELEASE_OF:
  - "[[Product/anyio]]"
REQUIRES:
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    spec: idna 2.8–3.20 (>=2.8)
    target: "[[Product/idna]]"
  - evidence: classifier
    source: https://pypi.org/project/anyio/2.2.0/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    spec: sniffio 1.1–1.3 (>=1.1)
    target: "[[Product/sniffio]]"
  - evidence: requires_dist
    source: https://pypi.org/project/anyio/2.2.0/
    spec: typing-extensions 3.6–3.10 (any)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.10]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.11]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.12]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.6, 3.7, 3.8, 3.9
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/python-3.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions any, written when 3.x was the newest
    source: https://pypi.org/project/anyio/2.2.0/
    target: "[[Release/typing-extensions-4.9]]"
---

anyio 2, latest patch 2.2.0, released 2020-09-11.
