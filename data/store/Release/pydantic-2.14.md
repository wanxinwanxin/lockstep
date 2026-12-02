---
type: Release
cycle: "2.14"
latest: 2.14.4
lts: false
name: pydantic-2.14
needs:
  - annotated-types>=0.6.0
  - pydantic-core==2.50.5
  - typing-inspection>=0.4.4
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.14.4/
released:
  __type: date
  value: 2026-10-08
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/python-3.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.14.4/
    target: "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.14.4/
    spec: Python 3.10–3.15
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.14.4/
    spec: typing-extensions 4.16 (>=4.16.0)
    target: "[[Product/typing-extensions]]"
---

pydantic 2.14, latest patch 2.14.4, released 2026-10-08.
