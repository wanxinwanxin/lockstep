---
type: Release
cycle: "1.8"
latest: 1.8.2
lts: false
name: pydantic-1.8
needs:
  - dataclasses>=0.6; python_version < "3.7"
product: pydantic
registry_source: https://pypi.org/project/pydantic/1.8.2/
released:
  __type: date
  value: 2021-02-26
COMPATIBLE_WITH:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/python-3.6]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/python-3.7]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/python-3.8]]"
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-3.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-3.7.4.3]]"
NEXT:
  - "[[Release/pydantic-1.9]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: wheel
    source: https://pypi.org/project/pydantic/1.8.2/
    spec: Python 3.6–3.9
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/1.8.2/
    spec: typing-extensions 3.7.4.3–3.10 (>=3.7.4.3)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.0]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.1]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.10]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.11]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.12]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.13]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.14]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.15]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.16]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.2]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.3]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.4]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.5]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.6]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.7]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.8]]"
  - declared: typing-extensions >=3.7.4.3, written when 3.x was the newest
    source: https://pypi.org/project/pydantic/1.8.2/
    target: "[[Release/typing-extensions-4.9]]"
---

pydantic 1.8, latest patch 1.8.2, released 2021-02-26.
