---
type: Release
cycle: "4.15"
latest: 4.15.0
lts: false
name: typing-extensions-4.15
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/4.15.0/
released:
  __type: date
  value: 2025-08-25
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.16]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.15.0/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/typing-extensions/4.15.0/
    target: "[[Release/python-3.15]]"
---

typing-extensions 4.15, latest patch 4.15.0, released 2025-08-25.
