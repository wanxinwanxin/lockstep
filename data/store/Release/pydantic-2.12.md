---
type: Release
cycle: "2.12"
latest: 2.12.5
lts: false
name: pydantic-2.12
needs:
  - annotated-types>=0.6.0
  - pydantic-core==2.41.5
  - typing-inspection>=0.4.2
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.12.5/
released:
  __type: date
  value: 2025-10-07
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/typing-extensions-4.16]]"
NEXT:
  - "[[Release/pydantic-2.13]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.12.5/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.12.5/
    spec: typing-extensions 4.14–4.16 (>=4.14.1)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/pydantic/2.12.5/
    target: "[[Release/python-3.15]]"
---

pydantic 2.12, latest patch 2.12.5, released 2025-10-07.
