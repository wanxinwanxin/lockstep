---
type: Release
cycle: "2.9"
latest: 2.9.2
lts: false
name: pydantic-2.9
needs:
  - annotated-types>=0.6.0
  - pydantic-core==2.23.4
product: pydantic
registry_source: https://pypi.org/project/pydantic/2.9.2/
released:
  __type: date
  value: 2024-09-05
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.9]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.10]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.11]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.12]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.13]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.14]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.15]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.16]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.6]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.7]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.8]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/typing-extensions-4.9]]"
NEXT:
  - "[[Release/pydantic-2.10]]"
RELEASE_OF:
  - "[[Product/pydantic]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/pydantic/2.9.2/
    spec: Python 3.8–3.13
    target: "[[Product/python]]"
  - evidence: requires_dist
    source: https://pypi.org/project/pydantic/2.9.2/
    spec: typing-extensions 4.6–4.16 (>=4.12.2 or >=4.6.1)
    target: "[[Product/typing-extensions]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12, 3.13
    source: https://pypi.org/project/pydantic/2.9.2/
    target: "[[Release/python-3.15]]"
---

pydantic 2.9, latest patch 2.9.2, released 2024-09-05.
