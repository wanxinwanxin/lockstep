---
type: Release
cycle: "4.14"
latest: 4.14.1
lts: false
name: typing-extensions-4.14
product: typing-extensions
registry_source: https://pypi.org/project/typing-extensions/4.14.1/
released:
  __type: date
  value: 2025-06-02
COMPATIBLE_WITH:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.10]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.11]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.12]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.13]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.14]]"
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.9]]"
NEXT:
  - "[[Release/typing-extensions-4.15]]"
RELEASE_OF:
  - "[[Product/typing-extensions]]"
REQUIRES:
  - evidence: classifier
    source: https://pypi.org/project/typing-extensions/4.14.1/
    spec: Python 3.9–3.14
    target: "[[Product/python]]"
UNDECLARED:
  - declared: Python 3.9, 3.10, 3.11, 3.12, 3.13, 3.14
    source: https://pypi.org/project/typing-extensions/4.14.1/
    target: "[[Release/python-3.15]]"
---

typing-extensions 4.14, latest patch 4.14.1, released 2025-06-02.
