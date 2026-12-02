---
type: Release
cycle: "4.10"
latest: 4.10.0
lts: false
name: typing-extensions-4.10
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/4.10.0/
released:
  __type: date
  value: 2024-02-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.8]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.11]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.10.0/
    spec: Python 3.8–3.12
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.13]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.14]]"
  - declared: Python 3.8, 3.9, 3.10, 3.11, 3.12
    source: https://pypi.org/project/typing-extensions/4.10.0/
    target: "[[Release/python-3.15]]"
---

typing-extensions 4.10, latest patch 4.10.0, released 2024-02-25.
